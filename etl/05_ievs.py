"""Etapa 5 do ETL: IEVS - Índice EXPLORATÓRIO de Vulnerabilidade Socioenergética (NÃO oficial).

Dimensões e variáveis (todas do Censo 2022 / IBGE; "↑" = quanto maior, mais vulnerável):
  Renda      : renda média do responsável (↓ inv.), renda mediana do responsável (↓ inv.)
  Habitação  : média de moradores por domicílio (↑), % DPPO SEM esgotamento adequado (↑),
               % população em Favelas e Comunidades Urbanas (↑) [setor: 100 se setor FCU, 0 caso contrário]
  Entorno    : % DPPO em face sem árvores (↑), % SEM via pavimentada (↑), % SEM iluminação pública (↑)

Normalização base: min-max (0-1) com winsorização p5-p95, dentro do conjunto comparado
  - escala bairro: bairros de Salvador com população >= 1.000 e sem ausências
  - escala setor : 172 setores dos dois bairros-foco (resultado relativo aos dois bairros)
IEVS = média ponderada das 3 dimensões (pesos base iguais = 1/3).

Teste de sensibilidade: 4 esquemas de pesos x 3 normalizações (min-max, ranking percentil, z-score
reescalado) -> posição dos bairros-foco e correlação de Spearman entre rankings.

Saídas: ievs_bairros.csv, ievs_setores.csv, ievs_sensibilidade.csv, _ievs_resumo.json
"""
import json

import numpy as np
import pandas as pd

from config import BAIRROS_FOCO, PROCESSED

POP_MIN = 1000
DIM = {
    "renda": [("renda_media_responsavel", -1), ("renda_mediana_responsavel", -1)],
    "habitacao": [("media_moradores", 1), ("sem_esgoto", 1), ("fcu", 1)],
    "urbano": [("pct_sem_arborizacao", 1), ("sem_pavimento", 1), ("sem_iluminacao", 1)],
}
PESOS = {
    "iguais (1/3 cada)": {"renda": 1 / 3, "habitacao": 1 / 3, "urbano": 1 / 3},
    "renda 50%": {"renda": 0.5, "habitacao": 0.25, "urbano": 0.25},
    "habitação 50%": {"renda": 0.25, "habitacao": 0.5, "urbano": 0.25},
    "entorno 50%": {"renda": 0.25, "habitacao": 0.25, "urbano": 0.5},
}


def norm(s, metodo):
    if metodo == "min-max":
        # winsorização p5-p95 para que valores extremos (ex.: setores de renda muito alta) não achatem a escala
        s = s.clip(s.quantile(0.05), s.quantile(0.95))
        r = s.max() - s.min()
        return (s - s.min()) / r if r > 0 else s * 0
    if metodo == "percentil":
        return s.rank(pct=True, method="average")
    if metodo == "z-score":
        z = (s - s.mean()) / s.std(ddof=0) if s.std(ddof=0) > 0 else s * 0
        z = z.clip(-3, 3)
        return (z + 3) / 6
    raise ValueError(metodo)


def preparar(df, nivel):
    x = pd.DataFrame(index=df.index)
    for c in ["renda_media_responsavel", "renda_mediana_responsavel", "media_moradores", "pct_sem_arborizacao"]:
        x[c] = df[c]
    x["sem_esgoto"] = 100 - df["pct_esgoto_adequado"]
    x["sem_pavimento"] = 100 - df["pct_via_pavimentada"]
    x["sem_iluminacao"] = 100 - df["pct_iluminacao_publica"]
    x["fcu"] = df["pct_pop_fcu"] if nivel == "bairro" else np.where(df["em_fcu"], 100.0, 0.0)
    return x


def calcular(x, metodo="min-max", pesos=PESOS["iguais (1/3 cada)"]):
    comp = pd.DataFrame(index=x.index)
    for dim, vars_ in DIM.items():
        partes = []
        for v, sentido in vars_:
            n = norm(x[v], metodo)
            partes.append(n if sentido > 0 else 1 - n)
        comp[dim] = pd.concat(partes, axis=1).mean(axis=1)
    comp["ievs"] = sum(comp[d] * w for d, w in pesos.items())
    return comp


