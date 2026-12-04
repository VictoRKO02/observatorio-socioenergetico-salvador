# Relatório analítico: Beiru/Tancredo Neves × Pernambués

**Observatório de Vulnerabilidade Socioenergética de Salvador.** Projeto integrador da UC Desenvolvimento Fullstack (AV3).

- Painel: <https://observatorio-socioenergetico-salvad.vercel.app>
- Dados: Supabase (PostgreSQL). Os números abaixo vêm das views `vw_comparativo_bairros` e `vw_energia_bahia` e dos arquivos de `data/processed/`.
- Reprodução: `python etl/run_all.py --carga`.

## Como ler este relatório

- **Eixo da comparação:** o Censo Demográfico 2022 (IBGE) é o eixo principal da comparação, como pede a orientação docente. Os dois bairros têm a mesma fonte, o mesmo ano e a mesma definição.
- **IPEA:** o IVS do IPEA só existe para 2000 e 2010, na escala de **UDH** (Unidade de Desenvolvimento Humano). UDH não equivale a bairro, por isso o IVS entra apenas como contexto.
- **EPE:** os dados da EPE são da **Bahia** e do Brasil. Eles nunca são atribuídos aos bairros, e o ETL falha se isso acontecer.
- **Classificação dos indicadores:** cada indicador traz uma de três classificações (ver `docs/catalogo_indicadores.md`):
  - *observado*: valor publicado pela fonte;
  - *derivado*: calculado por fórmula documentada;
  - *proxy*: aproximação, com justificativa e limitações.
- **Diferenças:** são calculadas como *Beiru − Pernambués*. Em indicadores percentuais, a diferença está em pontos percentuais (p.p.).

**Equivalência Beiru = Tancredo Neves.** Na malha oficial de bairros do IBGE 2022, Beiru e Tancredo Neves formam **um único bairro**, de nome composto "Beiru / Tancredo Neves" (código `2927408018`). Não há dois polígonos a somar. A soma da população dos 72 setores censitários do bairro (38.329) confere exatamente com o agregado por bairro (ver `docs/relatorio_qualidade.md`, seção 2).

---

## 1. Qual é o perfil demográfico dos dois bairros?

| Indicador (Censo 2022) | Beiru/T. Neves | Pernambués | Salvador | Classif. |
|---|---:|---:|---:|---|
| População residente | 38.329 | 52.564 | 2.417.678 | observado |
| Domicílios particulares ocupados | 15.458 | 21.568 | 959.423 | observado |
| Área (km²) | 1,64 | 3,21 | 693,4 | observado |
| Densidade (hab/km²) | **23.426** | 16.388 | 3.486 | derivado |
| Moradores por domicílio | 2,5 | 2,4 | 2,5 | observado |
| População de 0 a 14 anos (%) | 18,0 | 15,8 | 16,8 | derivado |
| População de 60 anos ou mais (%) | 15,0 | 15,0 | 16,5 | derivado |
| População preta ou parda (%) | **91,5** | 86,6 | 83,3 | derivado |
| População em setores de Favela/Comunidade Urbana (%) | **91,0** | 70,2 | 42,7 | derivado |

**Leitura.** Os dois bairros são muito densos:
- Beiru/Tancredo Neves tem **6,7 vezes** a densidade de Salvador e é o 27º bairro mais denso da cidade.
- Pernambués tem 4,7 vezes a densidade de Salvador e é o 53º.

Beiru/Tancredo Neves é mais jovem (+2,2 p.p. de crianças) e tem mais população negra (+4,9 p.p.).

O traço mais marcante é a ocupação por **Favelas e Comunidades Urbanas** (FCU, delimitação do IBGE 2022):
- Em Beiru/Tancredo Neves, 91% dos moradores vivem nelas (63 dos 72 setores).
- Em Pernambués, são 70% (73 dos 100 setores).
- Em Salvador, são 43%.

**Limitação.** A densidade usa a área total do bairro, incluindo áreas não residenciais. A classificação FCU é territorial: ela não descreve as condições de cada domicílio.

## 2. Como se distribuem os indicadores de rendimento?

| Indicador (Censo 2022) | Beiru/T. Neves | Pernambués | Salvador |
|---|---:|---:|---:|
| Rendimento médio do responsável (R$) | 2.035,87 | 2.316,25 | 3.160,73 |
| Rendimento mediano do responsável (R$) | **1.212,00** | **1.212,00** | 1.230,00 |
| Mediana em salários mínimos (SM de 2022 = R$ 1.212) | 1,00 | 1,00 | 1,01 |
| Razão média do bairro / média de Salvador | 0,64 | 0,73 | 1 |

