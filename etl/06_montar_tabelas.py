"""Etapa 6 do ETL: monta as tabelas do banco (territorios, fontes, indicadores, observacoes, analises)
e gera o catálogo de indicadores (docs/catalogo_indicadores.{csv,md}) com disponibilidade VERIFICADA
(contagem de valores não nulos por escala, calculada a partir dos dados processados).

Saídas: data/processed/db/*.csv|json  (prontas para 08_carga_supabase.py)
"""
import csv
import json
from datetime import date

import pandas as pd

from analises_texto import ANALISES
from config import BAIRROS_FOCO, DOCS, FONTES, MUN_SALVADOR, PROCESSED
from indicadores_def import EPE_IND, IEVS_IND, IND, IPEA_IND

DB = PROCESSED / "db"
ANO = 2022


def main():
    DB.mkdir(parents=True, exist_ok=True)
    manifesto = pd.read_csv(PROCESSED / "manifesto_downloads.csv") if (PROCESSED / "manifesto_downloads.csv").exists() else None

    # ------------------------------------------------------------------ fontes
    fontes = []
    for i, f in enumerate(FONTES, start=1):
        arquivos, acesso = "", date.today().isoformat()
        if manifesto is not None:
            pref = {"IBGE_CENSO2022_BAIRRO": "Agregados_por_bairros", "IBGE_CENSO2022_SETOR": "setores/Agregados",
                    "IBGE_CENSO2022_MUNICIPIO": "municipio/", "IBGE_CENSO2022_RENDA": "renda/",
                    "IBGE_CENSO2022_ENTORNO": "entorno/", "IBGE_MALHA2022": ".gpkg", "EPE_ANUARIO": "epe/"}.get(f["codigo"])
            if pref:
                m = manifesto[manifesto.arquivo.str.contains(pref, regex=False)]
                arquivos = "; ".join(m.arquivo.str.split("/").str[-1])
                if len(m):
                    acesso = m.data_acesso.max()
        if f["codigo"] == "IPEA_IVS":
            st = json.loads((PROCESSED / "_stats_ipea.json").read_text(encoding="utf-8")) if (PROCESSED / "_stats_ipea.json").exists() else {}
            arquivos = "; ".join(st.get("arquivos", [])) or "exportação manual pendente"
        fontes.append({"id": i, **f, "arquivos": arquivos, "data_acesso": acesso})
    fid = {f["codigo"]: f["id"] for f in fontes}

    # ------------------------------------------------------------------ indicadores
    defs = [{k: v for k, v in d.items() if k != "f"} for d in IND] + EPE_IND + IPEA_IND + IEVS_IND
    indicadores = []
    for i, d in enumerate(defs, start=1):
        indicadores.append({
            "id": i, "codigo": d["codigo"], "nome": d["nome"], "descricao": d["descricao"], "unidade": d["unidade"],
            "metodologia": d["formula"], "dimensao": d["dimensao"], "classificacao": d["classificacao"],
            "justificativa": d.get("justificativa") or "", "limitacoes": d["limitacoes"],
            "fonte_id": fid[d["fonte"]], "maior_pior": d.get("maior_pior"), "casas_decimais": d.get("casas", 1),
        })
    iid = {d["codigo"]: d["id"] for d in indicadores}
    dim_of = {d["codigo"]: d for d in defs}

    # ------------------------------------------------------------------ territorios
    geo_b = json.loads((PROCESSED / "geo_bairros_salvador.geojson").read_text(encoding="utf-8"))
    geo_s = json.loads((PROCESSED / "geo_setores_foco.geojson").read_text(encoding="utf-8"))
    gb = {f["properties"]["CD_BAIRRO"]: f["geometry"] for f in geo_b["features"]}
    gs = {f["properties"]["CD_SETOR"]: f["geometry"] for f in geo_s["features"]}
    b = pd.read_csv(PROCESSED / "ibge_bairros_salvador.csv", dtype={"codigo": str}).set_index("codigo")
    s = pd.read_csv(PROCESSED / "ibge_setores_foco.csv", dtype={"codigo": str, "CD_BAIRRO": str}).set_index("codigo")
    m = pd.read_csv(PROCESSED / "ibge_municipio_salvador.csv", dtype={"codigo": str}).set_index("codigo")

    terr = [
        {"id": 1, "nome": "Brasil", "codigo_ibge": "BR", "tipo": "pais", "territorio_pai_id": None},
        {"id": 2, "nome": "Bahia", "codigo_ibge": "29", "tipo": "estado", "territorio_pai_id": 1},
        {"id": 3, "nome": "Salvador", "codigo_ibge": MUN_SALVADOR, "tipo": "municipio", "territorio_pai_id": 2},
    ]
    tid = {"BR": 1, "29": 2, "BA": 2, MUN_SALVADOR: 3}
    nid = 100
    for cod, r in b.sort_values("nome").iterrows():
        terr.append({"id": nid, "nome": r["nome"], "codigo_ibge": cod, "tipo": "bairro", "territorio_pai_id": 3,
                     "area_km2": r["area_km2"], "foco": bool(r["foco"]), "geometria": gb.get(cod)})
        tid[cod] = nid
        nid += 1
    nid = 1000
    for cod, r in s.sort_values(["CD_BAIRRO"]).iterrows():
        nm = f"Setor {cod}" + (f" ({r['NM_FCU']})" if isinstance(r.get("NM_FCU"), str) and r["NM_FCU"].strip() not in ("", ".") else "")
        terr.append({"id": nid, "nome": nm, "codigo_ibge": cod, "tipo": "setor", "territorio_pai_id": tid[r["CD_BAIRRO"]],
                     "area_km2": r["area_km2"], "foco": True, "geometria": gs.get(cod), "em_fcu": bool(r["em_fcu"])})
        tid[cod] = nid
        nid += 1
    for cod in BAIRROS_FOCO:
        assert cod in tid, f"bairro-foco {cod} sem território"

    # ------------------------------------------------------------------ observacoes
    obs = []

    def add(territorio_cod, ind, valor, fonte, ano=ANO, nota=None):
        if pd.isna(valor):
            return
        obs.append({"territorio_id": tid[territorio_cod], "indicador_id": iid[ind], "fonte_id": fid[fonte],
                    "ano": int(ano), "valor": round(float(valor), 6), "nota": nota})

    fonte_por_escala = {"bairro": "IBGE_CENSO2022_BAIRRO", "setor": "IBGE_CENSO2022_SETOR", "municipio": "IBGE_CENSO2022_MUNICIPIO"}

    def fonte_de(ind, escala):
        f = dim_of[ind]["fonte"]
        if f in ("IBGE_CENSO2022_BAIRRO",):
            return fonte_por_escala[escala]
        return f

    cods_ibge = [d["codigo"] for d in IND]
    for escala, df in [("bairro", b), ("setor", s), ("municipio", m)]:
        for cod, r in df.iterrows():
            for ind in cods_ibge:
                if ind in df.columns:
                    add(cod, ind, r[ind], fonte_de(ind, escala))

    epe = pd.read_csv(PROCESSED / "epe_residencial_anual.csv")
    for _, r in epe.iterrows():
        add(r["territorio"], r["indicador"], r["valor"], "EPE_ANUARIO", r["ano"],
            nota="Dado estadual/nacional: não atribuir a bairros")

    ivb = pd.read_csv(PROCESSED / "ievs_bairros.csv", dtype={"codigo": str}).set_index("codigo")
    ivs_ = pd.read_csv(PROCESSED / "ievs_setores.csv", dtype={"codigo": str}).set_index("codigo")
    for df, nota in [(ivb, "IEVS exploratório NÃO oficial; relativo a 163 bairros de Salvador"),
                     (ivs_, "IEVS exploratório NÃO oficial; relativo aos setores dos 2 bairros-foco")]:
        for cod, r in df.iterrows():
            for comp, ind in [("ievs", "ievs"), ("renda", "ievs_renda"), ("habitacao", "ievs_habitacao"), ("urbano", "ievs_urbano")]:
                add(cod, ind, r[comp], "IBGE_CENSO2022_BAIRRO" if ind == "ievs" else dim_of[ind]["fonte"], nota=nota)

    ipea = pd.read_csv(PROCESSED / "ipea_ivs.csv", dtype={"codigo": str})
    nid = 5000
    for (nome, cod, tipo), g in ipea.groupby(["territorio_nome", "codigo", "tipo"], dropna=False):
        if tipo == "municipio":
            key = MUN_SALVADOR
        else:
            key = f"UDH:{cod or nome}"
            terr.append({"id": nid, "nome": f"UDH {nome}", "codigo_ibge": str(cod) if cod else None, "tipo": "udh",
                         "territorio_pai_id": 3})
            tid[key] = nid
            nid += 1
        for _, r in g.iterrows():
            add(key, r["indicador"], r["valor"], "IPEA_IVS", r["ano"],
                nota="Escala UDH (Censo 2000/2010); UDH não equivale a bairro" if tipo == "udh" else "Escala municipal")

    # ------------------------------------------------------------------ analises
    analises = [{"id": i, **a} for i, a in enumerate(ANALISES, start=1)]

    # ------------------------------------------------------------------ validações de integridade
    tids = {t["id"] for t in terr}
    assert all(o["territorio_id"] in tids for o in obs)
    chaves = [(o["territorio_id"], o["indicador_id"], o["fonte_id"], o["ano"]) for o in obs]
    assert len(chaves) == len(set(chaves)), "observações duplicadas"
    bairro_ids = {t["id"] for t in terr if t["tipo"] in ("bairro", "setor")}
    epe_ids = {iid[d["codigo"]] for d in EPE_IND}
    assert not any(o["territorio_id"] in bairro_ids and o["indicador_id"] in epe_ids for o in obs), \
        "dado da EPE atribuído a bairro/setor!"

    # ------------------------------------------------------------------ gravação
    def salvar(nome, linhas):
        # Mesmo conjunto de chaves em todas as linhas (exigência da carga em lote do PostgREST).
        todas = list(dict.fromkeys(k for r in linhas for k in r))
        padrao = {"foco": False}
        linhas = [{k: r.get(k, padrao.get(k)) for k in todas} for r in linhas]
        (DB / f"{nome}.json").write_text(json.dumps(linhas, ensure_ascii=False, default=str), encoding="utf-8")
        cols = sorted({k for r in linhas for k in r if k != "geometria"}, key=lambda k: list(linhas[0]).index(k) if k in linhas[0] else 99)
        with open(DB / f"{nome}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(linhas)

    salvar("fontes", fontes)
    salvar("indicadores", indicadores)
    salvar("territorios", terr)
    salvar("observacoes", obs)
    salvar("analises", analises)
    sens = pd.read_csv(PROCESSED / "ievs_sensibilidade.csv", dtype={"codigo": str})
    salvar("ievs_sensibilidade", [
        {"normalizacao": r.normalizacao, "pesos": r.pesos, "territorio_id": tid[r.codigo], "ievs": r.ievs,
         "ranking": int(r.ranking), "n_bairros": int(r.n_bairros), "percentil_vulnerabilidade": r.percentil_vulnerabilidade}
        for r in sens.itertuples()])

    # ------------------------------------------------------------------ catálogo
    o = pd.DataFrame(obs)
    tipo_t = {t["id"]: t["tipo"] for t in terr}
    o["tipo"] = o.territorio_id.map(tipo_t)
    cat = []
    fonte_info = {f["id"]: f for f in fontes}
    for d in indicadores:
        sub = o[o.indicador_id == d["id"]]
        disp = sub.groupby("tipo").size().to_dict()
        anos = sorted(sub.ano.unique().tolist())
        f = fonte_info[d["fonte_id"]]
        cat.append({
            "codigo": d["codigo"], "indicador": d["nome"], "dimensao": d["dimensao"], "classificacao": d["classificacao"],
            "fonte": f["instituicao"], "base": f["titulo"], "arquivo": f["arquivos"], "url": f["url"],
            "ano": (f"{anos[0]}–{anos[-1]}" if len(anos) > 1 else (str(anos[0]) if anos else "—")),
            "unidade": d["unidade"], "escala_geografica": ", ".join(sorted(disp)) if disp else "indisponível",
            "disponibilidade_verificada": "; ".join(f"{k}: {v} valores" for k, v in sorted(disp.items())) or "NÃO (pendente)",
            "formula": d["metodologia"], "justificativa_proxy": d["justificativa"], "limitacoes": d["limitacoes"],
        })
    catdf = pd.DataFrame(cat)
    catdf.to_csv(DOCS / "catalogo_indicadores.csv", index=False, encoding="utf-8-sig")
    gerar_md(catdf, fontes)
    print(f"territorios={len(terr)} indicadores={len(indicadores)} observacoes={len(obs)} analises={len(analises)}")
    print(catdf.groupby(["classificacao"]).size().to_string())


def gerar_md(cat, fontes):
    verif = cat[~cat.disponibilidade_verificada.str.startswith("NÃO")]
    linhas = [
        "# Catálogo de indicadores", "",
        "> Gerado automaticamente por `etl/06_montar_tabelas.py` a partir dos dados processados. "
        "A coluna **Disponibilidade verificada** conta os valores efetivamente carregados por escala geográfica.", "",
        f"**{len(verif)} indicadores com disponibilidade verificada** (de {len(cat)} catalogados). "
        f"Classificação: {', '.join(f'{k}: {v}' for k, v in cat.classificacao.value_counts().items())}.", "",
        "Legenda da classificação: **observado** = valor publicado diretamente pela fonte; **derivado** = cálculo com fórmula "
        "documentada sobre variáveis oficiais; **proxy** = aproximação de fenômeno não medido diretamente (com justificativa e limitações).", "",
        "## Resumo", "",
        "| # | Indicador | Dimensão | Classificação | Fonte | Ano | Unidade | Escala | Disponibilidade verificada |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(cat.itertuples(), start=1):
        linhas.append(f"| {i} | {r.indicador} (`{r.codigo}`) | {r.dimensao} | {r.classificacao} | {r.fonte} | {r.ano} | {r.unidade} | "
                      f"{r.escala_geografica} | {r.disponibilidade_verificada} |")
    linhas += ["", "## Fichas dos indicadores", ""]
    for r in cat.itertuples():
        linhas += [f"### {r.indicador} (`{r.codigo}`)", "",
                   f"- **Dimensão:** {r.dimensao} · **Classificação:** {r.classificacao} · **Unidade:** {r.unidade} · **Ano:** {r.ano}",
                   f"- **Fonte:** {r.fonte}, {r.base}",
                   f"- **Arquivo(s):** {r.arquivo}", f"- **URL:** {r.url}",
                   f"- **Fórmula / variável:** {r.formula}"]
        if r.justificativa_proxy:
            linhas.append(f"- **Justificativa (proxy):** {r.justificativa_proxy}")
        linhas += [f"- **Limitações:** {r.limitacoes}", f"- **Escala / disponibilidade:** {r.disponibilidade_verificada}", ""]
    linhas += ["## Fontes", "", "| Código | Instituição | Base | Escala | URL | Data de acesso |", "|---|---|---|---|---|---|"]
    for f in fontes:
        linhas.append(f"| {f['codigo']} | {f['instituicao']} | {f['titulo']} | {f['escala']} | {f['url']} | {f['data_acesso']} |")
    linhas += ["", (DOCS / "_catalogo_notas.md").read_text(encoding="utf-8") if (DOCS / "_catalogo_notas.md").exists() else ""]
    (DOCS / "catalogo_indicadores.md").write_text("\n".join(linhas), encoding="utf-8")


if __name__ == "__main__":
    main()