def main():
    b = pd.read_csv(PROCESSED / "ibge_bairros_salvador.csv", dtype={"codigo": str}).set_index("codigo")
    s = pd.read_csv(PROCESSED / "ibge_setores_foco.csv", dtype={"codigo": str, "CD_BAIRRO": str}).set_index("codigo")

    xb_all = preparar(b, "bairro")
    elegiveis = (b["populacao"] >= POP_MIN) & xb_all.notna().all(axis=1)
    xb = xb_all[elegiveis]
    excluidos = b.loc[~elegiveis, ["nome", "populacao"]].reset_index().to_dict("records")

    xs_all = preparar(s, "setor")
    s_ok = xs_all.notna().all(axis=1)
    xs = xs_all[s_ok]

    base_b = calcular(xb)
    base_b["ranking"] = base_b["ievs"].rank(ascending=False, method="min").astype(int)
    base_b["n"] = len(base_b)
    base_b.join(b[["nome"]]).to_csv(PROCESSED / "ievs_bairros.csv", encoding="utf-8")
    base_s = calcular(xs)
    base_s = base_s.join(s[["CD_BAIRRO"]])
    base_s.to_csv(PROCESSED / "ievs_setores.csv", encoding="utf-8")

    # ---- Sensibilidade ---------------------------------------------------------------
    linhas, rankings = [], {}
    for metodo in ["min-max", "percentil", "z-score"]:
        for nome_p, pesos in PESOS.items():
            c = calcular(xb, metodo, pesos)
            rk = c["ievs"].rank(ascending=False, method="min")
            rankings[(metodo, nome_p)] = rk
            for cod in BAIRROS_FOCO:
                linhas.append({"normalizacao": metodo, "pesos": nome_p, "codigo": cod, "bairro": BAIRROS_FOCO[cod],
                               "ievs": round(float(c.loc[cod, "ievs"]), 4), "ranking": int(rk.loc[cod]), "n_bairros": len(c),
                               "percentil_vulnerabilidade": round(100 * (1 - (rk.loc[cod] - 1) / len(c)), 1)})
    sens = pd.DataFrame(linhas)
    sens.to_csv(PROCESSED / "ievs_sensibilidade.csv", index=False, encoding="utf-8")
    ref = rankings[("min-max", "iguais (1/3 cada)")]
    spearman = {f"{m} | {p}": round(float(ref.corr(r, method="spearman")), 3) for (m, p), r in rankings.items()}
    # Setores: estabilidade da ordem entre esquemas
    ref_s = calcular(xs)["ievs"]
    spearman_s = {f"{m} | {p}": round(float(ref_s.corr(calcular(xs, m, w)["ievs"], method="spearman")), 3)
                  for m in ["min-max", "percentil", "z-score"] for p, w in PESOS.items()}
    med_setor = base_s.groupby("CD_BAIRRO")[["renda", "habitacao", "urbano", "ievs"]].median().round(3)

    resumo = {
        "bairros_elegiveis": int(elegiveis.sum()), "bairros_excluidos": excluidos, "pop_min": POP_MIN,
        "setores_validos": int(s_ok.sum()), "setores_sem_dados": s.index[~s_ok].tolist(),
        "foco_base": base_b.loc[list(BAIRROS_FOCO)].round(4).reset_index().to_dict("records"),
        "ranking_min_max_por_cenario": sens[sens.normalizacao == "min-max"][["bairro", "pesos", "ranking", "ievs"]].to_dict("records"),
        "faixa_ranking_foco": {BAIRROS_FOCO[c]: [int(sens[sens.codigo == c].ranking.min()), int(sens[sens.codigo == c].ranking.max())]
                               for c in BAIRROS_FOCO},
        "spearman_vs_base_bairros": spearman, "spearman_vs_base_setores": spearman_s,
        "mediana_setores_por_bairro": med_setor.reset_index().to_dict("records"),
    }
    (PROCESSED / "_ievs_resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: resumo[k] for k in ["bairros_elegiveis", "setores_validos", "foco_base", "faixa_ranking_foco",
                                             "mediana_setores_por_bairro"]}, ensure_ascii=False, indent=1))
    print("spearman min:", min(spearman.values()), "setores min:", min(spearman_s.values()))


if __name__ == "__main__":
    main()
