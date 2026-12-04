# Roteiro de demonstração (cerca de 12 minutos)

**Objetivo:** demonstrar o ciclo do critério de sucesso (seção 12 do enunciado):
**dados oficiais → ETL → PostgreSQL/Supabase → dashboard → GitHub → Vercel → análise territorial**.

**Abas para deixar abertas antes de começar:**
1. A apresentação: `docs/apresentacao/index.html`.
2. O painel: <https://observatorio-socioenergetico-salvad.vercel.app>.
3. O repositório no GitHub.
4. O SQL Editor do Supabase.
5. Um terminal na pasta do projeto.

| Tempo | Quem | O que mostrar | O que falar |
|---|---|---|---|
| 0:00–2:00 | Integrante 1 | Slides 1 a 4 | O desafio, as 3 fontes e suas escalas, a arquitetura e a equivalência Beiru = Tancredo Neves (código 2927408018). |
| 2:00–3:30 | Integrante 2 | Terminal: `python etl/run_all.py`, depois `data/processed/manifesto_downloads.csv` e `docs/relatorio_qualidade.md` | Download com SHA-256. O IVS vem da API pública do IPEA. Sigilo "X" vira nulo, sem imputação. Códigos validados. A soma dos setores confere com o bairro. O ETL falha se um dado da EPE for ligado a um bairro. |
| 3:30–5:00 | Integrante 3 | Supabase: tabelas e as consultas de `supabase/consultas_exemplo.sql` (por bairro, ano, fonte e dimensão) | Modelo `territorios`, `fontes`, `indicadores`, `observacoes` e `analises`, com dimensão e classificação. RLS somente leitura. Rodar `python etl/08_carga_supabase.py --verificar` para mostrar que a escrita com a anon key é bloqueada (401). |
| 5:00–6:30 | Integrante 4 | Painel, tela **Visão geral**: trocar o bairro e o filtro de dimensão | Os números vêm do Supabase (mostrar a aba *Network* do navegador, chamando `supabase.co/rest`). Cada indicador traz fonte, ano e classificação. Mostrar o IEVS e o aviso de que ele não é oficial. |
| 6:30–8:00 | Integrante 4 | Tela **Comparativo**: barras por dimensão, tabela de diferenças, ranking e IVS por UDH | A diferença é *Beiru − Pernambués* em p.p. A mediana de renda é igual (1 SM), mas a arborização difere 9,3 p.p. UDH não é bairro. |
| 8:00–9:30 | Integrante 5 | Tela **Mapa**: setores × bairros; indicadores de iluminação, renda e IEVS; destaque de FCU | Limites oficiais do IBGE 2022 sobre o OpenStreetMap. A desigualdade é intrabairro: há setores com 0–13% de iluminação. |
| 9:30–10:30 | Integrante 5 | Tela **Análise energética** | A série da Bahia de 2011 a 2025 fica visualmente separada dos dados locais. O consumo médio é de 109 kWh/mês e 33% dos consumidores estão na baixa renda. |
| 10:30–11:00 | Integrante 1 | Tela **Metodologia e fontes** | Dicionário com fórmulas, escalas, arquivos, limitações e as análises da tabela `analises`. |
| 11:00–12:00 | Integrante 2 | GitHub: branches, PRs e issues; Vercel: o deploy automático pelo commit; slides 9 e 10 | Fluxo `feature/*` → `develop` → `main`, com deploy automático. Terminar com as conclusões e limitações. |

## Teste de atualização por commit (Vercel)

Para mostrar ao vivo, se houver tempo:
1. Editar um texto em `web/src` numa branch `feature/demo`.
2. Abrir um PR para a `develop` e depois da `develop` para a `main`.
3. A Vercel publica sozinha. Mostrar o *deployment* novo no painel da Vercel ou com `npx vercel ls`.

## Plano B (sem internet)

- Rodar `cd web && npm run dev` sem o `.env.local`. O modo local lê os JSON do ETL (`data/processed/db/`). Avisar a banca que, em produção, o painel lê do Supabase.
- A apresentação é um HTML autônomo e funciona offline.
