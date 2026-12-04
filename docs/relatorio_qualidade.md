# Relatório de qualidade dos dados

Gerado automaticamente por `etl/07_relatorio_qualidade.py` em 2026-12-04.

## 1. Arquivos baixados (rastreabilidade)

28 arquivos oficiais registrados em `data/processed/manifesto_downloads.csv`, com URL, tamanho e SHA-256.

| Arquivo | Bytes | SHA-256 (início) | Acesso |
|---|---:|---|---|
| `ibge/Agregados_por_bairros_basico_BR_20260520.zip` | 724,481 | `c84bea018447…` | 2026-12-01 |
| `ibge/Agregados_por_bairros_caracteristicas_domicilio1_BR_20261021.zip` | 1,340,331 | `ca2dfdf950a7…` | 2026-12-01 |
| `ibge/Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip` | 4,756,303 | `4a4f570003df…` | 2026-12-01 |
| `ibge/Agregados_por_bairros_demografia_BR.zip` | 1,315,108 | `b2b405df497e…` | 2026-12-01 |
| `ibge/Agregados_por_bairros_alfabetizacao_BR.zip` | 7,903,938 | `0bbdffdb0011…` | 2026-12-01 |
| `ibge/Agregados_por_bairros_cor_ou_raca_BR.zip` | 2,281,866 | `f4c1589bef59…` | 2026-12-01 |
| `ibge/renda/Agregados_por_bairros_renda_responsavel_BR_20260508_csv.zip` | 503,079 | `db2fda144b62…` | 2026-12-01 |
| `ibge/entorno/bairros_entorno_domic%c3%adlios.zip` | 1,043,569 | `056f1c2aa1d8…` | 2026-12-01 |
| `ibge/municipio/Agregados_por_municipios_basico_BR_20260520.zip` | 326,327 | `0adc228eba08…` | 2026-12-01 |
| `ibge/municipio/Agregados_por_municipios_caracteristicas_domicilio1_BR_20261021.zip` | 536,488 | `ba0ea6b00430…` | 2026-12-01 |
| `ibge/municipio/Agregados_por_municipios_caracteristicas_domicilio2_BR_20250417.zip` | 2,525,730 | `eb42836f120f…` | 2026-12-01 |
| `ibge/municipio/Agregados_por_municipios_demografia_BR.zip` | 504,968 | `a680cd67c930…` | 2026-12-01 |
| `ibge/municipio/Agregados_por_municipios_alfabetizacao_BR.zip` | 3,418,671 | `62179c6643bc…` | 2026-12-01 |
| `ibge/municipio/Agregados_por_municipios_cor_ou_raca_BR.zip` | 910,329 | `656eb81fed24…` | 2026-12-01 |
| `ibge/renda/Agregados_por_municipios_renda_responsavel_BR_20260508_csv.zip` | 168,582 | `ad52b9e9fe7b…` | 2026-12-01 |
| `ibge/entorno/municipios_entorno_domic%c3%adlios.zip` | 412,287 | `f421b8199f99…` | 2026-12-01 |
| `ibge/setores/Agregados_por_setores_basico_BR_20260520.zip` | 15,418,417 | `ec0462428623…` | 2026-12-01 |
| `ibge/setores/Agregados_por_setores_caracteristicas_domicilio2_BR_20250417.zip` | 83,971,374 | `513f8a0d9c84…` | 2026-12-01 |
| `ibge/setores/Agregados_por_setores_demografia_BR.zip` | 22,554,090 | `f8486233ce2f…` | 2026-12-01 |
| `ibge/renda/Agregados_por_setores_renda_responsavel_BR_20260508_csv.zip` | 9,370,011 | `141c83e76356…` | 2026-12-01 |
| `ibge/entorno/setores_entorno_domic%c3%adlios.zip` | 11,890,606 | `945ad03f2cca…` | 2026-12-01 |
| `ibge/BA_bairros_CD2022.gpkg` | 2,330,624 | `1c79b1cce3cd…` | 2026-12-01 |
| `ibge/setores/BA_setores_CD2022.gpkg` | 117,907,456 | `1497611e22b9…` | 2026-12-01 |
| `ibge/dicionario_de_dados_agregados_por_setores_censitarios_20261113.xlsx` | 124,013 | `c2630e685e11…` | 2026-12-01 |
| `ibge/renda/dicionario_de_dados_renda_responsavel_20260508.xlsx` | 10,197 | `fea6e2b2439e…` | 2026-12-01 |
| `ibge/entorno/dicionarios_de_dados_entorno.zip` | 27,093 | `eda4e2c9968e…` | 2026-12-01 |
| `epe/epe_anuario_dados_abertos.xlsx` | 24,630,414 | `f75dbd2b5e24…` | 2026-12-01 |
| `ipea/ivs_salvador_municipio_udh.csv` | 71,456 | `3df3a0d3f590…` | 2026-12-04 |