**A mediana descreve melhor os bairros do que a média.** Nos dois bairros, metade dos responsáveis por domicílio ganha **até um salário mínimo**. A média é puxada por poucos valores altos. Em Beiru/Tancredo Neves, a variância do rendimento é cerca de 3,4×10⁹, sinal de um rendimento extremo isolado (ver o relatório de qualidade).

**Distribuição por setor censitário** (rendimento médio do responsável):

| | p10 | p25 | mediana | p75 | p90 | máx. |
|---|---:|---:|---:|---:|---:|---:|
| Beiru/T. Neves (71 setores) | 1.197 | 1.268 | 1.342 | 1.536 | 2.649 | 36.672 |
| Pernambués (100 setores) | 1.210 | 1.293 | 1.499 | 2.061 | 3.570 | 14.614 |

- Em Beiru/Tancredo Neves, três quartos dos setores têm renda média até R$ 1.536. O bairro é homogeneamente de baixa renda.
- Pernambués é mais desigual por dentro: o quartil superior passa de R$ 2.000. Isso combina com os conjuntos e condomínios próximos à Rodoviária e ao Iguatemi.
- Dentro de FCU, a renda média típica (mediana dos setores) é R$ 1.336 em Beiru/Tancredo Neves e R$ 1.403 em Pernambués. Fora de FCU, é R$ 3.056 e R$ 3.218. A fronteira da FCU separa dois patamares de renda.
- Há setores com renda média abaixo de 1 SM: 8 em Beiru/Tancredo Neves e 11 em Pernambués.

**Posição na cidade.** Pela renda média, os bairros ficam no meio da distribuição de Salvador: 103º e 110º menor valor entre 169 bairros. A renda média de Salvador é alta por causa de poucos bairros muito ricos. Isso mostra como a média engana numa cidade com essa desigualdade.

**Limitação.** O Censo publica o rendimento **do responsável** pelo domicílio. Não é a renda domiciliar per capita, nem inclui transferências como o Bolsa Família de forma separada.

## 3. Quais condições habitacionais podem representar vulnerabilidade?

| Indicador (Censo 2022) | Beiru/T. Neves | Pernambués | Salvador | Classif. |
|---|---:|---:|---:|---|
| Abastecimento de água pela rede geral (%) | 99,98 | 99,93 | 99,37 | derivado |
| Esgotamento adequado (rede ou fossa ligada à rede) (%) | 98,3 | 99,0 | 95,1 | derivado |
| Lixo coletado (%) | 97,5 | **95,6** | 98,3 | derivado |
| Domicílios com 5 ou mais moradores (%) | 5,7 | 5,1 | 5,9 | proxy |
| Cômodo, cortiço ou estrutura degradada (%) | 0,30 | 0,25 | 0,15 | proxy |
| Apartamentos (%) | 9,5 | 21,1 | 28,2 | derivado |

**Leitura.** Nas médias do bairro, a cobertura de água e de esgoto é praticamente universal, e até acima de Salvador. A vulnerabilidade habitacional não aparece nas médias, aparece **dentro** dos bairros:
- Há setores com apenas **26% de esgotamento adequado** em Beiru/Tancredo Neves.
- Há setores com **9,5% de lixo coletado** em Pernambués e 25% em Beiru/Tancredo Neves.

Outros sinais:
- A proporção de moradias precárias (cômodo, cortiço, estrutura degradada) é o dobro da de Salvador, embora pequena em termos absolutos.
- O padrão construtivo é de casas autoconstruídas em lotes pequenos: só 9,5% de apartamentos em Beiru/Tancredo Neves, contra 28% em Salvador.

**Relevância energética (hipótese, não medição).** Casas autoconstruídas e adensadas, com laje exposta e pouca ventilação, tendem a ter pior desempenho térmico e mais risco em instalações elétricas improvisadas. O Censo **não mede** nada disso diretamente.

**Limitação.** "Esgotamento adequado" é o que o morador declara. Ele não garante tratamento nem ausência de extravasamento. Alguns percentuais por setor passam um pouco de 100%, porque o Censo usa bases diferentes de domicílios nesses temas. Isso está documentado e não foi corrigido à mão.

