-- =============================================================================
-- Consultas SQL de exemplo: filtros por bairro, ano, fonte e dimensão
-- (execute no SQL Editor do Supabase; todas são somente leitura)
-- =============================================================================

-- 1) FILTRO POR BAIRRO: todos os indicadores de Beiru / Tancredo Neves, com fonte e ano
select indicador, valor, unidade, dimensao, classificacao, ano, instituicao, fonte_titulo
from vw_observacoes
where territorio_tipo = 'bairro' and codigo_ibge = '2927408018'
order by dimensao, indicador;

-- 2) FILTRO POR ANO + FONTE: série da EPE (Bahia) entre 2018 e 2025
select ano, indicador, valor, unidade
from vw_observacoes
where fonte_codigo = 'EPE_ANUARIO' and territorio = 'Bahia' and ano between 2018 and 2025
order by indicador, ano;

-- 3) FILTRO POR DIMENSÃO: indicadores habitacionais dos dois bairros e de Salvador (comparativo)
select nome, unidade, classificacao, beiru_tancredo_neves, pernambues, salvador,
       diferenca_absoluta, diferenca_percentual
from vw_comparativo_bairros
where dimensao = 'habitacional'
order by nome;

-- 4) FILTRO POR FONTE (instituição): quantas observações cada fonte tem, por tipo de território
select instituicao, territorio_tipo, count(*) as observacoes, min(ano) as ano_ini, max(ano) as ano_fim
from vw_observacoes
group by 1, 2
order by 1, 2;

-- 5) RANKING: posição dos bairros-foco entre os bairros de Salvador na renda média do responsável
select territorio, valor as renda_media,
       rank() over (order by valor asc) as posicao_da_menor_renda,
       count(*) over () as total_bairros
from vw_observacoes
where territorio_tipo = 'bairro' and indicador_codigo = 'renda_media_responsavel'
order by valor asc;

-- 6) SETORES CENSITÁRIOS: distribuição da renda média do responsável por bairro-foco
select p.nome as bairro, count(*) as setores,
       round(min(o.valor), 0) as minimo, round(percentile_cont(0.5) within group (order by o.valor)::numeric, 0) as mediana,
       round(max(o.valor), 0) as maximo
from observacoes o
join territorios s on s.id = o.territorio_id and s.tipo = 'setor'
join territorios p on p.id = s.territorio_pai_id
join indicadores i on i.id = o.indicador_id and i.codigo = 'renda_media_responsavel'
group by p.nome;

-- 7) Setores em Favelas e Comunidades Urbanas vs. demais: esgotamento adequado médio
select p.nome as bairro, s.em_fcu, count(*) as setores, round(avg(o.valor), 1) as pct_esgoto_adequado_medio
from observacoes o
join territorios s on s.id = o.territorio_id and s.tipo = 'setor'
join territorios p on p.id = s.territorio_pai_id
join indicadores i on i.id = o.indicador_id and i.codigo = 'pct_esgoto_adequado'
group by 1, 2 order by 1, 2;

-- 8) IEVS exploratório (NÃO oficial): os 10 bairros mais vulneráveis e a posição dos bairros-foco
(select territorio, round(valor, 3) as ievs, foco from vw_observacoes
 where territorio_tipo = 'bairro' and indicador_codigo = 'ievs' order by valor desc limit 10)
union all
(select territorio, round(valor, 3), foco from vw_observacoes
 where territorio_tipo = 'bairro' and indicador_codigo = 'ievs' and foco);

-- 9) Sensibilidade do IEVS: faixa de ranking por bairro-foco
select bairro, min(ranking) as melhor_posicao, max(ranking) as pior_posicao, max(n_bairros) as n
from vw_ievs_sensibilidade group by bairro;

-- 10) Classificação metodológica: indicadores por dimensão e classificação
select dimensao, classificacao, count(*) as indicadores, string_agg(nome, '; ' order by nome) as lista
from indicadores group by 1, 2 order by 1, 2;

-- 11) Garantia de escala: deve retornar ZERO linhas (EPE nunca associada a bairro/setor)
select o.* from observacoes o
join fontes f on f.id = o.fonte_id and f.instituicao = 'EPE'
join territorios t on t.id = o.territorio_id and t.tipo in ('bairro','setor','udh');
