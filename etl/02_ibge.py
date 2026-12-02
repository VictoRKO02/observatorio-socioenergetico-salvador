"""Etapa 2 do ETL: Censo 2022 (IBGE) -> indicadores por bairro (todos de Salvador), município e setores dos bairros-foco.

Saídas (data/processed/):
  ibge_bairros_salvador.csv   indicadores de todos os bairros de Salvador (contexto e ranking)
  ibge_municipio_salvador.csv indicadores de Salvador (referência)
  ibge_setores_foco.csv       indicadores dos setores censitários dos dois bairros-foco
  geo_bairros_salvador.geojson, geo_setores_foco.geojson  limites oficiais (simplificados p/ web)
  _stats_ibge.json            estatísticas de leitura (ausências, sigilo) p/ relatório de qualidade
"""
import json

import geopandas as gpd
import numpy as np
import pandas as pd

from config import BAIRROS_FOCO, MUN_SALVADOR, PROCESSED, RAW
from ibge_utils import ler_zip, pct
from indicadores_def import IND

I = RAW / "ibge"
V = lambda a, b, p="V00": [f"{p}{n:03d}" if p == "V00" else f"{p}{n}" for n in range(a, b + 1)]  # noqa: E731

VARS = {
    "basico": ["V0001", "V0002", "V0005", "V0007", "AREA_KM2"],
    "dom1": ["V00001"] + V(21, 26) + ["V00049", "V00050", "V00052"],
    "dom2": V(111, 118) + ["V00199", "V00309", "V00310", "V00397", "V00398", "V00495"],
    "demo": ["V01006", "V01008", "V01031", "V01032", "V01033", "V01040", "V01041"],
    "alfa": ["V00900", "V00901"],
    "cor": ["V01317", "V01318", "V01319", "V01320", "V01321"],
    "renda": ["V06001", "V06004", "V06006"],
    "entorno": ["V05000", "V05006", "V05009", "V05012", "V05015", "V05021", "V05030"],
}

ARQ = {
    "bairro": {
        "basico": I / "Agregados_por_bairros_basico_BR_20260520.zip",
        "dom1": I / "Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip",
        "dom2": I / "Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip",
        "demo": I / "Agregados_por_bairros_demografia_BR.zip",
        "alfa": I / "Agregados_por_bairros_alfabetizacao_BR.zip",
        "cor": I / "Agregados_por_bairros_cor_ou_raca_BR.zip",
        "renda": I / "renda/Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip",
        "entorno": I / "entorno/bairros_entorno_domic%c3%adlios.zip",
    },
    "municipio": {
        "basico": I / "municipio/Agregados_por_municipios_basico_BR_20260520.zip",
        "dom1": I / "municipio/Agregados_por_municipios_caracteristicas_domicilio1_BR_20261021.zip",
        "dom2": I / "municipio/Agregados_por_municipios_caracteristicas_domicilio2_BR_20250417.zip",
        "demo": I / "municipio/Agregados_por_municipios_demografia_BR.zip",
        "alfa": I / "municipio/Agregados_por_municipios_alfabetizacao_BR.zip",
        "cor": I / "municipio/Agregados_por_municipios_cor_ou_raca_BR.zip",
        "renda": I / "renda/Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip",
        "entorno": I / "entorno/municipios_entorno_domic%c3%adlios.zip",
    },
    "setor": {
        "basico": I / "setores/Agregados_por_setores_basico_BR_20260520.zip",
        "dom2": I / "setores/Agregados_por_setores_caracteristicas_domicilio2_BR_20250417.zip",
        "demo": I / "setores/Agregados_por_setores_demografia_BR.zip",
        "renda": I / "renda/Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip",
        "entorno": I / "entorno/setores_entorno_domic%c3%adlios.zip",
    },
}
CHAVE = {"bairro": "CD_BAIRRO", "municipio": "CD_MUN", "setor": "CD_SETOR"}