## 4. Quais diferenças existem na infraestrutura urbana?

Fonte: Censo 2022, *Características urbanísticas do entorno dos domicílios*.

| Indicador | Beiru/T. Neves | Pernambués | Salvador | Diferença (B − P) |
|---|---:|---:|---:|---:|
| Iluminação pública na face (%) | 96,5 | 98,5 | 98,2 | −2,0 p.p. |
| Via pavimentada (%) | 98,2 | 98,7 | 97,9 | −0,4 p.p. |
| Bueiro ou boca de lobo (%) | 60,9 | 68,9 | 55,6 | −8,0 p.p. |
| Calçada (%) | 39,5 | 38,6 | 56,9 | +0,9 p.p. |
| Ponto de ônibus na face (%) | 6,1 | 5,1 | 8,3 | +1,0 p.p. |
| Face **sem** arborização (%) | **74,4** | 65,1 | 65,2 | +9,3 p.p. |

**Leitura.**
- **Pavimentação e iluminação** estão quase universalizadas nas médias. Mesmo assim, há setores com 13% de iluminação em Beiru/Tancredo Neves e 0% em Pernambués: becos e escadarias sem ponto de luz.
- **Calçada** é o maior déficit dos dois bairros: cerca de 39%, contra 57% em Salvador. A mediana por setor é de 31% e 18%.
- **Arborização** é a maior diferença entre os bairros. Três em cada quatro domicílios de Beiru/Tancredo Neves ficam em face de quadra sem nenhuma árvore. Isso tem relação direta com o **desconforto térmico**: ilha de calor e maior necessidade de ventilação ou refrigeração.
- **Drenagem (bueiro)** é melhor que a média da cidade, mas fica abaixo de 70% nos dois bairros.

**Limitação.** Iluminação pública indica a presença de poste ou ponto de luz na face. Ela **não mede** a continuidade nem a qualidade do fornecimento de energia nos domicílios.

## 5. Quais indicadores permitem discutir riscos de vulnerabilidade energética?

O Censo 2022 **não** pergunta sobre conta de luz, ligação irregular, interrupções ou eletrodomésticos. Por isso, a discussão usa indicadores indiretos (proxies), cada um com a sua limitação:

| Dimensão do risco | Indicador usado | Por que ajuda | O que não mede |
|---|---|---|---|
| Restrição econômica ao uso de energia | Rendimento mediano de 1 SM; renda média de 0,64–0,73 da de Salvador | A conta de luz pesa mais em orçamentos pequenos | Gasto real com energia, acesso à Tarifa Social |
| Informalidade e instalações | % da população em FCU (91% e 70%) | Áreas de FCU concentram ligações improvisadas e redes antigas | Se a ligação de cada domicílio é regular |
| Desconforto térmico | % de face sem árvores (74% e 65%); densidade de 16–23 mil hab/km²; poucos apartamentos | Calor urbano e moradia adensada aumentam a demanda por ventilação | Temperatura interna, material da cobertura |
| Infraestrutura do entorno | Iluminação pública, calçada, drenagem | Ambiente urbano precário costuma vir junto de rede elétrica precária | Qualidade e continuidade do fornecimento (DEC/FEC) |

### IEVS exploratório (desafio adicional): NÃO é índice oficial

O IEVS é uma combinação exploratória de variáveis do Censo 2022. **Não é um índice oficial e não é medida validada de pobreza energética.** Ele serve para ordenar territórios de forma relativa e orientar perguntas, nunca para afirmar que uma família está em pobreza energética.

- **Variáveis** (todas do IBGE, Censo 2022; ↑ quer dizer que um valor maior indica mais vulnerabilidade):
  - *Renda:* rendimento médio (↓, invertido) e rendimento mediano do responsável (↓, invertido).
  - *Habitação:* moradores por domicílio (↑), % sem esgotamento adequado (↑) e % da população em FCU (↑). Na escala de setor, a FCU vale 100 ou 0.
  - *Entorno urbano:* % de face sem árvores (↑), % sem via pavimentada (↑) e % sem iluminação pública (↑).
- **Normalização base:** cada variável é winsorizada nos percentis 5 e 95 e depois reescalada de 0 a 1 (min-max) dentro do conjunto comparado.
  - Escala bairro: 163 bairros de Salvador com população de pelo menos 1.000 e sem ausências.
  - Escala setor: os 169 setores dos dois bairros com dados completos.
