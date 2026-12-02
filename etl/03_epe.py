"""Etapa 3 do ETL: EPE - Anuário Estatístico de Energia Elétrica (dados abertos mensais por UF).

Gera séries ANUAIS para a Bahia (território do tipo "estado") e para o Brasil (tipo "pais", referência).
Regra metodológica: estes valores NUNCA são atribuídos a bairros.

Saída: data/processed/epe_residencial_anual.csv (formato longo: territorio, ano, indicador, valor)
       data/processed/epe_faixas_consumo_ba.csv (distribuição de consumidores por faixa, dezembro)
"""
import json

import pandas as pd

from config import PROCESSED, RAW

ARQ = RAW / "epe" / "epe_anuario_dados_abertos.xlsx"
N1, N2 = "Setor Econômico - N1", "Setor Econômico - N2"


def series(df):
    """df: linhas residenciais de um território. Retorna DataFrame anual com os indicadores."""
    df = df.copy()
    df["ano"] = df["Data"].str[:4].astype(int)
    df["mes"] = df["Data"].str[4:6].astype(int)
    br = df[N2] == "Baixa Renda"
    out = pd.DataFrame({
        "epe_consumo_residencial": df.groupby("ano")["Consumo"].sum() / 1000.0,  # MWh -> GWh
        "epe_consumo_res_baixa_renda": df[br].groupby("ano")["Consumo"].sum() / 1000.0,
    })
    dez = df[df.mes == 12]
    out["epe_consumidores_residenciais"] = dez.groupby("ano")["Consumidores"].sum()
    out["epe_consumidores_baixa_renda"] = dez[br.loc[dez.index]].groupby("ano")["Consumidores"].sum()
    out["epe_pct_consumidores_baixa_renda"] = 100 * out["epe_consumidores_baixa_renda"] / out["epe_consumidores_residenciais"]
    cons_mes = df.groupby("ano")["Consumidores"].sum()  # soma de 12 meses = consumidores-mês
    cons_mes_br = df[br].groupby("ano")["Consumidores"].sum()
    out["epe_consumo_medio_residencial"] = df.groupby("ano")["Consumo"].sum() * 1000 / cons_mes  # kWh/consumidor-mês
    out["epe_consumo_medio_baixa_renda"] = df[br].groupby("ano")["Consumo"].sum() * 1000 / cons_mes_br
    bt = dez[dez["Tipo Tensão - N1"].str.startswith("B")]
    baixo = bt["Faixa de Consumo N2"].isin(["0-30 kWh", "31-100 kWh"])
    out["epe_pct_res_ate_100kwh"] = 100 * bt[baixo].groupby("ano")["Consumidores"].sum() / bt.groupby("ano")["Consumidores"].sum()
    meses = df.groupby("ano")["mes"].nunique()
    return out, meses


def main():
    d = pd.read_excel(ARQ, dtype={"Data": str})
    d.columns = [c.strip() for c in d.columns]
    esperado = {"Data", "TipoConsumidor", "UF", N1, N2, "Consumidores", "Consumo", "Faixa de Consumo N2", "Tipo Tensão - N1"}
    assert esperado <= set(d.columns), f"colunas ausentes: {esperado - set(d.columns)}"
    stats = {"linhas_total": int(len(d)), "periodo": [d.Data.min(), d.Data.max()],
             "ufs": int(d.UF.nunique()), "nulos_consumo": int(d.Consumo.isna().sum()),
             "nulos_consumidores": int(d.Consumidores.isna().sum()),
             "consumo_negativo": int((d.Consumo < 0).sum())}
    res = d[d[N1] == "Residencial"]
    rba = res[res.UF == "BA"]
    stats.update({"linhas_residencial_BA": int(len(rba)), "nulos_consumo_residencial_BA": int(rba.Consumo.isna().sum()),
                  "nulos_consumidores_residencial_BA": int(rba.Consumidores.isna().sum()),
                  "negativos_residencial_BA": int((rba.Consumo < 0).sum()),
                  "tratamento_nulos": "células vazias tratadas como ausentes (ignoradas na soma); não houve imputação"})
    # Verificação de dupla contagem: não deve haver linhas 'TOTAL' em N2 para residencial
    assert not (res[N2] == "TOTAL").any(), "linhas agregadas TOTAL em N2 residencial -> risco de dupla contagem"

    linhas = []
    for terr, sub in [("BA", res[res.UF == "BA"]), ("BR", res)]:
        s, meses = series(sub)
        incompletos = meses[meses < 12].index.tolist()
        stats[f"anos_incompletos_{terr}"] = incompletos
        s = s.drop(index=incompletos)
        for ano, row in s.iterrows():
            for ind, val in row.items():
                linhas.append({"territorio": terr, "ano": int(ano), "indicador": ind, "valor": float(val)})
    out = pd.DataFrame(linhas)
    out.to_csv(PROCESSED / "epe_residencial_anual.csv", index=False, encoding="utf-8")

    # Distribuição por faixa (BA, dezembro do último ano completo)
    ba = res[(res.UF == "BA")].copy()
    ult = int(out[out.territorio == "BA"].ano.max())
    dez = ba[ba.Data == f"{ult}1201"]
    fx = dez.groupby([N2, "Faixa de Consumo N2"])["Consumidores"].sum().reset_index()
    fx.columns = ["subclasse", "faixa", "consumidores"]
    fx["ano"] = ult
    fx.to_csv(PROCESSED / "epe_faixas_consumo_ba.csv", index=False, encoding="utf-8")

    (PROCESSED / "_stats_epe.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(out[out.territorio == "BA"].pivot(index="ano", columns="indicador", values="valor").round(1).to_string())
    print(stats)


if __name__ == "__main__":
    main()
