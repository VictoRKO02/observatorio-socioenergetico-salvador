"""Dicionário único de indicadores (alimenta o ETL, a tabela `indicadores` e a tela Metodologia).

classificacao:
  - observado : valor publicado diretamente pela fonte oficial para o território e período
  - derivado  : cálculo sobre variáveis oficiais com fórmula documentada
  - proxy     : aproximação de fenômeno não medido diretamente (exige justificativa e limitações)

Convenção de variáveis (Censo 2022):
  DPPO = domicílios particulares permanentes ocupados.
  Denominador DPPO das variáveis de "Características do Domicílio - Parte 2" = soma das formas
  de abastecimento de água V00111..V00118 (todas as DPPO são classificadas em exatamente uma forma).
"""
from ibge_utils import pct

DEN_DPPO_DOM2 = [f"V00{n}" for n in range(111, 119)]


def _den_dppo(df):
    # Categorias minoritárias de abastecimento podem vir suprimidas ("X", sigilo) em setores pequenos.
    # Tratamento: soma das categorias disponíveis (X = 0), exigindo a categoria principal (V00111) presente.
    return df[DEN_DPPO_DOM2].sum(axis=1, min_count=1).where(df["V00111"].notna())


def _z(s):
    """Categoria complementar/minoritária suprimida por sigilo -> 0 (registrado no relatório de qualidade)."""
    return s.fillna(0)


def _soma(df, cols):
    return df[cols].sum(axis=1, min_count=len(cols))


IND = []


def ind(codigo, nome, dimensao, unidade, classificacao, fonte, formula, descricao, limitacoes, f=None,
        justificativa=None, escalas=("bairro", "municipio"), maior_pior=None, casas=1):
    IND.append(dict(codigo=codigo, nome=nome, dimensao=dimensao, unidade=unidade, classificacao=classificacao,
                    fonte=fonte, formula=formula, descricao=descricao, limitacoes=limitacoes,
                    justificativa=justificativa, escalas=list(escalas), maior_pior=maior_pior, casas=casas, f=f))


B, S, M = "bairro", "setor", "municipio"

# ----------------------------------------------------------------------------- Demográfica
ind("populacao", "População residente", "demografica", "pessoas", "observado", "IBGE_CENSO2022_BAIRRO",
    "V0001 (Básico)", "Total de pessoas residentes na data de referência do Censo 2022.",
    "Contagem do universo; setores podem ter imputação de domicílios (ver % imputados).",
    lambda d: d["V0001"], escalas=(B, S, M), casas=0)
ind("domicilios_total", "Domicílios recenseados", "demografica", "domicílios", "observado", "IBGE_CENSO2022_BAIRRO",
    "V0002 (Básico)", "Total de domicílios (particulares e coletivos, ocupados ou não).",
    "Inclui domicílios vagos e de uso ocasional.", lambda d: d["V0002"], escalas=(B, S, M), casas=0)
ind("domicilios_ocupados", "Domicílios particulares ocupados", "demografica", "domicílios", "observado", "IBGE_CENSO2022_BAIRRO",
    "V0007 (Básico) = DPPO + DPIO", "Domicílios particulares permanentes e improvisados ocupados.",
    "—", lambda d: d["V0007"], escalas=(B, S, M), casas=0)
ind("media_moradores", "Média de moradores por domicílio", "demografica", "moradores/domicílio", "observado", "IBGE_CENSO2022_BAIRRO",
    "V0005 (Básico)", "Média de moradores em domicílios particulares ocupados.",
    "Média esconde a distribuição (ver % com 5+ moradores).", lambda d: d["V0005"], escalas=(B, S, M), casas=2)
ind("area_km2", "Área territorial", "demografica", "km²", "observado", "IBGE_MALHA2022",
    "AREA_KM2 (malha 2022)", "Área do polígono oficial do território.", "Área bruta (inclui vias e áreas não residenciais).",
    lambda d: d["AREA_KM2"], escalas=(B, S, M), casas=3)