- **Pesos base:** a média simples das variáveis forma cada dimensão, e o IEVS é a média das três dimensões, com peso de 1/3 cada.
- **Resultado base (escala bairro):**

  | | Renda | Habitação | Entorno | **IEVS** | Posição (1 = mais vulnerável) |
  |---|---:|---:|---:|---:|---:|
  | Beiru/T. Neves | 0,96 | 0,53 | 0,54 | **0,68** | 32º de 163 (percentil 81) |
  | Pernambués | 0,94 | 0,38 | 0,35 | **0,56** | 97º de 163 (percentil 41) |

- **Teste de sensibilidade:** foram testados 12 cenários, combinando 3 normalizações (min-max, percentil e z-score reescalado) com 4 esquemas de pesos (iguais, renda 50%, habitação 50% e entorno 50%).
  - A correlação de Spearman entre o ranking base e cada cenário ficou sempre **≥ 0,91** entre bairros e ≥ 0,80 entre setores.
  - Beiru/Tancredo Neves fica entre o 31º e o 68º lugar em todos os cenários.
  - Pernambués fica entre o 94º e o 102º lugar.
  - **A ordem "Beiru/T. Neves mais vulnerável que Pernambués" se mantém nos 12 cenários.** Dados em `data/processed/ievs_sensibilidade.csv` e na tela *Visão geral*.
- **Escala setor:** o IEVS médio é 0,61 em Beiru/Tancredo Neves e 0,51 em Pernambués. Dos 20 setores com maior IEVS, 14 ficam em Beiru/Tancredo Neves. A dispersão interna é grande (desvio-padrão de 0,17 a 0,19). O mapa da tela *Mapa* mostra onde esses setores estão.
- **Cuidado com a renda:** o componente de renda fica perto de 1 nos dois bairros porque a mediana deles coincide com o piso de Salvador (1 SM). O min-max achata essa diferença, por isso ela pouco separa os bairros.

## 6. Como os dados energéticos da Bahia contextualizam os territórios?

Fonte: EPE, *Anuário Estatístico de Energia Elétrica*, dados abertos mensais por UF, de 2011 a 2025. **Escala estadual.**

| Bahia | 2011 | 2019 | 2022 | 2025 |
|---|---:|---:|---:|---:|
| Consumo residencial (GWh/ano) | 5.367 | 7.342 | 7.555 | 8.049 |
| Consumidores residenciais (dez.) | 4,49 mi | 5,40 mi | 5,79 mi | 6,24 mi |
| Consumo médio residencial (kWh/mês) | 101 | 115 | 110 | 109 |
| Consumidores na subclasse baixa renda (% dos residenciais) | 26,8 | 19,5 | 28,2 | **32,9** |
| Consumo médio da baixa renda (kWh/mês) | 71 | 114 | 109 | 100 |
| Consumidores residenciais com consumo de até 100 kWh/mês (%) | 65,8 | 59,7 | 59,9 | 56,6 |

**Leitura.**
- O consumo residencial médio da Bahia, de **~109 kWh/mês**, equivale a cerca de **60% da média brasileira** (179 kWh/mês em 2025).
- Mais da metade dos consumidores residenciais baianos consome até 100 kWh/mês.
- Um terço deles está na subclasse **baixa renda** (Tarifa Social), contra 21% no Brasil.
- O salto da baixa renda a partir de 2020–2021 coincide com a inclusão automática de famílias do CadÚnico na Tarifa Social (Lei 14.203/2021). É uma mudança de cadastro, não necessariamente de pobreza.

**Como isso contextualiza os bairros.** O consumo baixo é a regra no estado. Com renda mediana de 1 SM, é plausível que boa parte dos domicílios dos dois bairros esteja nas faixas de baixo consumo ou na Tarifa Social. Esta é uma **hipótese a verificar**, não um dado dos bairros. A EPE não publica dados por bairro nem por município nesta base, e o observatório nunca atribui esses valores a Beiru/Tancredo Neves ou a Pernambués. Na tela *Análise energética*, os dados estaduais ficam visualmente separados dos dados locais.

## 7. Que informações seriam necessárias para medir diretamente a vulnerabilidade energética das famílias?

