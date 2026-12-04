# Observatório de Vulnerabilidade Socioenergética de Salvador

Projeto integrador da UC **Desenvolvimento Fullstack** (Prof. Celso Barreto, AV3).

O observatório integra dados públicos oficiais de três fontes para caracterizar e comparar os bairros **Beiru/Tancredo Neves** e **Pernambués**, em Salvador (BA):
- **IBGE:** Censo 2022;
- **IPEA:** Atlas da Vulnerabilidade Social;
- **EPE:** Anuário Estatístico de Energia Elétrica.

| | |
|---|---|
| **Painel (Vercel)** | <https://observatorio-socioenergetico-salvad.vercel.app> |
| **Repositório** | <https://github.com/VictoRKO02/observatorio-socioenergetico-salvador> |
| **Relatório analítico** | [`docs/relatorio.md`](docs/relatorio.md) |
| **Apresentação (10 slides)** | [`docs/apresentacao/index.html`](docs/apresentacao/index.html): abra no navegador e navegue com ← → |
| **Roteiro de demonstração** | [`docs/roteiro_demo.md`](docs/roteiro_demo.md) |
| **Catálogo de indicadores** | [`docs/catalogo_indicadores.md`](docs/catalogo_indicadores.md) ([CSV](docs/catalogo_indicadores.csv)) |
| **Relatório de qualidade** | [`docs/relatorio_qualidade.md`](docs/relatorio_qualidade.md) |

## Arquitetura

```
IBGE (Censo 2022) ─┐
IPEA (Atlas IVS)  ─┼─► ETL Python (etl/) ─► Supabase / PostgreSQL ─► React + Vite (web/) ─► Vercel
EPE (Anuário)     ─┘    data/processed/       tabelas, views, RLS      Recharts + Leaflet/OSM
                                         GitHub: main · develop · feature/*  (deploy automático da main)
```

| Camada | Tecnologia | Onde |
|---|---|---|
| Versionamento | Git + GitHub (issues, PRs, branches `main`, `develop` e `feature/*`) | este repositório |
| Ingestão e tratamento | Python: pandas, geopandas, requests | `etl/01_download.py` … `etl/08_carga_supabase.py` |
| Persistência | Supabase (PostgreSQL 17, plano Free), RLS somente leitura | `supabase/schema.sql`, `supabase/consultas_exemplo.sql` |
| Frontend | React 19 + Vite + `@supabase/supabase-js` + React Router | `web/` |
| Visualização | Recharts e react-leaflet (tiles do OpenStreetMap) | `web/src/pages/` |
| Hospedagem | Vercel (plano Hobby), *root directory* `web` | `web/vercel.json` |

**Modelo de dados** (seção 8 do enunciado, mais os campos de dimensão e classificação):
- `territorios`: país, estado, município, bairro, setor e UDH, organizados em hierarquia por `territorio_pai_id`, com a geometria GeoJSON.
- `fontes`: instituição, título, URL, data de acesso, escala e arquivos.
- `indicadores`: unidade, metodologia (fórmula), `dimensao`, `classificacao` (observado, derivado ou proxy), justificativa e limitações.
- `observacoes`: território, indicador, fonte, ano e valor, com chave única (território, indicador, fonte, ano).
- `analises`: textos do relatório, um por pergunta da seção 9.
- `ievs_sensibilidade`: resultados do teste de sensibilidade do IEVS.

Outras regras do banco:
- **Views:** `vw_comparativo_bairros`, `vw_energia_bahia` e outras.
- **Trigger:** impede gravar um dado da EPE num bairro ou setor.

**Segurança:**
- O frontend usa **apenas a anon key**. As políticas RLS liberam só `select`, e a escrita com a anon key é recusada com HTTP 401 (testado em `08_carga_supabase.py --verificar`).
- A chave `service_role` fica **somente** em `etl/.env`, que não é versionado.

## Como rodar

**Pré-requisitos:** Python 3.11+, Node 20+ e uma conta gratuita no Supabase.

```bash
# 1) ETL: baixa os dados oficiais (IBGE, EPE e IPEA via API pública), trata, valida e gera data/processed/ e docs/
pip install -r etl/requirements.txt
python etl/run_all.py

# 2) Banco: copie etl/.env.example para etl/.env e preencha SUPABASE_URL, a SERVICE_ROLE_KEY, a ANON_KEY
#    e SUPABASE_DB_URL (session pooler). A carga aplica supabase/schema.sql e insere tudo.
python etl/08_carga_supabase.py
python etl/08_carga_supabase.py --verificar   # confere as contagens e o RLS usando a anon key

# 3) Frontend
cd web
cp .env.example .env.local    # VITE_SUPABASE_URL e VITE_SUPABASE_ANON_KEY (somente a anon key)
npm install
npm run dev                   # sem .env.local, o modo local lê os JSON do ETL (apenas em desenvolvimento)
npm run build && npm run lint
```

**Deploy:**
- O projeto da Vercel está ligado a este repositório com *root directory* `web` e as variáveis `VITE_SUPABASE_URL` e `VITE_SUPABASE_ANON_KEY` configuradas em Production, Preview e Development.
- Cada push na `main` gera um deploy de produção. Cada PR gera um deploy de preview.

## Telas e visualizações

