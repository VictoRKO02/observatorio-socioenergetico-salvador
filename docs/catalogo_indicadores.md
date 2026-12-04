# Catálogo de indicadores

> Gerado automaticamente por `etl/06_montar_tabelas.py` a partir dos dados processados. A coluna **Disponibilidade verificada** conta os valores efetivamente carregados por escala geográfica.

**46 indicadores com disponibilidade verificada** (de 46 catalogados). Classificação: derivado: 23, observado: 15, proxy: 8.

Legenda da classificação: **observado** = valor publicado diretamente pela fonte; **derivado** = cálculo com fórmula documentada sobre variáveis oficiais; **proxy** = aproximação de fenômeno não medido diretamente (com justificativa e limitações).

## Resumo

| # | Indicador | Dimensão | Classificação | Fonte | Ano | Unidade | Escala | Disponibilidade verificada |
|---|---|---|---|---|---|---|---|---|
| 1 | População residente (`populacao`) | demografica | observado | IBGE | 2022 | pessoas | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 172 valores |
| 2 | Domicílios recenseados (`domicilios_total`) | demografica | observado | IBGE | 2022 | domicílios | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 172 valores |
| 3 | Domicílios particulares ocupados (`domicilios_ocupados`) | demografica | observado | IBGE | 2022 | domicílios | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 172 valores |
| 4 | Média de moradores por domicílio (`media_moradores`) | demografica | observado | IBGE | 2022 | moradores/domicílio | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 172 valores |
| 5 | Área territorial (`area_km2`) | demografica | observado | IBGE | 2022 | km² | bairro, municipio, setor | bairro: 170 valores; municipio: 1 valores; setor: 172 valores |
| 6 | Densidade demográfica (`densidade_demografica`) | demografica | derivado | IBGE | 2022 | hab/km² | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 172 valores |
| 7 | População de 0 a 14 anos (`pct_0_14`) | demografica | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 169 valores |
| 8 | População de 60 anos ou mais (`pct_60_mais`) | demografica | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 9 | População feminina (`pct_mulheres`) | demografica | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 10 | Rendimento médio do responsável (`renda_media_responsavel`) | economica | observado | IBGE | 2022 | R$ (2022) | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 11 | Rendimento mediano do responsável (`renda_mediana_responsavel`) | economica | observado | IBGE | 2022 | R$ (2022) | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 12 | Mediana do rendimento do responsável em salários mínimos (`renda_mediana_sm`) | economica | derivado | IBGE | 2022 | salários mínimos | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 13 | Renda média do responsável relativa a Salvador (`razao_renda_media_salvador`) | economica | derivado | IBGE | 2022 | razão (Salvador = 1) | bairro, setor | bairro: 169 valores; setor: 171 valores |
| 14 | Taxa de analfabetismo (15 anos ou mais) (`taxa_analfabetismo`) | social | derivado | IBGE | 2022 | % | bairro, municipio | bairro: 169 valores; municipio: 1 valores |
| 15 | População preta ou parda (`pct_preta_parda`) | social | derivado | IBGE | 2022 | % | bairro, municipio | bairro: 169 valores; municipio: 1 valores |
| 16 | População em setores de Favelas e Comunidades Urbanas (`pct_pop_fcu`) | social | derivado | IBGE | 2022 | % | bairro, municipio | bairro: 169 valores; municipio: 1 valores |
| 17 | Domicílios com abastecimento pela rede geral (`pct_agua_rede`) | habitacional | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 18 | Domicílios com água canalizada até dentro de casa (`pct_agua_canalizada`) | habitacional | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 19 | Domicílios com esgotamento adequado (`pct_esgoto_adequado`) | habitacional | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 171 valores |
| 20 | Domicílios com lixo coletado (`pct_lixo_coletado`) | habitacional | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 160 valores |
| 21 | Domicílios sem banheiro de uso exclusivo (`pct_sem_banheiro_exclusivo`) | habitacional | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 139 valores |
| 22 | Domicílios com 5 ou mais moradores (`pct_dom_5mais_moradores`) | habitacional | proxy | IBGE | 2022 | % | bairro, municipio | bairro: 169 valores; municipio: 1 valores |
| 23 | Domicílios em cômodos/cortiço ou estrutura degradada (`pct_habitacao_precaria`) | habitacional | proxy | IBGE | 2022 | % | bairro, municipio | bairro: 169 valores; municipio: 1 valores |
| 24 | Domicílios do tipo apartamento (`pct_apartamento`) | habitacional | derivado | IBGE | 2022 | % | bairro, municipio | bairro: 169 valores; municipio: 1 valores |
| 25 | Domicílios em face com iluminação pública (`pct_iluminacao_publica`) | urbana | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 169 valores |
| 26 | Domicílios em face com via pavimentada (`pct_via_pavimentada`) | urbana | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 169 valores |
| 27 | Domicílios em face com bueiro/boca de lobo (`pct_bueiro`) | urbana | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 169 valores |
| 28 | Domicílios em face com calçada (`pct_calcada`) | urbana | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 169 valores |
| 29 | Domicílios em face com ponto de ônibus (`pct_ponto_onibus`) | urbana | derivado | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 169 valores |
| 30 | Domicílios em face sem árvores (`pct_sem_arborizacao`) | urbana | proxy | IBGE | 2022 | % | bairro, municipio, setor | bairro: 169 valores; municipio: 1 valores; setor: 169 valores |
| 31 | Consumo residencial de energia elétrica (`epe_consumo_residencial`) | energetica | observado | EPE | 2011–2025 | GWh/ano | estado, pais | estado: 15 valores; pais: 15 valores |
| 32 | Consumo residencial baixa renda (`epe_consumo_res_baixa_renda`) | energetica | observado | EPE | 2011–2025 | GWh/ano | estado, pais | estado: 15 valores; pais: 15 valores |
| 33 | Consumidores residenciais (dezembro) (`epe_consumidores_residenciais`) | energetica | observado | EPE | 2011–2025 | unidades consumidoras | estado, pais | estado: 15 valores; pais: 15 valores |
| 34 | Consumidores residenciais baixa renda (dezembro) (`epe_consumidores_baixa_renda`) | energetica | observado | EPE | 2011–2025 | unidades consumidoras | estado, pais | estado: 15 valores; pais: 15 valores |
| 35 | Participação de consumidores baixa renda (`epe_pct_consumidores_baixa_renda`) | energetica | derivado | EPE | 2011–2025 | % | estado, pais | estado: 15 valores; pais: 15 valores |
| 36 | Consumo médio residencial (`epe_consumo_medio_residencial`) | energetica | derivado | EPE | 2011–2025 | kWh/mês por consumidor | estado, pais | estado: 15 valores; pais: 15 valores |
| 37 | Consumo médio residencial baixa renda (`epe_consumo_medio_baixa_renda`) | energetica | derivado | EPE | 2011–2025 | kWh/mês por consumidor | estado, pais | estado: 15 valores; pais: 15 valores |
| 38 | Consumidores residenciais com consumo até 100 kWh/mês (`epe_pct_res_ate_100kwh`) | energetica | proxy | EPE | 2011–2025 | % | estado, pais | estado: 15 valores; pais: 15 valores |
| 39 | Índice de Vulnerabilidade Social (IVS) (`ivs`) | social | observado | IPEA | 2000–2010 | índice 0-1 | municipio, udh | municipio: 2 valores; udh: 15 valores |
| 40 | IVS Infraestrutura Urbana (`ivs_infraestrutura`) | urbana | observado | IPEA | 2000–2010 | índice 0-1 | municipio, udh | municipio: 2 valores; udh: 15 valores |
| 41 | IVS Capital Humano (`ivs_capital_humano`) | social | observado | IPEA | 2000–2010 | índice 0-1 | municipio, udh | municipio: 2 valores; udh: 15 valores |
| 42 | IVS Renda e Trabalho (`ivs_renda_trabalho`) | economica | observado | IPEA | 2000–2010 | índice 0-1 | municipio, udh | municipio: 2 valores; udh: 15 valores |
| 43 | IEVS exploratório (NÃO oficial) (`ievs`) | socioenergetica | proxy | IBGE | 2022 | índice 0-1 | bairro, setor | bairro: 163 valores; setor: 169 valores |
| 44 | IEVS - componente renda (`ievs_renda`) | socioenergetica | proxy | IBGE | 2022 | índice 0-1 | bairro, setor | bairro: 163 valores; setor: 169 valores |
| 45 | IEVS - componente habitação (`ievs_habitacao`) | socioenergetica | proxy | IBGE | 2022 | índice 0-1 | bairro, setor | bairro: 163 valores; setor: 169 valores |
| 46 | IEVS - componente entorno urbano (`ievs_urbano`) | socioenergetica | proxy | IBGE | 2022 | índice 0-1 | bairro, setor | bairro: 163 valores; setor: 169 valores |