## 2. Validação de códigos e consistência territorial

- Bairros de Salvador na malha 2022: **173**; com agregados: **170**.
- Setores de Salvador na malha: **4545**; setores dos bairros-foco: **172** (sem dados agregados: 0).
- Formatos validados: `CD_SETOR` com 15 dígitos, `CD_BAIRRO` com 10 dígitos, todos com prefixo `2927408` (Salvador).
- Nomes oficiais conferidos: `2927408018` = Beiru / Tancredo Neves; `2927408117` = Pernambués.

| Verificação de população | Σ setores (malha) | Agregado | Confere? |
|---|---:|---:|---|
| 2927408018 | 38,329 | 38,329 | sim |
| 2927408117 | 52,564 | 52,564 | sim |
| Σ bairros de Salvador | 2,418,518 | 2,417,678 | sim |

> Na última linha, "Confere?" compara a soma dos agregados por bairro com a população municipal publicada (2.417.678). A soma dos setores da malha difere em poucas centenas de pessoas porque a malha com atributos e o arquivo Básico têm versões de publicação diferentes (`BA_setores_CD2022.gpkg` vs. `basico_BR_20260520`). Os indicadores usam os agregados.

## 3. Ausências e sigilo (IBGE)

| Nível | Tema | Linhas (Salvador) | Células `X` (sigilo) | Células vazias/`.` |
|---|---|---:|---:|---:|
| bairro | basico | 170 | 0 | 4 |
| bairro | dom1 | 170 | 0 | 10 |
| bairro | dom2 | 170 | 0 | 14 |
| bairro | demo | 170 | 0 | 7 |
| bairro | alfa | 170 | 0 | 2 |
| bairro | cor | 170 | 0 | 5 |
| bairro | renda | 169 | 0 | 0 |
| bairro | entorno | 170 | 0 | 7 |
| municipio | basico | 1 | 0 | 0 |
| municipio | dom1 | 1 | 0 | 0 |
| municipio | dom2 | 1 | 0 | 0 |
| municipio | demo | 1 | 0 | 0 |
| municipio | alfa | 1 | 0 | 0 |
| municipio | cor | 1 | 0 | 0 |
| municipio | renda | 1 | 0 | 0 |
| municipio | entorno | 1 | 0 | 0 |
| setor | basico | 4542 | 0 | 0 |
| setor | dom2 | 4504 | 4600 | 0 |
| setor | demo | 4504 | 432 | 0 |
| setor | renda | 4504 | 84 | 0 |
| setor | entorno | 4482 | 105 | 0 |

**Tratamento:** nenhum valor foi imputado. `X` e `.` viram nulos. Indicadores com denominador nulo ou zero ficam nulos. Em somas de categorias minoritárias (ex.: V00310 fossa ligada à rede, V00398 caçamba, V00112–V00118 formas raras de abastecimento), `X` conta como 0, desde que a categoria principal (V00111) esteja presente. O viés é pequeno, porque o IBGE suprime apenas contagens muito baixas.

Indicadores ainda nulos por setor (dos 172 setores-foco):

`pct_0_14`: 3, `pct_60_mais`: 1, `pct_mulheres`: 1, `renda_media_responsavel`: 1, `renda_mediana_responsavel`: 1, `renda_mediana_sm`: 1, `pct_agua_rede`: 1, `pct_agua_canalizada`: 1, `pct_esgoto_adequado`: 1, `pct_lixo_coletado`: 12, `pct_sem_banheiro_exclusivo`: 33, `pct_iluminacao_publica`: 3, `pct_via_pavimentada`: 3, `pct_bueiro`: 3, `pct_calcada`: 3, `pct_ponto_onibus`: 3, `pct_sem_arborizacao`: 3, `razao_renda_media_salvador`: 1