| Tela | Conteúdo |
|---|---|
| **Visão geral** | KPIs de população, domicílios, rendimento e infraestrutura por bairro, com Salvador como referência. Gráfico de infraestrutura domiciliar e do entorno. Componentes do IEVS. |
| **Comparativo** | Barras agrupadas por dimensão. Tabela com diferenças absolutas (p.p.) e percentuais. Ranking entre os bairros de Salvador. IVS do IPEA por UDH. |
| **Mapa** | Limites oficiais do IBGE 2022. Camadas temáticas por setor censitário (bairros-foco) ou por bairro (todo o município). Legenda em quintis. Destaque de Favelas e Comunidades Urbanas. |
| **Análise energética** | Série da EPE para a Bahia (2011–2025): consumo por subclasse, consumo médio e participação da Tarifa Social e do consumo até 100 kWh. Separada dos dados locais. |
| **Metodologia e fontes** | Dicionário de indicadores (fórmula, classificação, escala, arquivos, limitações), fontes, teste de sensibilidade do IEVS e as análises da tabela `analises`. |

O painel tem 9 visualizações. Cada uma traz um texto de interpretação, e todo indicador mostra **fonte, ano, escala e classificação**. Há filtros por bairro, dimensão, ano, camada e indicador.

## Fontes

| Fonte | Arquivos | Escala usada | Período |
|---|---|---|---|
| IBGE: Censo 2022, agregados por bairro, setor e município (básico, domicílio 1 e 2, demografia, alfabetização, cor ou raça, renda do responsável, entorno) e malhas de setores e bairros 2022 | [FTP do IBGE](https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/) | bairro, setor e município | 2022 |
| IPEA: Atlas da Vulnerabilidade Social (IVS e subíndices) | [ivs.ipea.gov.br](https://ivs.ipea.gov.br/), API `getgrid` (`etl/ipea_api.py`) | UDH e município | 2000 e 2010 |
| EPE: Anuário Estatístico de Energia Elétrica, dados abertos | [epe.gov.br](https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica) | Bahia e Brasil | 2011–2025 |

Os 28 arquivos estão listados com URL, tamanho, SHA-256 e data de acesso em `data/processed/manifesto_downloads.csv`. Os dados brutos (`data/raw/`) não são versionados e podem ser baixados de novo com `etl/01_download.py`.

## Limitações

- **Beiru e Tancredo Neves** formam um único bairro na malha do IBGE 2022 (código `2927408018`). Não há soma de polígonos.
- **O IPEA não tem escala de bairro.** O IVS é de 2010 e por UDH, e só aparece como contexto, sem mistura com os indicadores de 2022.
- **A EPE é estadual.** Os valores da Bahia nunca são atribuídos aos bairros, e o ETL e um trigger no banco impedem isso.
- **Sigilo do IBGE:** células "X" viram nulas, sem imputação.
- **Médias de bairro escondem desigualdade interna**, por isso o painel também mostra os setores censitários.
- **Proxies não medem pobreza energética.** Baixa renda não prova pobreza energética, e iluminação pública não mede o fornecimento nos domicílios.
- **O IEVS é exploratório e não oficial.** Ver `docs/relatorio.md`.

## Checklist da avaliação

### Critérios (seção 10)

| Critério (peso) | Evidência |
|---|---|
| Git/GitHub e colaboração (10%) | Branches `main`, `develop` e `feature/*`; backlog em 12 issues por etapa; PRs `feature/*` → `develop` → `main`; commits pequenos e descritivos |
| Seleção, rastreabilidade e tratamento de dados (20%) | Catálogo com 46 indicadores (mínimo de 12) com disponibilidade verificada e classificação; manifesto com SHA-256; ETL reproduzível; relatório de qualidade (sigilo, ausências, validação de códigos, conferência de população, outliers) |
| Modelagem e Supabase (15%) | `schema.sql` com as 5 tabelas, dimensão e classificação, FKs, índices, RLS, views e trigger; banco com 10.789 observações reais; `consultas_exemplo.sql` com filtros por bairro, ano, fonte e dimensão |
| Interface e funcionalidades (20%) | 5 telas responsivas (testadas em 1300 px e 390 px); filtros por bairro, dimensão e ano; fonte e ano em todo indicador; dados lidos do Supabase |
| Análise territorial e interpretação crítica (20%) | `docs/relatorio.md`: as 8 perguntas respondidas com dados, limitações e conclusões; IEVS com variáveis, normalização, pesos e sensibilidade (12 cenários) |
| Deploy e testes (10%) | Vercel conectada ao GitHub, com deploy automático pela `main`; build e lint passando; as 5 telas testadas na URL pública sem erros de console; RLS testado |
| Documentação e apresentação (5%) | Este README, a apresentação com 10 slides, o roteiro de demonstração, o catálogo e os relatórios |

### Entregáveis (seção 11)

| Entregável | Status |
|---|---|
| Repositório GitHub com código, commits e documentação | ✅ |
| Aplicação publicada na Vercel e conectada ao Supabase | ✅ <https://observatorio-socioenergetico-salvad.vercel.app> |
| Banco PostgreSQL populado e scripts de importação | ✅ `etl/08_carga_supabase.py` |
| Dashboard com indicadores, filtros, gráficos e mapa | ✅ |
| Catálogo de fontes, períodos e escalas territoriais | ✅ `docs/catalogo_indicadores.md` |
| Relatório comparativo dos dois bairros com conclusões e limitações | ✅ `docs/relatorio.md` |

### Etapas (seção 7)

| Etapa | Status |
|---|---|
| 1. Repositório, backlog, README e branches | ✅ |
| 2. Catálogo com 12 ou mais indicadores e disponibilidade verificada | ✅ |
| 3. ETL e relatório de qualidade | ✅ |
| 4. Supabase: esquema, carga e consultas | ✅ |
| 5. Frontend | ✅ |
| 6. Seis ou mais visualizações | ✅ (9) |
| 7. Deploy | ✅ |
| 8. Relatório, apresentação e roteiro | ✅ |