## Fichas dos indicadores

### População residente (`populacao`)

- **Dimensão:** demografica · **Classificação:** observado · **Unidade:** pessoas · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V0001 (Básico)
- **Limitações:** Contagem do universo; setores podem ter imputação de domicílios (ver % imputados).
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 172 valores

### Domicílios recenseados (`domicilios_total`)

- **Dimensão:** demografica · **Classificação:** observado · **Unidade:** domicílios · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V0002 (Básico)
- **Limitações:** Inclui domicílios vagos e de uso ocasional.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 172 valores

### Domicílios particulares ocupados (`domicilios_ocupados`)

- **Dimensão:** demografica · **Classificação:** observado · **Unidade:** domicílios · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V0007 (Básico) = DPPO + DPIO
- **Limitações:** —
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 172 valores

### Média de moradores por domicílio (`media_moradores`)

- **Dimensão:** demografica · **Classificação:** observado · **Unidade:** moradores/domicílio · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V0005 (Básico)
- **Limitações:** Média esconde a distribuição (ver % com 5+ moradores).
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 172 valores

### Área territorial (`area_km2`)

- **Dimensão:** demografica · **Classificação:** observado · **Unidade:** km² · **Ano:** 2022
- **Fonte:** IBGE, Malha de setores censitários e de bairros 2022 com atributos (GeoPackage, BA)
- **Arquivo(s):** BA_bairros_CD2022.gpkg; BA_setores_CD2022.gpkg
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/malha_com_atributos/
- **Fórmula / variável:** AREA_KM2 (malha 2022)
- **Limitações:** Área bruta (inclui vias e áreas não residenciais).
- **Escala / disponibilidade:** bairro: 170 valores; municipio: 1 valores; setor: 172 valores