ind("densidade_demografica", "Densidade demográfica", "demografica", "hab/km²", "derivado", "IBGE_CENSO2022_BAIRRO",
    "V0001 / AREA_KM2", "Habitantes por km² de área bruta.", "Área bruta subestima a densidade residencial líquida.",
    lambda d: d["V0001"] / d["AREA_KM2"], escalas=(B, S, M), casas=0)
ind("pct_0_14", "População de 0 a 14 anos", "demografica", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "(V01031+V01032+V01033) / V01006 × 100", "Participação de crianças e adolescentes na população.",
    "—", lambda d: pct(_soma(d, ["V01031", "V01032", "V01033"]), d["V01006"]), escalas=(B, S, M))
ind("pct_60_mais", "População de 60 anos ou mais", "demografica", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "(V01040+V01041) / V01006 × 100", "Participação de idosos (grupo sensível a calor e a custos de saúde/energia).",
    "—", lambda d: pct(_soma(d, ["V01040", "V01041"]), d["V01006"]), escalas=(B, S, M))
ind("pct_mulheres", "População feminina", "demografica", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "V01008 / V01006 × 100", "Participação de mulheres na população.", "—",
    lambda d: pct(d["V01008"], d["V01006"]), escalas=(B, S, M))

# ----------------------------------------------------------------------------- Econômica
ind("renda_media_responsavel", "Rendimento médio do responsável", "economica", "R$ (2022)", "observado", "IBGE_CENSO2022_RENDA",
    "V06004 (Renda do Responsável)", "Rendimento nominal médio mensal das pessoas responsáveis com rendimento, em DPPO.",
    "Só o responsável (não é renda domiciliar per capita); média sensível a valores extremos; valores nominais de 2022.",
    lambda d: d["V06004"], escalas=(B, S, M), maior_pior=False, casas=2)
ind("renda_mediana_responsavel", "Rendimento mediano do responsável", "economica", "R$ (2022)", "observado", "IBGE_CENSO2022_RENDA",
    "V06006 (Renda do Responsável)", "Rendimento nominal mediano mensal das pessoas responsáveis com rendimento.",
    "Exclui responsáveis sem rendimento; mediana agrupada em valores redondos (ex.: 1 salário mínimo).",
    lambda d: d["V06006"], escalas=(B, S, M), maior_pior=False, casas=2)
ind("renda_mediana_sm", "Mediana do rendimento do responsável em salários mínimos", "economica", "salários mínimos", "derivado",
    "IBGE_CENSO2022_RENDA", "V06006 / 1.212 (salário mínimo vigente em 2022)",
    "Expressa a mediana em múltiplos do salário mínimo de 2022 (R$ 1.212).",
    "Não é linha de pobreza; não considera tamanho do domicílio.",
    lambda d: d["V06006"] / 1212.0, escalas=(B, S, M), maior_pior=False, casas=2)
ind("razao_renda_media_salvador", "Renda média do responsável relativa a Salvador", "economica", "razão (Salvador = 1)", "derivado",
    "IBGE_CENSO2022_RENDA", "V06004 do território / V06004 de Salvador",
    "Quanto a renda média do responsável do território representa da média municipal.",
    "Comparação de médias, sensível a extremos.", None, escalas=(B, S), maior_pior=False, casas=2)

# ----------------------------------------------------------------------------- Social
ind("taxa_analfabetismo", "Taxa de analfabetismo (15 anos ou mais)", "social", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "V00901 / (V00900 + V00901) × 100", "Pessoas de 15+ anos que não sabem ler e escrever.",
    "Alfabetização autodeclarada; não mede escolaridade/anos de estudo.",
    lambda d: pct(d["V00901"], d["V00900"] + d["V00901"]), escalas=(B, M), maior_pior=True)
ind("pct_preta_parda", "População preta ou parda", "social", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "(V01318 + V01320) / (V01317+…+V01321) × 100", "Participação da população autodeclarada preta ou parda.",
    "Indicador de composição; não é, por si, medida de vulnerabilidade.",
    lambda d: pct(d["V01318"] + d["V01320"], _soma(d, ["V01317", "V01318", "V01319", "V01320", "V01321"])), escalas=(B, M))
