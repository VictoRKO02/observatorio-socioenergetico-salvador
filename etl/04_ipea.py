"""Etapa 4 do ETL: IPEA - Atlas da Vulnerabilidade Social (IVS).

A tabela é baixada da API pública da plataforma por etl/ipea_api.py (chamado em 01_download.py) e salva
em data/raw/ipea/. Uma exportação manual (CSV ou XLSX) também é aceita: este script detecta as colunas por nome.

Escala usada: UDH (Unidade de Desenvolvimento Humano, Censo 2010/2000) e município de Salvador.
ATENÇÃO: UDH ≠ bairro. As UDHs que contêm "Beiru", "Tancredo" ou "Pernambu" no nome são mantidas
como territórios do tipo "udh", sem conversão para bairro.

Saída: data/processed/ipea_ivs.csv (territorio_nome, codigo, tipo, ano, indicador, valor)
"""
import json
import re
import unicodedata

import pandas as pd

from config import IPEA_DIR, PROCESSED

PADROES_FOCO = re.compile(r"beiru|tancredo|pernambu", re.I)
COLS = {
    "ivs_infraestrutura": re.compile(r"infraestrutura", re.I),
    "ivs_capital_humano": re.compile(r"capital\s*humano", re.I),
    "ivs_renda_trabalho": re.compile(r"renda\s*e\s*trabalho", re.I),
    "ivs": re.compile(r"^\s*(ivs|[ií]ndice de vulnerabilidade social)\s*$", re.I),
}


def _sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFKD", str(s)) if not unicodedata.combining(c))


def ler_arquivo(p):
    if p.suffix.lower() in (".xlsx", ".xls"):
        return pd.read_excel(p)
    for enc in ("utf-8-sig", "latin-1"):
        for sep in (";", ",", "\t"):
            try:
                df = pd.read_csv(p, sep=sep, encoding=enc)
                if df.shape[1] > 2:
                    return df
            except Exception:  # noqa: BLE001
                continue
    raise ValueError(f"não consegui ler {p}")


def main():
    arquivos = [p for p in IPEA_DIR.glob("*") if p.suffix.lower() in (".csv", ".xlsx", ".xls")] if IPEA_DIR.exists() else []
    stats = {"arquivos": [p.name for p in arquivos]}
    if not arquivos:
        print("[aviso] sem arquivo do IPEA em data/raw/ipea/ -> ipea_ivs.csv vazio (IVS ficará indisponível no painel)")
        pd.DataFrame(columns=["territorio_nome", "codigo", "tipo", "ano", "indicador", "valor"]).to_csv(
            PROCESSED / "ipea_ivs.csv", index=False)
        stats["status"] = "ausente"
        (PROCESSED / "_stats_ipea.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
        return

    linhas = []
    for p in arquivos:
        df = ler_arquivo(p)
        df.columns = [str(c).strip() for c in df.columns]
        low = {c: _sem_acento(c).lower() for c in df.columns}
        col_nome = next(c for c in df.columns if re.search(r"territ|nome|udh|lugar", low[c]))
        col_cod = next((c for c in df.columns if re.search(r"cod|ibge", low[c])), None)
        col_ano = next((c for c in df.columns if re.search(r"^ano$|ano", low[c])), None)
        mapa = {}
        for ind, rx in COLS.items():
            c = next((c for c in df.columns if rx.search(c) and c not in mapa.values()), None)
            if c:
                mapa[ind] = c
        # formato largo com ano no nome da coluna (ex.: "IVS 2010")
        for _, r in df.iterrows():
            nome = str(r[col_nome]).strip()
            cod = str(r[col_cod]).strip() if col_cod else ""
            tipo = "udh" if len(re.sub(r"\D", "", cod)) >= 10 or "/" in nome else "municipio"
            for ind, c in mapa.items():
                anos = [int(r[col_ano])] if col_ano else [int(m) for m in re.findall(r"(20\d\d|19\d\d)", c)] or [2010]
                v = pd.to_numeric(str(r[c]).replace(",", "."), errors="coerce")
                if pd.notna(v):
                    linhas.append({"territorio_nome": nome, "codigo": cod, "tipo": tipo, "ano": anos[0], "indicador": ind,
                                   "valor": float(v)})
    out = pd.DataFrame(linhas).drop_duplicates()
    foco = out[out.territorio_nome.str.contains(PADROES_FOCO) | out.territorio_nome.str.fullmatch("Salvador.*", case=False)]
    foco.to_csv(PROCESSED / "ipea_ivs.csv", index=False, encoding="utf-8")
    stats.update({"status": "ok", "linhas_lidas": len(out), "linhas_foco": len(foco),
                  "territorios_foco": sorted(foco.territorio_nome.unique().tolist()),
                  "fora_do_intervalo_0_1": int(((foco.valor < 0) | (foco.valor > 1)).sum())})
    (PROCESSED / "_stats_ipea.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(foco.pivot_table(index=["territorio_nome", "ano"], columns="indicador", values="valor").to_string())


if __name__ == "__main__":
    main()