### Densidade demográfica (`densidade_demografica`)

- **Dimensão:** demografica · **Classificação:** derivado · **Unidade:** hab/km² · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V0001 / AREA_KM2
- **Limitações:** Área bruta subestima a densidade residencial líquida.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 172 valores

### População de 0 a 14 anos (`pct_0_14`)

- **Dimensão:** demografica · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** (V01031+V01032+V01033) / V01006 × 100
- **Limitações:** —
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 169 valores

### População de 60 anos ou mais (`pct_60_mais`)

- **Dimensão:** demografica · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** (V01040+V01041) / V01006 × 100
- **Limitações:** —
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### População feminina (`pct_mulheres`)

- **Dimensão:** demografica · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V01008 / V01006 × 100
- **Limitações:** —
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### Rendimento médio do responsável (`renda_media_responsavel`)

- **Dimensão:** economica · **Classificação:** observado · **Unidade:** R$ (2022) · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Rendimento do responsável (agregados por bairro, setor e município)
- **Arquivo(s):** Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip; Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip; Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip; dicionario_de_dados_renda_responsavel_20260508.xlsx
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Rendimento_do_Responsavel/
- **Fórmula / variável:** V06004 (Renda do Responsável)
- **Limitações:** Só o responsável (não é renda domiciliar per capita); média sensível a valores extremos; valores nominais de 2022.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### Rendimento mediano do responsável (`renda_mediana_responsavel`)

- **Dimensão:** economica · **Classificação:** observado · **Unidade:** R$ (2022) · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Rendimento do responsável (agregados por bairro, setor e município)
- **Arquivo(s):** Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip; Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip; Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip; dicionario_de_dados_renda_responsavel_20260508.xlsx
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Rendimento_do_Responsavel/
- **Fórmula / variável:** V06006 (Renda do Responsável)
- **Limitações:** Exclui responsáveis sem rendimento; mediana agrupada em valores redondos (ex.: 1 salário mínimo).
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### Mediana do rendimento do responsável em salários mínimos (`renda_mediana_sm`)

- **Dimensão:** economica · **Classificação:** derivado · **Unidade:** salários mínimos · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Rendimento do responsável (agregados por bairro, setor e município)
- **Arquivo(s):** Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip; Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip; Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip; dicionario_de_dados_renda_responsavel_20260508.xlsx
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Rendimento_do_Responsavel/
- **Fórmula / variável:** V06006 / 1.212 (salário mínimo vigente em 2022)
- **Limitações:** Não é linha de pobreza; não considera tamanho do domicílio.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### Renda média do responsável relativa a Salvador (`razao_renda_media_salvador`)

- **Dimensão:** economica · **Classificação:** derivado · **Unidade:** razão (Salvador = 1) · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Rendimento do responsável (agregados por bairro, setor e município)
- **Arquivo(s):** Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip; Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip; Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip; dicionario_de_dados_renda_responsavel_20260508.xlsx
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Rendimento_do_Responsavel/
- **Fórmula / variável:** V06004 do território / V06004 de Salvador
- **Limitações:** Comparação de médias, sensível a extremos.
- **Escala / disponibilidade:** bairro: 169 valores; setor: 171 valores