ind("pct_pop_fcu", "População em setores de Favelas e Comunidades Urbanas", "social", "%", "derivado", "IBGE_MALHA2022",
    "Σ V0001 dos setores com CD_FCU preenchido / Σ V0001 dos setores × 100",
    "Participação da população residente em setores classificados pelo IBGE como Favela ou Comunidade Urbana (FCU).",
    "Classificação do setor inteiro; não identifica domicílios individualmente.", None, escalas=(B, M), maior_pior=True)

# ----------------------------------------------------------------------------- Habitacional
ind("pct_agua_rede", "Domicílios com abastecimento pela rede geral", "habitacional", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "V00111 / Σ(V00111..V00118) × 100", "DPPO que utilizam principalmente a rede geral de distribuição de água.",
    "Não mede intermitência/regularidade do abastecimento.",
    lambda d: pct(d["V00111"], _den_dppo(d)), escalas=(B, S, M), maior_pior=False)
ind("pct_agua_canalizada", "Domicílios com água canalizada até dentro de casa", "habitacional", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "V00199 / Σ(V00111..V00118) × 100", "DPPO com água encanada chegando dentro da casa/apartamento.",
    "—", lambda d: pct(d["V00199"], _den_dppo(d)), escalas=(B, S, M), maior_pior=False)
ind("pct_esgoto_adequado", "Domicílios com esgotamento adequado", "habitacional", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "(V00309 + V00310) / Σ(V00111..V00118) × 100",
    "DPPO com esgoto ligado à rede geral/pluvial ou fossa séptica ligada à rede.",
    "Rede pluvial pode não ter tratamento; não mede extravasamentos.",
    lambda d: pct(d["V00309"] + _z(d["V00310"]), _den_dppo(d)), escalas=(B, S, M), maior_pior=False)
ind("pct_lixo_coletado", "Domicílios com lixo coletado", "habitacional", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "(V00397 + V00398) / Σ(V00111..V00118) × 100", "DPPO com lixo coletado no domicílio ou em caçamba de serviço de limpeza.",
    "Não mede frequência da coleta.", lambda d: pct(d["V00397"] + _z(d["V00398"]), _den_dppo(d)), escalas=(B, S, M), maior_pior=False)
ind("pct_sem_banheiro_exclusivo", "Domicílios sem banheiro de uso exclusivo", "habitacional", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "V00495 / Σ(V00111..V00118) × 100", "DPPO sem banheiro de uso exclusivo com chuveiro e vaso sanitário.",
    "—", lambda d: pct(d["V00495"], _den_dppo(d)), escalas=(B, S, M), maior_pior=True)
ind("pct_dom_5mais_moradores", "Domicílios com 5 ou mais moradores", "habitacional", "%", "proxy", "IBGE_CENSO2022_BAIRRO",
    "Σ(V00021..V00026) / V00001 × 100",
    "Proxy de adensamento domiciliar (o Censo 2022 não divulga cômodos/dormitórios nestes agregados).",
    "Não considera o tamanho da moradia; famílias grandes não são necessariamente adensadas.",
    lambda d: pct(_soma(d, ["V00021", "V00022", "V00023", "V00024", "V00025", "V00026"]), d["V00001"]),
    justificativa="Adensamento eleva carga térmica e demanda energética por m² e é componente clássico de inadequação habitacional.",
    escalas=(B, M), maior_pior=True)
ind("pct_habitacao_precaria", "Domicílios em cômodos/cortiço ou estrutura degradada", "habitacional", "%", "proxy", "IBGE_CENSO2022_BAIRRO",
    "(V00050 + V00052) / V00001 × 100",
    "Proxy de precariedade construtiva: habitação em casa de cômodos/cortiço ou estrutura residencial degradada/inacabada.",
    "Categorias raras; subnotificação possível; não mede qualidade de instalações elétricas.",
    lambda d: pct(d["V00050"] + d["V00052"], d["V00001"]),
    justificativa="Precariedade construtiva associa-se a instalações elétricas improvisadas e baixo isolamento térmico.",
    escalas=(B, M), maior_pior=True, casas=2)