def carregar(nivel, stats, prefixo=MUN_SALVADOR):
    partes = []
    for tema, path in ARQ[nivel].items():
        df, st = ler_zip(path, CHAVE[nivel], prefixo, VARS[tema])
        st["nivel"], st["tema"] = nivel, tema
        stats.append(st)
        nomes = [c for c in df.columns if c.startswith("NM_")]
        if partes:
            df = df.drop(columns=nomes)
        partes.append(df)
    wide = pd.concat(partes, axis=1, join="outer")
    return wide


def calcular_indicadores(wide, nivel):
    out = pd.DataFrame(index=wide.index)
    for d in IND:
        if d["f"] is None or nivel not in d["escalas"]:
            continue
        try:
            out[d["codigo"]] = d["f"](wide)
        except KeyError as e:
            raise KeyError(f"{d['codigo']} ({nivel}): variável ausente {e}") from e
    return out.replace([np.inf, -np.inf], np.nan)


def main():
    stats = []
    setores_geo = gpd.read_file(I / "setores/BA_setores_CD2022.gpkg", where=f"CD_MUN='{MUN_SALVADOR}'")
    bairros_geo = gpd.read_file(I / "BA_bairros_CD2022.gpkg", where=f"CD_MUN='{MUN_SALVADOR}'")

    # ---- validação de códigos -------------------------------------------------
    for cod, nome in BAIRROS_FOCO.items():
        assert cod in set(bairros_geo.CD_BAIRRO), f"bairro {cod} ausente na malha"
        nm = bairros_geo.loc[bairros_geo.CD_BAIRRO == cod, "NM_BAIRRO"].iloc[0]
        assert nm == nome, f"nome divergente para {cod}: {nm!r} != {nome!r}"
    assert setores_geo.CD_SETOR.str.len().eq(15).all(), "CD_SETOR deve ter 15 dígitos"
    assert bairros_geo.CD_BAIRRO.str.len().eq(10).all(), "CD_BAIRRO deve ter 10 dígitos"
    assert setores_geo.CD_SETOR.str.startswith(MUN_SALVADOR).all()

    # ---- FCU (favelas e comunidades urbanas) por bairro, a partir dos setores ----
    sg = setores_geo.copy()
    sg["pop"] = pd.to_numeric(sg["v0001"], errors="coerce")
    sg["fcu"] = sg["CD_FCU"].fillna(".").astype(str).str.strip().ne(".")
    sg["pop_fcu"] = sg["pop"].where(sg["fcu"], 0)
    agg = sg.groupby("CD_BAIRRO")[["pop_fcu", "pop"]].sum()
    fcu_b = pct(agg["pop_fcu"], agg["pop"])
    fcu_m = 100.0 * sg["pop_fcu"].sum() / sg["pop"].sum()

    # ---- Bairros (todos de Salvador) -------------------------------------------
    wb = carregar("bairro", stats)
    ib = calcular_indicadores(wb, "bairro")
    ib["pct_pop_fcu"] = fcu_b.reindex(ib.index)
    # ---- Município ---------------------------------------------------------------
    wm = carregar("municipio", stats, prefixo=MUN_SALVADOR)
    wm = wm.loc[[MUN_SALVADOR]]
    im = calcular_indicadores(wm, "municipio")
    im["pct_pop_fcu"] = fcu_m
    ib["razao_renda_media_salvador"] = ib["renda_media_responsavel"] / im.loc[MUN_SALVADOR, "renda_media_responsavel"]

    # ---- Setores dos bairros-foco ------------------------------------------------
    foco = setores_geo[setores_geo.CD_BAIRRO.isin(BAIRROS_FOCO)]
    ws = carregar("setor", stats)
    ws = ws.loc[ws.index.intersection(foco.CD_SETOR)]
    faltam = set(foco.CD_SETOR) - set(ws.index)
    is_ = calcular_indicadores(ws, "setor")
    is_["razao_renda_media_salvador"] = is_["renda_media_responsavel"] / im.loc[MUN_SALVADOR, "renda_media_responsavel"]
    meta_s = foco.set_index("CD_SETOR")[["CD_BAIRRO", "NM_BAIRRO", "CD_FCU", "NM_FCU", "SITUACAO"]]
    is_ = meta_s.join(is_, how="left")
    is_["em_fcu"] = is_["CD_FCU"].fillna(".").astype(str).str.strip().ne(".")

    # ---- Consistência: soma dos setores = bairro -----------------------------------
    checks = []
    for cod in BAIRROS_FOCO:
        soma = pd.to_numeric(foco.loc[foco.CD_BAIRRO == cod, "v0001"]).sum()
        checks.append({"bairro": cod, "pop_setores_malha": int(soma), "pop_agregado_bairro": int(wb.loc[cod, "V0001"]),
                       "ok": int(soma) == int(wb.loc[cod, "V0001"])})
    soma_b = wb["V0001"].sum()
    checks.append({"bairro": "Σ bairros de Salvador", "pop_setores_malha": int(sg["pop"].sum()),
                   "pop_agregado_bairro": int(soma_b), "ok": int(soma_b) == int(wm.loc[MUN_SALVADOR, "V0001"])})

    # ---- Saídas tabulares ---------------------------------------------------------
    nomes_b = wb["NM_BAIRRO"]
    ib.insert(0, "nome", nomes_b)
    ib.insert(1, "foco", ib.index.isin(list(BAIRROS_FOCO)))
    ib.index.name = "codigo"
    ib.to_csv(PROCESSED / "ibge_bairros_salvador.csv", encoding="utf-8")
    im.insert(0, "nome", "Salvador")
    im.index.name = "codigo"
    im.to_csv(PROCESSED / "ibge_municipio_salvador.csv", encoding="utf-8")
    is_.index.name = "codigo"
    is_.to_csv(PROCESSED / "ibge_setores_foco.csv", encoding="utf-8")
    # variáveis brutas usadas (rastreabilidade)
    wb.loc[list(BAIRROS_FOCO)].T.to_csv(PROCESSED / "ibge_variaveis_brutas_bairros_foco.csv", encoding="utf-8")

    # ---- Geometrias (WGS84, simplificadas para a web) ------------------------------
    bg = bairros_geo[["CD_BAIRRO", "NM_BAIRRO", "AREA_KM2", "geometry"]].to_crs(4326)
    bg["geometry"] = bg.geometry.simplify(0.0002, preserve_topology=True)
    bg.to_file(PROCESSED / "geo_bairros_salvador.geojson", driver="GeoJSON", COORDINATE_PRECISION=5)
    fg = foco[["CD_SETOR", "CD_BAIRRO", "NM_BAIRRO", "geometry"]].to_crs(4326)
    fg["geometry"] = fg.geometry.simplify(0.00003, preserve_topology=True)
    fg.to_file(PROCESSED / "geo_setores_foco.geojson", driver="GeoJSON", COORDINATE_PRECISION=6)

    resumo = {
        "leituras": stats, "consistencia_populacao": checks,
        "setores_foco_malha": int(len(foco)), "setores_foco_sem_dados_agregados": sorted(faltam),
        "bairros_salvador": int(len(ib)), "bairros_malha": int(len(bairros_geo)),
        "setores_salvador_malha": int(len(setores_geo)),
        "setores_foco_em_fcu": int(is_["em_fcu"].sum()),
        "ausentes_por_indicador_setor": {c: int(is_[c].isna().sum()) for c in is_.columns if is_[c].dtype.kind == "f"},
        "ausentes_por_indicador_bairro": {c: int(ib[c].isna().sum()) for c in ib.columns if ib[c].dtype.kind == "f"},
    }
    (PROCESSED / "_stats_ibge.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(ib.loc[list(BAIRROS_FOCO)].T.to_string())
    print(im.T.to_string())
    print(json.dumps(checks, ensure_ascii=False))
    print(f"setores foco: {len(foco)}; sem dados: {len(faltam)}; em FCU: {int(is_['em_fcu'].sum())}")


if __name__ == "__main__":
    main()