### Taxa de analfabetismo (15 anos ou mais) (`taxa_analfabetismo`)

- **Dimensão:** social · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V00901 / (V00900 + V00901) × 100
- **Limitações:** Alfabetização autodeclarada; não mede escolaridade/anos de estudo.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores

### População preta ou parda (`pct_preta_parda`)

- **Dimensão:** social · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** (V01318 + V01320) / (V01317+…+V01321) × 100
- **Limitações:** Indicador de composição; não é, por si, medida de vulnerabilidade.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores

### População em setores de Favelas e Comunidades Urbanas (`pct_pop_fcu`)

- **Dimensão:** social · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Malha de setores censitários e de bairros 2022 com atributos (GeoPackage, BA)
- **Arquivo(s):** BA_bairros_CD2022.gpkg; BA_setores_CD2022.gpkg
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/malha_com_atributos/
- **Fórmula / variável:** Σ V0001 dos setores com CD_FCU preenchido / Σ V0001 dos setores × 100
- **Limitações:** Classificação do setor inteiro; não identifica domicílios individualmente.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores

### Domicílios com abastecimento pela rede geral (`pct_agua_rede`)

- **Dimensão:** habitacional · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V00111 / Σ(V00111..V00118) × 100
- **Limitações:** Não mede intermitência/regularidade do abastecimento.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### Domicílios com água canalizada até dentro de casa (`pct_agua_canalizada`)

- **Dimensão:** habitacional · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V00199 / Σ(V00111..V00118) × 100
- **Limitações:** —
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### Domicílios com esgotamento adequado (`pct_esgoto_adequado`)

- **Dimensão:** habitacional · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** (V00309 + V00310) / Σ(V00111..V00118) × 100
- **Limitações:** Rede pluvial pode não ter tratamento; não mede extravasamentos.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 171 valores

### Domicílios com lixo coletado (`pct_lixo_coletado`)

- **Dimensão:** habitacional · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** (V00397 + V00398) / Σ(V00111..V00118) × 100
- **Limitações:** Não mede frequência da coleta.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 160 valores

### Domicílios sem banheiro de uso exclusivo (`pct_sem_banheiro_exclusivo`)

- **Dimensão:** habitacional · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V00495 / Σ(V00111..V00118) × 100
- **Limitações:** —
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 139 valores

### Domicílios com 5 ou mais moradores (`pct_dom_5mais_moradores`)

- **Dimensão:** habitacional · **Classificação:** proxy · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** Σ(V00021..V00026) / V00001 × 100
- **Justificativa (proxy):** Adensamento eleva carga térmica e demanda energética por m² e é componente clássico de inadequação habitacional.
- **Limitações:** Não considera o tamanho da moradia; famílias grandes não são necessariamente adensadas.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores

### Domicílios em cômodos/cortiço ou estrutura degradada (`pct_habitacao_precaria`)

- **Dimensão:** habitacional · **Classificação:** proxy · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** (V00050 + V00052) / V00001 × 100
- **Justificativa (proxy):** Precariedade construtiva associa-se a instalações elétricas improvisadas e baixo isolamento térmico.
- **Limitações:** Categorias raras; subnotificação possível; não mede qualidade de instalações elétricas.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores

### Domicílios do tipo apartamento (`pct_apartamento`)

- **Dimensão:** habitacional · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** V00049 / V00001 × 100
- **Limitações:** —
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores

### Domicílios em face com iluminação pública (`pct_iluminacao_publica`)

- **Dimensão:** urbana · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios
- **Arquivo(s):** bairros_entorno_domic%c3%adlios.zip; municipios_entorno_domic%c3%adlios.zip; setores_entorno_domic%c3%adlios.zip; dicionarios_de_dados_entorno.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/
- **Fórmula / variável:** V05012 / V05000 × 100
- **Limitações:** Iluminação pública NÃO mede acesso, continuidade ou qualidade do fornecimento residencial. Base: V05000 (DPPO em setores selecionados para a pesquisa de entorno); inclui 'não declarado'.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 169 valores

### Domicílios em face com via pavimentada (`pct_via_pavimentada`)

- **Dimensão:** urbana · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios
- **Arquivo(s):** bairros_entorno_domic%c3%adlios.zip; municipios_entorno_domic%c3%adlios.zip; setores_entorno_domic%c3%adlios.zip; dicionarios_de_dados_entorno.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/
- **Fórmula / variável:** V05006 / V05000 × 100
- **Limitações:** Base: V05000 (DPPO em setores selecionados para a pesquisa de entorno); inclui 'não declarado'.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 169 valores