ind("pct_apartamento", "Domicílios do tipo apartamento", "habitacional", "%", "derivado", "IBGE_CENSO2022_BAIRRO",
    "V00049 / V00001 × 100", "Participação de apartamentos entre os DPPO (tipologia construtiva).", "—",
    lambda d: pct(d["V00049"], d["V00001"]), escalas=(B, M))

# ----------------------------------------------------------------------------- Urbana (entorno)
_ENT = "Base: V05000 (DPPO em setores selecionados para a pesquisa de entorno); inclui 'não declarado'."
ind("pct_iluminacao_publica", "Domicílios em face com iluminação pública", "urbana", "%", "derivado", "IBGE_CENSO2022_ENTORNO",
    "V05012 / V05000 × 100", "DPPO situados em face de quadra com iluminação pública.",
    "Iluminação pública NÃO mede acesso, continuidade ou qualidade do fornecimento residencial. " + _ENT,
    lambda d: pct(d["V05012"], d["V05000"]), escalas=(B, S, M), maior_pior=False)
ind("pct_via_pavimentada", "Domicílios em face com via pavimentada", "urbana", "%", "derivado", "IBGE_CENSO2022_ENTORNO",
    "V05006 / V05000 × 100", "DPPO em face com via pavimentada.", _ENT,
    lambda d: pct(d["V05006"], d["V05000"]), escalas=(B, S, M), maior_pior=False)
ind("pct_bueiro", "Domicílios em face com bueiro/boca de lobo", "urbana", "%", "derivado", "IBGE_CENSO2022_ENTORNO",
    "V05009 / V05000 × 100", "DPPO em face com bueiro (drenagem).", _ENT,
    lambda d: pct(d["V05009"], d["V05000"]), escalas=(B, S, M), maior_pior=False)
ind("pct_calcada", "Domicílios em face com calçada", "urbana", "%", "derivado", "IBGE_CENSO2022_ENTORNO",
    "V05021 / V05000 × 100", "DPPO em face com calçada.", _ENT,
    lambda d: pct(d["V05021"], d["V05000"]), escalas=(B, S, M), maior_pior=False)
ind("pct_ponto_onibus", "Domicílios em face com ponto de ônibus", "urbana", "%", "derivado", "IBGE_CENSO2022_ENTORNO",
    "V05015 / V05000 × 100", "DPPO em face com ponto de ônibus.", _ENT,
    lambda d: pct(d["V05015"], d["V05000"]), escalas=(B, S, M), maior_pior=False)
ind("pct_sem_arborizacao", "Domicílios em face sem árvores", "urbana", "%", "proxy", "IBGE_CENSO2022_ENTORNO",
    "V05030 / V05000 × 100", "Proxy de exposição ao calor urbano: DPPO em face de quadra sem nenhuma árvore.",
    "Não mede temperatura nem cobertura vegetal fora da face; " + _ENT,
    lambda d: pct(d["V05030"], d["V05000"]),
    justificativa="Ausência de arborização aumenta ilhas de calor e a necessidade de ventilação/refrigeração elétrica (desconforto térmico).",
    escalas=(B, S, M), maior_pior=True)

