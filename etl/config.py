"""Configuração central do ETL do Observatório de Vulnerabilidade Socioenergética de Salvador.

Todas as URLs apontam para fontes oficiais (IBGE, IPEA, EPE). Nenhum valor é digitado à mão:
os números vêm dos arquivos baixados por 01_download.py.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
DOCS = ROOT / "docs"

# --- Territórios-alvo --------------------------------------------------------
UF_BA = "29"
MUN_SALVADOR = "2927408"
BAIRROS_FOCO = {
    "2927408018": "Beiru / Tancredo Neves",  # nome composto oficial na malha de bairros IBGE 2022
    "2927408117": "Pernambués",
}
ANO_CENSO = 2022
SALARIO_MINIMO_2022 = 1212.0  # Lei 14.358/2022; usado só como referência de faixa (ver catálogo)

# --- URLs oficiais ------------------------------------------------------------
IBGE_FTP = "https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022"
AGS = f"{IBGE_FTP}/Agregados_por_Setores_Censitarios"
ENT = f"{IBGE_FTP}/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios"
REN = f"{IBGE_FTP}/Agregados_por_Setores_Censitarios_Rendimento_do_Responsavel"

# (url, caminho local relativo a data/raw)
DOWNLOADS = [
    # Agregados por bairro
    (f"{AGS}/Agregados_por_Bairro_csv/Agregados_por_bairros_basico_BR_20260520.zip", "ibge/Agregados_por_bairros_basico_BR_20260520.zip"),
    (f"{AGS}/Agregados_por_Bairro_csv/Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip", "ibge/Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip"),
    (f"{AGS}/Agregados_por_Bairro_csv/Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip", "ibge/Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip"),
    (f"{AGS}/Agregados_por_Bairro_csv/Agregados_por_bairros_demografia_BR.zip", "ibge/Agregados_por_bairros_demografia_BR.zip"),
    (f"{AGS}/Agregados_por_Bairro_csv/Agregados_por_bairros_alfabetizacao_BR.zip", "ibge/Agregados_por_bairros_alfabetizacao_BR.zip"),
    (f"{AGS}/Agregados_por_Bairro_csv/Agregados_por_bairros_cor_ou_raca_BR.zip", "ibge/Agregados_por_bairros_cor_ou_raca_BR.zip"),
    (f"{REN}/Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip", "ibge/renda/Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip"),
    (f"{ENT}/Agregados_por_Bairro_csv/Agregados_por_bairros_entorno_domic%c3%adlios_BR.zip", "ibge/entorno/bairros_entorno_domic%c3%adlios.zip"),
    # Agregados por município (referência Salvador)
    (f"{AGS}/Agregados_por_Municipio_csv/Agregados_por_municipios_basico_BR_20260520.zip", "ibge/municipio/Agregados_por_municipios_basico_BR_20260520.zip"),
    (f"{AGS}/Agregados_por_Municipio_csv/Agregados_por_municipios_caracteristicas_domicilio1_BR_20261021.zip", "ibge/municipio/Agregados_por_municipios_caracteristicas_domicilio1_BR_20261021.zip"),
    (f"{AGS}/Agregados_por_Municipio_csv/Agregados_por_municipios_caracteristicas_domicilio2_BR_20250417.zip", "ibge/municipio/Agregados_por_municipios_caracteristicas_domicilio2_BR_20250417.zip"),
    (f"{AGS}/Agregados_por_Municipio_csv/Agregados_por_municipios_demografia_BR.zip", "ibge/municipio/Agregados_por_municipios_demografia_BR.zip"),
    (f"{AGS}/Agregados_por_Municipio_csv/Agregados_por_municipios_alfabetizacao_BR.zip", "ibge/municipio/Agregados_por_municipios_alfabetizacao_BR.zip"),
    (f"{AGS}/Agregados_por_Municipio_csv/Agregados_por_municipios_cor_ou_raca_BR.zip", "ibge/municipio/Agregados_por_municipios_cor_ou_raca_BR.zip"),
    (f"{REN}/Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip", "ibge/renda/Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip"),
    (f"{ENT}/Agregados_por_Municipio_csv/Agregados_por_municipios_entorno_domic%c3%adlios_BR.zip", "ibge/entorno/municipios_entorno_domic%c3%adlios.zip"),
    # Agregados por setor censitário
    (f"{AGS}/Agregados_por_Setor_csv/Agregados_por_setores_basico_BR_20260520.zip", "ibge/setores/Agregados_por_setores_basico_BR_20260520.zip"),
    (f"{AGS}/Agregados_por_Setor_csv/Agregados_por_setores_caracteristicas_domicilio2_BR_20250417.zip", "ibge/setores/Agregados_por_setores_caracteristicas_domicilio2_BR_20250417.zip"),
    (f"{AGS}/Agregados_por_Setor_csv/Agregados_por_setores_demografia_BR.zip", "ibge/setores/Agregados_por_setores_demografia_BR.zip"),
    (f"{REN}/Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip", "ibge/renda/Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip"),
    (f"{ENT}/Agregados_por_Setor_csv/Agregados_por_setores_entorno_domic%c3%adlios_BR.zip", "ibge/entorno/setores_entorno_domic%c3%adlios.zip"),
    # Malhas com atributos (limites oficiais 2022)
    (f"{AGS}/malha_com_atributos/bairros/gpkg/UF/BA/BA_bairros_CD2022.gpkg", "ibge/BA_bairros_CD2022.gpkg"),
    (f"{AGS}/malha_com_atributos/setores/gpkg/UF/BA/BA_setores_CD2022.gpkg", "ibge/setores/BA_setores_CD2022.gpkg"),
    # Dicionários
    (f"{AGS}/dicionario_de_dados_agregados_por_setores_censitarios_20261113.xlsx", "ibge/dicionario_de_dados_agregados_por_setores_censitarios_20261113.xlsx"),
    (f"{REN}/dicionario_de_dados_renda_responsavel_20260508.xlsx", "ibge/renda/dicionario_de_dados_renda_responsavel_20260508.xlsx"),
    (f"{ENT}/dicionarios_de_dados_entorno.zip", "ibge/entorno/dicionarios_de_dados_entorno.zip"),
    # EPE - Anuário Estatístico de Energia Elétrica (dados abertos, mensal por UF)
    ("https://www.epe.gov.br/sites-pt/publicacoes-dados-abertos/dados-abertos/Documents/Dados%20brutos.xlsx", "epe/epe_anuario_dados_abertos.xlsx"),
]

# IPEA - Atlas da Vulnerabilidade Social: baixado da API pública da plataforma por etl/ipea_api.py
IPEA_DIR = RAW / "ipea"

# Identificação das fontes (tabela `fontes`)
FONTES = [
    {"codigo": "IBGE_CENSO2022_BAIRRO", "instituicao": "IBGE", "titulo": "Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)",
     "url": f"{AGS}/Agregados_por_Bairro_csv/", "escala": "bairro"},
    {"codigo": "IBGE_CENSO2022_SETOR", "instituicao": "IBGE", "titulo": "Censo Demográfico 2022 - Agregados por setor censitário",
     "url": f"{AGS}/Agregados_por_Setor_csv/", "escala": "setor censitário"},
    {"codigo": "IBGE_CENSO2022_MUNICIPIO", "instituicao": "IBGE", "titulo": "Censo Demográfico 2022 - Agregados por município",
     "url": f"{AGS}/Agregados_por_Municipio_csv/", "escala": "município"},
    {"codigo": "IBGE_CENSO2022_RENDA", "instituicao": "IBGE", "titulo": "Censo Demográfico 2022 - Rendimento do responsável (agregados por bairro, setor e município)",
     "url": f"{REN}/", "escala": "bairro / setor / município"},
    {"codigo": "IBGE_CENSO2022_ENTORNO", "instituicao": "IBGE", "titulo": "Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios",
     "url": f"{ENT}/", "escala": "bairro / setor / município"},
    {"codigo": "IBGE_MALHA2022", "instituicao": "IBGE", "titulo": "Malha de setores censitários e de bairros 2022 com atributos (GeoPackage, BA)",
     "url": f"{AGS}/malha_com_atributos/", "escala": "setor / bairro"},
    {"codigo": "IPEA_IVS", "instituicao": "IPEA", "titulo": "Atlas da Vulnerabilidade Social - IVS e subíndices (Censo 2000/2010)",
     "url": "https://ivs.ipea.gov.br/", "escala": "UDH / município"},
    {"codigo": "EPE_ANUARIO", "instituicao": "EPE", "titulo": "Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)",
     "url": "https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica", "escala": "estado (UF)"},
]