### Domicílios em face com bueiro/boca de lobo (`pct_bueiro`)

- **Dimensão:** urbana · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios
- **Arquivo(s):** bairros_entorno_domic%c3%adlios.zip; municipios_entorno_domic%c3%adlios.zip; setores_entorno_domic%c3%adlios.zip; dicionarios_de_dados_entorno.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/
- **Fórmula / variável:** V05009 / V05000 × 100
- **Limitações:** Base: V05000 (DPPO em setores selecionados para a pesquisa de entorno); inclui 'não declarado'.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 169 valores

### Domicílios em face com calçada (`pct_calcada`)

- **Dimensão:** urbana · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios
- **Arquivo(s):** bairros_entorno_domic%c3%adlios.zip; municipios_entorno_domic%c3%adlios.zip; setores_entorno_domic%c3%adlios.zip; dicionarios_de_dados_entorno.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/
- **Fórmula / variável:** V05021 / V05000 × 100
- **Limitações:** Base: V05000 (DPPO em setores selecionados para a pesquisa de entorno); inclui 'não declarado'.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 169 valores

### Domicílios em face com ponto de ônibus (`pct_ponto_onibus`)

- **Dimensão:** urbana · **Classificação:** derivado · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios
- **Arquivo(s):** bairros_entorno_domic%c3%adlios.zip; municipios_entorno_domic%c3%adlios.zip; setores_entorno_domic%c3%adlios.zip; dicionarios_de_dados_entorno.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/
- **Fórmula / variável:** V05015 / V05000 × 100
- **Limitações:** Base: V05000 (DPPO em setores selecionados para a pesquisa de entorno); inclui 'não declarado'.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 169 valores

### Domicílios em face sem árvores (`pct_sem_arborizacao`)

- **Dimensão:** urbana · **Classificação:** proxy · **Unidade:** % · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios
- **Arquivo(s):** bairros_entorno_domic%c3%adlios.zip; municipios_entorno_domic%c3%adlios.zip; setores_entorno_domic%c3%adlios.zip; dicionarios_de_dados_entorno.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/
- **Fórmula / variável:** V05030 / V05000 × 100
- **Justificativa (proxy):** Ausência de arborização aumenta ilhas de calor e a necessidade de ventilação/refrigeração elétrica (desconforto térmico).
- **Limitações:** Não mede temperatura nem cobertura vegetal fora da face; Base: V05000 (DPPO em setores selecionados para a pesquisa de entorno); inclui 'não declarado'.
- **Escala / disponibilidade:** bairro: 169 valores; municipio: 1 valores; setor: 169 valores

### Consumo residencial de energia elétrica (`epe_consumo_residencial`)

- **Dimensão:** energetica · **Classificação:** observado · **Unidade:** GWh/ano · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** Σ Consumo (MWh) mensal, Setor N1 = Residencial, UF = BA / 1.000
- **Limitações:** Escala estadual: NÃO pode ser atribuído a bairros.
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Consumo residencial baixa renda (`epe_consumo_res_baixa_renda`)

- **Dimensão:** energetica · **Classificação:** observado · **Unidade:** GWh/ano · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** Σ Consumo mensal, Residencial / Baixa Renda / 1.000
- **Limitações:** Escala estadual; depende de cadastro na Tarifa Social (CadÚnico).
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Consumidores residenciais (dezembro) (`epe_consumidores_residenciais`)

- **Dimensão:** energetica · **Classificação:** observado · **Unidade:** unidades consumidoras · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** Σ Consumidores em dezembro, Setor N1 = Residencial
- **Limitações:** Unidade consumidora ≠ domicílio; escala estadual.
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Consumidores residenciais baixa renda (dezembro) (`epe_consumidores_baixa_renda`)

- **Dimensão:** energetica · **Classificação:** observado · **Unidade:** unidades consumidoras · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** Σ Consumidores em dezembro, Residencial / Baixa Renda
- **Limitações:** Escala estadual; adesão à Tarifa Social varia com cadastro e regras (ex.: inscrição automática desde 2022).
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Participação de consumidores baixa renda (`epe_pct_consumidores_baixa_renda`)

- **Dimensão:** energetica · **Classificação:** derivado · **Unidade:** % · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** consumidores baixa renda / consumidores residenciais × 100 (dezembro)
- **Limitações:** Escala estadual.
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Consumo médio residencial (`epe_consumo_medio_residencial`)

- **Dimensão:** energetica · **Classificação:** derivado · **Unidade:** kWh/mês por consumidor · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** Σ consumo anual (kWh) / Σ consumidores mensais (média mensal)
- **Limitações:** Escala estadual; média.
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Consumo médio residencial baixa renda (`epe_consumo_medio_baixa_renda`)

