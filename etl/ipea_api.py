"""Download automático do IVS (IPEA - Atlas da Vulnerabilidade Social) para Salvador.

A plataforma https://ivs.ipea.gov.br/ não publica link direto de arquivo, mas a própria página
"Consulta > Tabela" consome uma API JSON pública (POST https://ivs.ipea.gov.br/api/api/getgrid).
Este módulo reproduz exatamente a requisição que a página faz, selecionando:
  - territórios: o município de Salvador (id_municipio 926 na plataforma) e todas as UDHs de Salvador
    (listadas por GET /udhbymunicipio?ibge=2927408);
  - indicadores: IVS e os três subíndices, fonte Censo (2000 e 2010).
Saída: data/raw/ipea/ivs_salvador_municipio_udh.csv (formato lido por 04_ipea.py).
"""
import csv
import json

import requests

API = "https://ivs.ipea.gov.br/api/api/"
URL_CONSULTA = API + "getgrid"
IBGE_SALVADOR = "2927408"
HEADERS = {"User-Agent": "observatorio-socioenergetico-etl/1.0", "Content-Type": "application/json"}
# id_variavel na plataforma (fonte 1 = Censo) -> rótulo de coluna reconhecido por 04_ipea.py
VARIAVEIS = {1: "IVS", 2: "IVS Infraestrutura Urbana", 3: "IVS Capital Humano", 4: "IVS Renda e Trabalho"}


def _udhs_salvador():
    udhs, pagina = [], 1
    while True:
        r = requests.get(f"{API}udhbymunicipio", params={"ibge": IBGE_SALVADOR, "page": pagina, "filter": ""},
                         headers=HEADERS, timeout=120)
        r.raise_for_status()
        d = r.json()
        udhs += [{"id_udh": x["id_udh"], "nome": x["nome"], "codigo_ibge": x["codigo_ibge"],
                  "fk_municipio": x["fk_municipio"]} for x in d["data"]]
        if pagina >= d["last_page"]:
            return udhs
        pagina += 1


def _corpo(id_municipio, ids_udh):
    territorios = []
    for sigla in ["pais", "regiao", "estado", "municipio", "rm", "udh", "outros_territorios"]:
        itens = {"municipio": [id_municipio], "udh": ids_udh}.get(sigla, [-1])
        territorios.append({"sigla": sigla, "selectedAll": False, "delete": False, "itens": itens})
    multiselect = {s: {"sigla": s, "selected": []}
                   for s in ["pais", "regiao", "estado", "municipio", "rm", "udh", "outros_territorios"]}
    return {
        "indicadores": {"variaveis": [{"id_variavel": v, "fk_fonte": 1} for v in VARIAVEIS],
                        "indices": [], "subtemas": [], "allSelected": False},
        "pagination": {"current_page": 1, "last_page": 0, "per_page": 1000, "total": 0, "from": 0, "to": 0},
        "ordenation": {"default": "asc"}, "territorios": territorios, "desagregacao": [], "ano": [],
        "multiselectTerritorio": multiselect, "exportacao": False,
    }


def baixar_ivs(destino):
    """Baixa IVS + subíndices (2000, 2010) de Salvador e suas UDHs. Retorna nº de linhas gravadas."""
    udhs = _udhs_salvador()
    id_mun = udhs[0]["fk_municipio"]
    r = requests.post(URL_CONSULTA, data=json.dumps(_corpo(id_mun, [u["id_udh"] for u in udhs])),
                      headers=HEADERS, timeout=300)
    r.raise_for_status()
    res = r.json()
    # colunas "z_<id_variavel>_<id_ano>" -> (rótulo, ano)
    cols = {c["field"]: (VARIAVEIS[int(c["field"].split("_")[1])], c["year"])
            for c in res["columns"] if c["field"].startswith("z_")}
    cod_por_nome = {u["nome"].strip(): u["codigo_ibge"] for u in udhs}
    linhas = []
    for row in res["data"]:
        nome = row["espacialidade"]
        if nome.startswith("Salvador (BA)"):
            nome_limpo, codigo = "Salvador", IBGE_SALVADOR
        else:
            nome_limpo = nome.replace(" (Salvador, RM Salvador)", "").strip()
            codigo = cod_por_nome.get(nome_limpo)
            if codigo is None:
                raise ValueError(f"UDH sem código IBGE: {nome!r}")
        por_ano = {}
        for campo, (rotulo, ano) in cols.items():
            por_ano.setdefault(ano, {})[rotulo] = row.get(campo)
        for ano, vals in sorted(por_ano.items()):
            linhas.append({"Territorialidade": nome_limpo, "Codigo IBGE": codigo, "Ano": ano, **vals})
    if len(linhas) < 2 * (len(udhs) + 1):
        raise ValueError(f"resposta incompleta da API do IVS: {len(linhas)} linhas")
    destino.parent.mkdir(parents=True, exist_ok=True)
    with open(destino, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["Territorialidade", "Codigo IBGE", "Ano", *VARIAVEIS.values()], delimiter=";")
        w.writeheader()
        w.writerows(linhas)
    return len(linhas)
