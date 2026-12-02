"""Leitura padronizada dos agregados do Censo 2022 (CSV dentro de .zip, ';', latin-1, decimal ',')."""
import io
import zipfile

import numpy as np
import pandas as pd

# Marcadores de ausência usados pelo IBGE nos agregados:
#  "X"  -> valor suprimido por sigilo (setores com poucos domicílios)
#  "."  -> não se aplica / sem informação
#  ""   -> vazio
MISSING = {"X", ".", "", "-", "..", "..."}


def _decode(raw: bytes) -> str:
    for enc in ("utf-8", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    raise ValueError("encoding desconhecido")


def ler_zip(path, chave, filtro_prefixo=None, colunas=None):
    """Lê o primeiro CSV de um .zip do IBGE.

    chave: coluna de código (CD_SETOR, CD_BAIRRO, CD_MUN)
    filtro_prefixo: mantém só linhas cujo código começa com este prefixo (ex.: '2927408')
    colunas: lista de variáveis a manter (além da chave); None = todas
    Retorna (DataFrame numérico indexado pela chave, estatísticas de ausência)
    """
    with zipfile.ZipFile(path) as z:
        nome = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
        texto = _decode(z.read(nome))
    df = pd.read_csv(io.StringIO(texto), sep=";", dtype=str, keep_default_na=False)
    df.columns = [c.strip().upper() for c in df.columns]
    chave = chave.upper()
    if chave not in df.columns:  # alguns arquivos usam "setor" ou "CD_setor" como chave
        df = df.rename(columns={df.columns[0]: chave})
    df[chave] = df[chave].str.strip()
    if filtro_prefixo:
        df = df[df[chave].str.startswith(filtro_prefixo)]
    nomes = [c for c in df.columns if c.startswith("NM_")]
    if colunas is not None:
        colunas = [c.upper() for c in colunas]
        faltando = [c for c in colunas if c not in df.columns]
        if faltando:
            raise KeyError(f"{path}: variáveis ausentes {faltando}")
        df = df[[chave] + nomes + colunas]
    vars_ = [c for c in df.columns if c.startswith("V") or c == "AREA_KM2"]
    stats = {"arquivo": str(path), "linhas": len(df), "suprimidos_X": 0, "vazios": 0}
    for c in vars_:
        s = df[c].str.strip()
        stats["suprimidos_X"] += int((s == "X").sum())
        stats["vazios"] += int(s.isin(MISSING - {"X"}).sum())
        # Os CSVs do IBGE usam vírgula decimal e não usam separador de milhar.
        s = s.where(~s.isin(MISSING), None).str.replace(",", ".", regex=False)
        df[c] = pd.to_numeric(s, errors="coerce")
    df = df.set_index(chave)
    if df.index.duplicated().any():
        raise ValueError(f"{path}: códigos duplicados em {chave}")
    return df, stats


def pct(num, den):
    """Percentual com proteção para denominador zero/ausente."""
    num = pd.to_numeric(num, errors="coerce")
    den = pd.to_numeric(den, errors="coerce")
    out = 100.0 * num / den
    return out.where(den > 0, np.nan)