- **Dimensão:** energetica · **Classificação:** derivado · **Unidade:** kWh/mês por consumidor · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** Σ consumo anual baixa renda (kWh) / Σ consumidores baixa renda mensais
- **Limitações:** Escala estadual; média.
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Consumidores residenciais com consumo até 100 kWh/mês (`epe_pct_res_ate_100kwh`)

- **Dimensão:** energetica · **Classificação:** proxy · **Unidade:** % · **Ano:** 2011–2025
- **Fonte:** EPE, Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF)
- **Arquivo(s):** epe_anuario_dados_abertos.xlsx
- **URL:** https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica
- **Fórmula / variável:** consumidores nas faixas 0-30 e 31-100 kWh / consumidores residenciais em baixa tensão × 100 (dezembro)
- **Justificativa (proxy):** Consumo muito baixo pode indicar restrição econômica ao uso de energia (sub-consumo), mas também domicílios pequenos ou eficientes.
- **Limitações:** Escala estadual; inclui imóveis desocupados/sazonais; não identifica famílias.
- **Escala / disponibilidade:** estado: 15 valores; pais: 15 valores

### Índice de Vulnerabilidade Social (IVS) (`ivs`)

- **Dimensão:** social · **Classificação:** observado · **Unidade:** índice 0-1 · **Ano:** 2000–2010
- **Fonte:** IPEA, Atlas da Vulnerabilidade Social - IVS e subíndices (Censo 2000/2010)
- **Arquivo(s):** ivs_salvador_municipio_udh.csv
- **URL:** https://ivs.ipea.gov.br/
- **Fórmula / variável:** Média aritmética de IVS Infraestrutura, IVS Capital Humano e IVS Renda e Trabalho (IPEA)
- **Limitações:** Base Censo 2000/2010 (defasada); escala UDH ≠ bairro (UDH pode reunir partes de bairros).
- **Escala / disponibilidade:** municipio: 2 valores; udh: 15 valores

### IVS Infraestrutura Urbana (`ivs_infraestrutura`)

- **Dimensão:** urbana · **Classificação:** observado · **Unidade:** índice 0-1 · **Ano:** 2000–2010
- **Fonte:** IPEA, Atlas da Vulnerabilidade Social - IVS e subíndices (Censo 2000/2010)
- **Arquivo(s):** ivs_salvador_municipio_udh.csv
- **URL:** https://ivs.ipea.gov.br/
- **Fórmula / variável:** Subíndice publicado pelo IPEA
- **Limitações:** Base 2000/2010; escala UDH.
- **Escala / disponibilidade:** municipio: 2 valores; udh: 15 valores

### IVS Capital Humano (`ivs_capital_humano`)

- **Dimensão:** social · **Classificação:** observado · **Unidade:** índice 0-1 · **Ano:** 2000–2010
- **Fonte:** IPEA, Atlas da Vulnerabilidade Social - IVS e subíndices (Censo 2000/2010)
- **Arquivo(s):** ivs_salvador_municipio_udh.csv
- **URL:** https://ivs.ipea.gov.br/
- **Fórmula / variável:** Subíndice publicado pelo IPEA
- **Limitações:** Base 2000/2010; escala UDH.
- **Escala / disponibilidade:** municipio: 2 valores; udh: 15 valores

### IVS Renda e Trabalho (`ivs_renda_trabalho`)

- **Dimensão:** economica · **Classificação:** observado · **Unidade:** índice 0-1 · **Ano:** 2000–2010
- **Fonte:** IPEA, Atlas da Vulnerabilidade Social - IVS e subíndices (Censo 2000/2010)
- **Arquivo(s):** ivs_salvador_municipio_udh.csv
- **URL:** https://ivs.ipea.gov.br/
- **Fórmula / variável:** Subíndice publicado pelo IPEA
- **Limitações:** Base 2000/2010; escala UDH.
- **Escala / disponibilidade:** municipio: 2 valores; udh: 15 valores

### IEVS exploratório (NÃO oficial) (`ievs`)

- **Dimensão:** socioenergetica · **Classificação:** proxy · **Unidade:** índice 0-1 · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** (IEVS_renda + IEVS_habitação + IEVS_urbano) / 3; componentes = média de variáveis normalizadas min-max (winsorização p5-p95). Bairro: relativo a 163 bairros de Salvador (pop. ≥ 1.000); setor: relativo aos setores dos 2 bairros
- **Justificativa (proxy):** Combina renda (capacidade de pagamento), habitação (adensamento/saneamento/precariedade) e entorno (calor/infraestrutura) como aproximação de riscos socioenergéticos.
- **Limitações:** NÃO é índice oficial nem medida validada de pobreza energética; resultado relativo ao conjunto comparado; pesos arbitrários (ver sensibilidade).
- **Escala / disponibilidade:** bairro: 163 valores; setor: 169 valores