# Indicadores calculados fora deste módulo (EPE, IPEA, IEVS) são definidos em seus scripts,
# mas registrados aqui para o dicionário único.
EPE_IND = [
    dict(codigo="epe_consumo_residencial", nome="Consumo residencial de energia elétrica", dimensao="energetica", unidade="GWh/ano",
         classificacao="observado", fonte="EPE_ANUARIO", formula="Σ Consumo (MWh) mensal, Setor N1 = Residencial, UF = BA / 1.000",
         descricao="Consumo anual de energia elétrica da classe residencial (cativo + livre).",
         limitacoes="Escala estadual: NÃO pode ser atribuído a bairros.", casas=1),
    dict(codigo="epe_consumo_res_baixa_renda", nome="Consumo residencial baixa renda", dimensao="energetica", unidade="GWh/ano",
         classificacao="observado", fonte="EPE_ANUARIO", formula="Σ Consumo mensal, Residencial / Baixa Renda / 1.000",
         descricao="Consumo anual das unidades da subclasse Residencial Baixa Renda (Tarifa Social).",
         limitacoes="Escala estadual; depende de cadastro na Tarifa Social (CadÚnico).", casas=1),
    dict(codigo="epe_consumidores_residenciais", nome="Consumidores residenciais (dezembro)", dimensao="energetica", unidade="unidades consumidoras",
         classificacao="observado", fonte="EPE_ANUARIO", formula="Σ Consumidores em dezembro, Setor N1 = Residencial",
         descricao="Número de unidades consumidoras residenciais no mês de dezembro.",
         limitacoes="Unidade consumidora ≠ domicílio; escala estadual.", casas=0),
    dict(codigo="epe_consumidores_baixa_renda", nome="Consumidores residenciais baixa renda (dezembro)", dimensao="energetica",
         unidade="unidades consumidoras", classificacao="observado", fonte="EPE_ANUARIO",
         formula="Σ Consumidores em dezembro, Residencial / Baixa Renda", descricao="Unidades consumidoras com Tarifa Social em dezembro.",
         limitacoes="Escala estadual; adesão à Tarifa Social varia com cadastro e regras (ex.: inscrição automática desde 2022).", casas=0),
    dict(codigo="epe_pct_consumidores_baixa_renda", nome="Participação de consumidores baixa renda", dimensao="energetica", unidade="%",
         classificacao="derivado", fonte="EPE_ANUARIO", formula="consumidores baixa renda / consumidores residenciais × 100 (dezembro)",
         descricao="Proporção de unidades residenciais na Tarifa Social.", limitacoes="Escala estadual.", casas=1),
    dict(codigo="epe_consumo_medio_residencial", nome="Consumo médio residencial", dimensao="energetica", unidade="kWh/mês por consumidor",
         classificacao="derivado", fonte="EPE_ANUARIO", formula="Σ consumo anual (kWh) / Σ consumidores mensais (média mensal)",
         descricao="Consumo médio mensal por unidade consumidora residencial.", limitacoes="Escala estadual; média.", casas=1),
    dict(codigo="epe_consumo_medio_baixa_renda", nome="Consumo médio residencial baixa renda", dimensao="energetica",
         unidade="kWh/mês por consumidor", classificacao="derivado", fonte="EPE_ANUARIO",
         formula="Σ consumo anual baixa renda (kWh) / Σ consumidores baixa renda mensais",
         descricao="Consumo médio mensal por unidade consumidora na Tarifa Social.", limitacoes="Escala estadual; média.", casas=1),
    dict(codigo="epe_pct_res_ate_100kwh", nome="Consumidores residenciais com consumo até 100 kWh/mês", dimensao="energetica", unidade="%",
         classificacao="proxy", fonte="EPE_ANUARIO",
         formula="consumidores nas faixas 0-30 e 31-100 kWh / consumidores residenciais em baixa tensão × 100 (dezembro)",
         descricao="Proxy de consumo restrito: participação de unidades com consumo muito baixo.",
         justificativa="Consumo muito baixo pode indicar restrição econômica ao uso de energia (sub-consumo), mas também domicílios pequenos ou eficientes.",
         limitacoes="Escala estadual; inclui imóveis desocupados/sazonais; não identifica famílias.", casas=1),
]

