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