### IEVS - componente renda (`ievs_renda`)

- **Dimensão:** socioenergetica · **Classificação:** proxy · **Unidade:** índice 0-1 · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Rendimento do responsável (agregados por bairro, setor e município)
- **Arquivo(s):** Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip; Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip; Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip; dicionario_de_dados_renda_responsavel_20260508.xlsx
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Rendimento_do_Responsavel/
- **Fórmula / variável:** média de [1 - norm(renda média resp.), 1 - norm(renda mediana resp.)]
- **Justificativa (proxy):** Renda baixa limita a capacidade de pagar por energia.
- **Limitações:** Renda do responsável, não per capita.
- **Escala / disponibilidade:** bairro: 163 valores; setor: 169 valores

### IEVS - componente habitação (`ievs_habitacao`)

- **Dimensão:** socioenergetica · **Classificação:** proxy · **Unidade:** índice 0-1 · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça)
- **Arquivo(s):** Agregados_por_bairros_basico_BR_20260520.zip; Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip; Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip; Agregados_por_bairros_demografia_BR.zip; Agregados_por_bairros_alfabetizacao_BR.zip; Agregados_por_bairros_cor_ou_raca_BR.zip; Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/
- **Fórmula / variável:** média de [norm(média de moradores), norm(100 - % esgoto adequado), norm(% pop. em FCU)] (setor: FCU = 100 se setor de favela/comunidade urbana)
- **Justificativa (proxy):** Adensamento, precariedade sanitária e assentamentos informais (FCU) indicam moradias mais expostas a ligações irregulares, calor e riscos elétricos.
- **Limitações:** Não mede instalações elétricas.
- **Escala / disponibilidade:** bairro: 163 valores; setor: 169 valores

### IEVS - componente entorno urbano (`ievs_urbano`)

- **Dimensão:** socioenergetica · **Classificação:** proxy · **Unidade:** índice 0-1 · **Ano:** 2022
- **Fonte:** IBGE, Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios
- **Arquivo(s):** bairros_entorno_domic%c3%adlios.zip; municipios_entorno_domic%c3%adlios.zip; setores_entorno_domic%c3%adlios.zip; dicionarios_de_dados_entorno.zip
- **URL:** https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/
- **Fórmula / variável:** média de [norm(% sem árvores), norm(100 - % via pavimentada), norm(100 - % iluminação pública)]
- **Justificativa (proxy):** Calor urbano e infraestrutura precária elevam riscos e necessidades energéticas.
- **Limitações:** Iluminação pública não mede fornecimento residencial.
- **Escala / disponibilidade:** bairro: 163 valores; setor: 169 valores

## Fontes

| Código | Instituição | Base | Escala | URL | Data de acesso |
|---|---|---|---|---|---|
| IBGE_CENSO2022_BAIRRO | IBGE | Censo Demográfico 2022 - Agregados por bairro (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça) | bairro | https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_csv/ | 2026-12-01 |
| IBGE_CENSO2022_SETOR | IBGE | Censo Demográfico 2022 - Agregados por setor censitário | setor censitário | https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Setor_csv/ | 2026-12-01 |
| IBGE_CENSO2022_MUNICIPIO | IBGE | Censo Demográfico 2022 - Agregados por município | município | https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Municipio_csv/ | 2026-12-01 |
| IBGE_CENSO2022_RENDA | IBGE | Censo Demográfico 2022 - Rendimento do responsável (agregados por bairro, setor e município) | bairro / setor / município | https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Rendimento_do_Responsavel/ | 2026-12-01 |
| IBGE_CENSO2022_ENTORNO | IBGE | Censo Demográfico 2022 - Características urbanísticas do entorno dos domicílios | bairro / setor / município | https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_Caracteristicas_urbanisticas_do_entorno_dos_domicilios/ | 2026-12-01 |
| IBGE_MALHA2022 | IBGE | Malha de setores censitários e de bairros 2022 com atributos (GeoPackage, BA) | setor / bairro | https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/malha_com_atributos/ | 2026-12-01 |
| IPEA_IVS | IPEA | Atlas da Vulnerabilidade Social - IVS e subíndices (Censo 2000/2010) | UDH / município | https://ivs.ipea.gov.br/ | 2026-12-04 |
| EPE_ANUARIO | EPE | Anuário Estatístico de Energia Elétrica - dados abertos (consumo e consumidores mensais por UF) | estado (UF) | https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica | 2026-12-01 |