Indicadores nulos por bairro (de 170 bairros de Salvador): `populacao`: 1, `domicilios_total`: 1, `domicilios_ocupados`: 1, `media_moradores`: 1, `densidade_demografica`: 1, `pct_0_14`: 1, `pct_60_mais`: 1, `pct_mulheres`: 1, `renda_media_responsavel`: 1, `renda_mediana_responsavel`: 1, `renda_mediana_sm`: 1, `taxa_analfabetismo`: 1, `pct_preta_parda`: 1, `pct_agua_rede`: 1, `pct_agua_canalizada`: 1, `pct_esgoto_adequado`: 1, `pct_lixo_coletado`: 1, `pct_sem_banheiro_exclusivo`: 1, `pct_dom_5mais_moradores`: 1, `pct_habitacao_precaria`: 1, `pct_apartamento`: 1, `pct_iluminacao_publica`: 1, `pct_via_pavimentada`: 1, `pct_bueiro`: 1, `pct_calcada`: 1, `pct_ponto_onibus`: 1, `pct_sem_arborizacao`: 1, `pct_pop_fcu`: 1, `razao_renda_media_salvador`: 1.

### Outliers e pontos de atenção

- A variância do rendimento do responsável (V06005) em Beiru/Tancredo Neves é muito alta (≈3,4×10⁹), o que indica um rendimento extremo isolado. Por isso a **mediana** (R$ 1.212) é mais representativa que a média nos dois bairros.
- Setores com renda média muito alta em Pernambués (máx. > R$ 30 mil) puxam a média do bairro para cima. O IEVS usa winsorização p5–p95 antes do min-max.
- Os percentuais do entorno usam como base os domicílios em setores pesquisados no entorno (V05000), que inclui "não declarado".

## 4. EPE: verificações

- Linhas totais: 423,751; período ['20110101', '20251201']; UFs: 27.
- Residencial BA: 4338 linhas; consumo nulo: 96; consumidores nulos: 1; consumo negativo: 0.
- Tratamento: células vazias tratadas como ausentes (ignoradas na soma); não houve imputação.
- Dupla contagem: verificado que não há linhas `TOTAL` na subclasse residencial. As linhas são folhas (subclasse × tensão × faixa), por isso a soma é válida.
- Anos incompletos excluídos: BA [], BR [].
- Regra de escala: o ETL **falha** se algum indicador da EPE for associado a bairro ou setor.

## 5. IPEA

- Arquivo(s): ivs_salvador_municipio_udh.csv; linhas lidas: 1912; linhas de interesse: 68.
- Territórios: Arenoso / Beiru-Tancredo Neves / Engomadeira, Beiru-Tancredo Neves : Condominio Arvoredo 1, Beiru-Tancredo Neves : Condominio Arvoredo 2, Caminho das Árvores / Pernambués : Estação Rodoviária / Vivendas do Iguatemi, Pernambués / Resgate : Centro Social Urbano de Pernambués, Pernambués : 1ª Cipm, Pernambués : Baixa do Manu / Alto da Ventosa, Pernambués : Horto Bela Vista, Salvador.
- Valores fora do intervalo [0,1]: 0.

## 6. IEVS (exploratório)

- Bairros elegíveis: 163 (população ≥ 1000 e sem ausências); excluídos: 7.
- Setores válidos: 169; sem dados completos: 3.
- Menor correlação de Spearman entre o ranking base e os 11 cenários alternativos: bairros 0.91, setores 0.805.

## 7. Integridade do banco (pré-carga)

- Territórios: 353 (setor: 172, bairro: 170, udh: 8, pais: 1, estado: 1, municipio: 1).
- Indicadores: 46; observações: 10,789.
- Chave única (território, indicador, fonte, ano) verificada; todas as FKs foram resolvidas antes da carga.
- Valores nulos em `observacoes.valor`: 0 (nulos não são carregados).