IPEA_IND = [
    dict(codigo="ivs", nome="Índice de Vulnerabilidade Social (IVS)", dimensao="social", unidade="índice 0-1", classificacao="observado",
         fonte="IPEA_IVS", formula="Média aritmética de IVS Infraestrutura, IVS Capital Humano e IVS Renda e Trabalho (IPEA)",
         descricao="IVS publicado pelo IPEA (0 = baixa, 1 = alta vulnerabilidade).",
         limitacoes="Base Censo 2000/2010 (defasada); escala UDH ≠ bairro (UDH pode reunir partes de bairros).", casas=3),
    dict(codigo="ivs_infraestrutura", nome="IVS Infraestrutura Urbana", dimensao="urbana", unidade="índice 0-1", classificacao="observado",
         fonte="IPEA_IVS", formula="Subíndice publicado pelo IPEA", descricao="Saneamento, coleta de lixo e mobilidade.",
         limitacoes="Base 2000/2010; escala UDH.", casas=3),
    dict(codigo="ivs_capital_humano", nome="IVS Capital Humano", dimensao="social", unidade="índice 0-1", classificacao="observado",
         fonte="IPEA_IVS", formula="Subíndice publicado pelo IPEA", descricao="Saúde, educação e condições de crianças/jovens.",
         limitacoes="Base 2000/2010; escala UDH.", casas=3),
    dict(codigo="ivs_renda_trabalho", nome="IVS Renda e Trabalho", dimensao="economica", unidade="índice 0-1", classificacao="observado",
         fonte="IPEA_IVS", formula="Subíndice publicado pelo IPEA", descricao="Renda, desocupação, informalidade, dependência de idosos.",
         limitacoes="Base 2000/2010; escala UDH.", casas=3),
]

IEVS_IND = [
    dict(codigo="ievs", nome="IEVS exploratório (NÃO oficial)", dimensao="socioenergetica", unidade="índice 0-1", classificacao="proxy",
         fonte="IBGE_CENSO2022_BAIRRO",
         formula="(IEVS_renda + IEVS_habitação + IEVS_urbano) / 3; componentes = média de variáveis normalizadas min-max (winsorização p5-p95). Bairro: relativo a 163 bairros de Salvador (pop. ≥ 1.000); setor: relativo aos setores dos 2 bairros",
         descricao="Índice Exploratório de Vulnerabilidade Socioenergética construído pela equipe (0 = menor, 1 = maior vulnerabilidade relativa).",
         justificativa="Combina renda (capacidade de pagamento), habitação (adensamento/saneamento/precariedade) e entorno (calor/infraestrutura) como aproximação de riscos socioenergéticos.",
         limitacoes="NÃO é índice oficial nem medida validada de pobreza energética; resultado relativo ao conjunto comparado; pesos arbitrários (ver sensibilidade).", casas=3),
    dict(codigo="ievs_renda", nome="IEVS - componente renda", dimensao="socioenergetica", unidade="índice 0-1", classificacao="proxy",
         fonte="IBGE_CENSO2022_RENDA", formula="média de [1 - norm(renda média resp.), 1 - norm(renda mediana resp.)]",
         descricao="Componente renda do IEVS.", justificativa="Renda baixa limita a capacidade de pagar por energia.",
         limitacoes="Renda do responsável, não per capita.", casas=3),
    dict(codigo="ievs_habitacao", nome="IEVS - componente habitação", dimensao="socioenergetica", unidade="índice 0-1", classificacao="proxy",
         fonte="IBGE_CENSO2022_BAIRRO", formula="média de [norm(média de moradores), norm(100 - % esgoto adequado), norm(% pop. em FCU)] (setor: FCU = 100 se setor de favela/comunidade urbana)",
         descricao="Componente habitação do IEVS.", justificativa="Adensamento, precariedade sanitária e assentamentos informais (FCU) indicam moradias mais expostas a ligações irregulares, calor e riscos elétricos.",
         limitacoes="Não mede instalações elétricas.", casas=3),
    dict(codigo="ievs_urbano", nome="IEVS - componente entorno urbano", dimensao="socioenergetica", unidade="índice 0-1", classificacao="proxy",
         fonte="IBGE_CENSO2022_ENTORNO", formula="média de [norm(% sem árvores), norm(100 - % via pavimentada), norm(100 - % iluminação pública)]",
         descricao="Componente entorno urbano do IEVS.", justificativa="Calor urbano e infraestrutura precária elevam riscos e necessidades energéticas.",
         limitacoes="Iluminação pública não mede fornecimento residencial.", casas=3),
]