## Notas metodológicas do catálogo

### 1. Equivalência Beiru ↔ Tancredo Neves (verificada nas bases IBGE 2022)

| Base oficial | Como o território aparece | Código |
|---|---|---|
| Malha de bairros 2022 (`BA_bairros_CD2022.gpkg`) | **"Beiru / Tancredo Neves"**: um único polígono, 1,636 km² | `CD_BAIRRO = 2927408018` |
| Agregados por bairro (todos os temas, renda e entorno) | mesma linha, mesmo nome composto | `2927408018` |
| Malha / agregados por setor 2022 | 72 setores urbanos com `CD_BAIRRO = 2927408018`, subdistrito São Caetano | `292740805220xxx` |
| Favelas e Comunidades Urbanas (atributo `NM_FCU` dos setores) | 56 setores em FCU com nome "Beiru / Tancredo Neves" | `CD_FCU` |
| IPEA, Atlas IVS (UDH, Censo 2010) | UDH **"Arenoso / Beiru-Tancredo Neves / Engomadeira"** | `1292740800012` |

**Conclusão:** no IBGE 2022, "Beiru" e "Tancredo Neves" **não** são dois bairros. São um único bairro, com nome composto e código `2927408018`,
em conformidade com a delimitação oficial de bairros de Salvador adotada pelo IBGE. Não há dupla contagem nem necessidade de somar territórios.
A soma da população dos 72 setores (38.329) é igual à do agregado do bairro, como validado no ETL.
No IPEA (UDH 2010), Beiru/Tancredo Neves aparece **junto** de Arenoso e Engomadeira em uma mesma UDH. Por isso o IVS **não** é tratado como dado do bairro.

Pernambués: `CD_BAIRRO = 2927408117`, 100 setores, população de 52.564. A soma dos setores confere com o agregado. No IPEA há várias UDHs com "Pernambués" no nome.

### 2. IPEA: escala efetivamente usada

- O Atlas da Vulnerabilidade Social publica o IVS por **UDH** (regiões metropolitanas), **município**, RM e UF, com base nos Censos 2000 e 2010.
  Também há séries PNAD por UF/RM, que não se aplicam a bairros.
- **Escala adotada:** UDH (as que contêm Beiru/Tancredo Neves e Pernambués) e o município de Salvador, ambas do Censo 2010.
  Cada UDH entra no banco como território do tipo `udh`, nunca como `bairro`.
- **Acesso:** a plataforma `https://ivs.ipea.gov.br/` é uma aplicação web sem link direto de arquivo, mas a tela
  *Consulta → Tabela* consome uma API JSON pública (`POST https://ivs.ipea.gov.br/api/api/getgrid`). O módulo `etl/ipea_api.py`
  (chamado por `etl/01_download.py`) reproduz essa requisição: IVS + 3 subíndices, fonte Censo, anos 2000 e 2010, município de
  Salvador e as 255 UDHs listadas por `GET /api/api/udhbymunicipio?ibge=2927408`. O resultado é salvo em
  `data/raw/ipea/ivs_salvador_municipio_udh.csv` (registrado no manifesto com SHA-256) e lido por `etl/04_ipea.py`.
  Alternativa manual equivalente: *Consulta → Tabela → Índices: IVS e subíndices → Territorialidades: Salvador e UDHs de Salvador → Anos: 2000 e 2010 → EXCEL*.

### 3. EPE: escala estadual

- O arquivo de dados abertos do Anuário (`Dados brutos.xlsx`) traz consumo (MWh) e consumidores **mensais por UF**, de 2011 a 2025,
  por classe, subclasse (Convencional / Baixa Renda), tensão e faixa de consumo.
- Os valores entram no banco **apenas** nos territórios `Bahia` (tipo `estado`) e `Brasil` (tipo `pais`).
  O ETL tem uma verificação que impede atribuir indicador da EPE a bairro ou setor.
- Não há dado de energia por bairro nas fontes oficiais obrigatórias. **O Censo 2022 não investigou a existência de energia elétrica no domicílio.**

### 4. Tratamento de ausências e sigilo (IBGE)

- `X` = valor suprimido por sigilo (setores pequenos). Ele é tratado como ausente. **Exceção:** em somas de categorias minoritárias
  (ex.: fossa séptica ligada à rede, caçamba de lixo, formas raras de abastecimento), `X` conta como 0,
  desde que a categoria principal esteja presente. Esse critério aparece em `docs/relatorio_qualidade.md`.
- `.` = não se aplica, tratado como ausente. Nenhum valor foi imputado.