1. **Gasto com energia em relação à renda** (comprometimento acima de 10%, por exemplo): exige a POF/IBGE com recorte local, ou uma pesquisa amostral própria nos bairros.
2. **Consumo faturado por unidade consumidora e por área**: dados da distribuidora (Neoenergia Coelba) agregados por setor ou CEP, obtidos via ANEEL ou pela Lei de Acesso à Informação.
3. **Adesão à Tarifa Social e elegíveis fora dela**: cruzamento entre o CadÚnico e a base da distribuidora, por bairro.
4. **Inadimplência, cortes e religações**, por área (distribuidora ou ANEEL).
5. **Qualidade do fornecimento**: DEC e FEC por conjunto elétrico (ANEEL), para substituir a proxy de iluminação pública.
6. **Ligações irregulares e perdas não técnicas** por área.
7. **Condições térmicas da moradia**: material da cobertura, ventilação, temperatura interna, posse de ventilador e geladeira. Isso exige pesquisa domiciliar, como a PNAD Contínua com módulo de características do domicílio, ou levantamento local.
8. **Uso de combustíveis para cocção** (GLP, lenha, carvão) e o gasto com GLP.

## 8. Que intervenções poderiam ser priorizadas, considerando evidências e limitações?

As intervenções abaixo partem do que os dados mostram e devem ser validadas em campo.

1. **Busca ativa para a Tarifa Social de Energia** em setores de FCU com renda média abaixo de 1,5 SM: 63 setores em Beiru/Tancredo Neves e 73 em Pernambués estão em FCU. *Evidência:* renda mediana de 1 SM e um terço da Bahia na baixa renda. *Limitação:* não se sabe quantos já são beneficiários.
2. **Regularização e segurança de instalações elétricas** em FCU, com troca de fiação e padrões de entrada, em parceria com a distribuidora. *Limitação:* o Censo não mede irregularidade; é preciso confirmar com a distribuidora.
3. **Arborização e sombreamento** nas faces sem árvores, começando por Beiru/Tancredo Neves (74%). *Evidência:* é a maior diferença entre os bairros e tem efeito direto no conforto térmico.
4. **Iluminação de becos e escadarias** e **calçadas** nos setores com menor cobertura. *Evidência:* há setores com 0–13% de iluminação e a média de calçada é de 39%. A iluminação também melhora a segurança e a mobilidade a pé.
5. **Saneamento e coleta de lixo focalizados** nos poucos setores críticos (26% de esgoto adequado; 10–25% de lixo coletado). As médias de bairro escondem esses casos.
6. **Eficiência energética para baixa renda**: troca de lâmpadas e de geladeiras antigas e telhados frios, pelo Programa de Eficiência Energética da ANEEL, aplicado à distribuidora.

**Como priorizar.** O IEVS por setor (tela *Mapa*) pode ordenar *onde* começar, desde que se leve em conta a limitação já descrita: é um índice exploratório e relativo aos dois bairros.

## Limitações gerais

- **Diferença de anos entre as fontes:** Censo 2022, IVS de 2010 e EPE de 2011 a 2025. Não se combinam fontes de anos ou escalas diferentes num mesmo indicador.
- **Escalas diferentes:** a UDH do IPEA não coincide com o bairro e só aparece como contexto. Os dados da EPE são estaduais.
- **Sigilo estatístico do IBGE:** valores marcados com "X" e células vazias viram nulos, sem imputação. Ver `docs/relatorio_qualidade.md`.
- **Médias de bairro escondem desigualdade interna.** Por isso o observatório também mostra os setores censitários.
- **Proxies não medem pobreza energética.** Baixa renda não prova pobreza energética de uma família, e iluminação pública não mede o fornecimento nos domicílios.

## Conclusões

1. Os dois bairros são **populares, negros, muito densos e majoritariamente em FCU**, com renda mediana de 1 salário mínimo. Beiru/Tancredo Neves é mais homogêneo e mais vulnerável. Pernambués é mais desigual por dentro.
2. Os serviços básicos (água, esgoto, pavimentação e iluminação) estão quase universalizados nas médias, mas **falham em setores específicos**. A desigualdade é intrabairro.
3. Os maiores déficits urbanos são **calçadas e arborização**. A arborização tem relação direta com o risco térmico e energético.
4. O contexto estadual (consumo baixo e um terço de baixa renda na Bahia) é compatível com **restrição econômica ao uso de energia** nesses territórios, mas medir isso exige os dados do item 7.
5. O IEVS exploratório mantém Beiru/Tancredo Neves como mais vulnerável que Pernambués em todos os 12 cenários de sensibilidade. É uma ferramenta de priorização, **não um índice oficial**.
