-- =============================================================================
-- Observatório de Vulnerabilidade Socioenergética de Salvador - esquema PostgreSQL (Supabase)
-- Modelo da seção 8 do enunciado + campos de dimensão e de classificação.
-- Idempotente: pode ser executado de novo (DROP ... IF EXISTS).
-- =============================================================================

drop view if exists public.vw_ievs_sensibilidade cascade;
drop view if exists public.vw_comparativo_bairros cascade;
drop view if exists public.vw_energia_bahia cascade;
drop view if exists public.vw_observacoes cascade;
drop table if exists public.ievs_sensibilidade cascade;
drop table if exists public.observacoes cascade;
drop table if exists public.analises cascade;
drop table if exists public.indicadores cascade;
drop table if exists public.fontes cascade;
drop table if exists public.territorios cascade;

-- ----------------------------------------------------------------------------- territorios
create table public.territorios (
  id                 integer primary key,
  nome               text        not null,
  codigo_ibge        text,
  tipo               text        not null check (tipo in ('pais','estado','municipio','bairro','setor','udh')),
  territorio_pai_id  integer     references public.territorios(id) on delete restrict,
  area_km2           numeric,
  foco               boolean     not null default false,   -- bairro/setor de interesse do estudo
  em_fcu             boolean,                              -- setor em Favela/Comunidade Urbana (IBGE)
  geometria          jsonb,                                -- GeoJSON (WGS84) dos limites oficiais IBGE 2022, simplificado
  unique (tipo, codigo_ibge)
);
comment on table public.territorios is 'Hierarquia territorial: país > estado > município > bairro > setor; UDH (IPEA) ligada ao município, nunca equivalente a bairro.';

-- ----------------------------------------------------------------------------- fontes
create table public.fontes (
  id           integer primary key,
  codigo       text not null unique,
  instituicao  text not null check (instituicao in ('IBGE','IPEA','EPE')),
  titulo       text not null,
  url          text not null,
  escala       text,
  arquivos     text,
  data_acesso  date not null
);

-- ----------------------------------------------------------------------------- indicadores
create table public.indicadores (
  id              integer primary key,
  codigo          text not null unique,
  nome            text not null,
  descricao       text,
  unidade         text not null,
  metodologia     text not null,                -- fórmula / variável de origem
  dimensao        text not null check (dimensao in ('demografica','economica','social','habitacional','urbana','energetica','socioenergetica')),
  classificacao   text not null check (classificacao in ('observado','derivado','proxy')),
  justificativa   text,                         -- obrigatória para proxy
  limitacoes      text,
  fonte_id        integer not null references public.fontes(id),
  maior_pior      boolean,                      -- true: valor maior = mais vulnerável
  casas_decimais  smallint not null default 1,
  constraint proxy_exige_justificativa check (classificacao <> 'proxy' or coalesce(justificativa,'') <> '')
);

-- ----------------------------------------------------------------------------- observacoes
create table public.observacoes (
  id             bigint generated always as identity primary key,
  territorio_id  integer not null references public.territorios(id) on delete cascade,
  indicador_id   integer not null references public.indicadores(id) on delete cascade,
  fonte_id       integer not null references public.fontes(id),
  ano            smallint not null check (ano between 1990 and 2100),
  valor          numeric not null,
  nota           text,
  unique (territorio_id, indicador_id, fonte_id, ano)
);
create index idx_obs_territorio on public.observacoes (territorio_id);
create index idx_obs_indicador  on public.observacoes (indicador_id);
create index idx_obs_fonte      on public.observacoes (fonte_id);
create index idx_obs_ano        on public.observacoes (ano);
create index idx_terr_tipo      on public.territorios (tipo);
create index idx_terr_pai       on public.territorios (territorio_pai_id);
create index idx_ind_dimensao   on public.indicadores (dimensao);

-- Regra metodológica no próprio banco: dado da EPE (estadual) não pode ser gravado em bairro/setor.
create or replace function public.fn_bloqueia_epe_em_bairro() returns trigger language plpgsql as $$
begin
  if exists (select 1 from public.fontes f where f.id = new.fonte_id and f.instituicao = 'EPE')
     and exists (select 1 from public.territorios t where t.id = new.territorio_id and t.tipo in ('bairro','setor','udh')) then
    raise exception 'Dados da EPE são estaduais e não podem ser atribuídos a bairro/setor/UDH (territorio_id=%)', new.territorio_id;
  end if;
  return new;
end $$;
create trigger trg_bloqueia_epe_em_bairro before insert or update on public.observacoes
  for each row execute function public.fn_bloqueia_epe_em_bairro();

-- ----------------------------------------------------------------------------- analises
create table public.analises (
  id             integer primary key,
  titulo         text not null,
  descricao      text not null,                 -- texto (markdown) da análise/interpretação
  pergunta       smallint,                      -- nº da pergunta da seção 9 (1-8), quando aplicável
  dimensao       text,
  territorio_id  integer references public.territorios(id),
  data_criacao   timestamptz not null default now()
);

-- ----------------------------------------------------------------------------- IEVS: teste de sensibilidade
create table public.ievs_sensibilidade (
  id                         integer generated always as identity primary key,
  normalizacao               text not null,
  pesos                      text not null,
  territorio_id              integer not null references public.territorios(id),
  ievs                       numeric not null,
  ranking                    integer not null,
  n_bairros                  integer not null,
  percentil_vulnerabilidade  numeric
);

-- ----------------------------------------------------------------------------- views
create view public.vw_observacoes with (security_invoker = true) as
select o.id, o.ano, o.valor, o.nota,
       t.id as territorio_id, t.nome as territorio, t.tipo as territorio_tipo, t.codigo_ibge, t.foco, t.territorio_pai_id,
       i.id as indicador_id, i.codigo as indicador_codigo, i.nome as indicador, i.unidade, i.dimensao, i.classificacao,
       i.maior_pior, i.casas_decimais,
       f.id as fonte_id, f.codigo as fonte_codigo, f.instituicao, f.titulo as fonte_titulo, f.url as fonte_url
from public.observacoes o
join public.territorios t on t.id = o.territorio_id
join public.indicadores i on i.id = o.indicador_id
join public.fontes f      on f.id = o.fonte_id;

-- Comparativo dos dois bairros-foco + Salvador, com diferenças absolutas e percentuais
create view public.vw_comparativo_bairros with (security_invoker = true) as
with base as (
  select i.id as indicador_id, i.codigo, i.nome, i.unidade, i.dimensao, i.classificacao, i.maior_pior, i.casas_decimais, o.ano,
         max(o.valor) filter (where t.codigo_ibge = '2927408018' and t.tipo = 'bairro') as beiru_tancredo_neves,
         max(o.valor) filter (where t.codigo_ibge = '2927408117' and t.tipo = 'bairro') as pernambues,
         max(o.valor) filter (where t.tipo = 'municipio')                               as salvador,
         string_agg(distinct f.instituicao || ' - ' || f.titulo, ' | ')                 as fontes
  from public.observacoes o
  join public.territorios t on t.id = o.territorio_id
  join public.indicadores i on i.id = o.indicador_id
  join public.fontes f      on f.id = o.fonte_id
  where t.tipo in ('bairro','municipio') and (t.foco or t.tipo = 'municipio')
  group by 1,2,3,4,5,6,7,8,9
)
select *,
       beiru_tancredo_neves - pernambues as diferenca_absoluta,
       case when pernambues <> 0 then round(100 * (beiru_tancredo_neves - pernambues) / abs(pernambues), 2) end as diferenca_percentual
from base
where beiru_tancredo_neves is not null or pernambues is not null;

create view public.vw_energia_bahia with (security_invoker = true) as
select t.nome as territorio, t.tipo as territorio_tipo, o.ano, i.codigo as indicador_codigo, i.nome as indicador,
       i.unidade, i.classificacao, o.valor, f.titulo as fonte, f.url as fonte_url
from public.observacoes o
join public.territorios t on t.id = o.territorio_id
join public.indicadores i on i.id = o.indicador_id
join public.fontes f      on f.id = o.fonte_id
where i.dimensao = 'energetica' and t.tipo in ('estado','pais');

create view public.vw_ievs_sensibilidade with (security_invoker = true) as
select s.normalizacao, s.pesos, t.nome as bairro, s.ievs, s.ranking, s.n_bairros, s.percentil_vulnerabilidade
from public.ievs_sensibilidade s join public.territorios t on t.id = s.territorio_id;

-- ----------------------------------------------------------------------------- RLS: leitura pública, escrita só via service_role
alter table public.territorios        enable row level security;
alter table public.fontes             enable row level security;
alter table public.indicadores        enable row level security;
alter table public.observacoes        enable row level security;
alter table public.analises           enable row level security;
alter table public.ievs_sensibilidade enable row level security;

create policy leitura_publica on public.territorios        for select to anon, authenticated using (true);
create policy leitura_publica on public.fontes             for select to anon, authenticated using (true);
create policy leitura_publica on public.indicadores        for select to anon, authenticated using (true);
create policy leitura_publica on public.observacoes        for select to anon, authenticated using (true);
create policy leitura_publica on public.analises           for select to anon, authenticated using (true);
create policy leitura_publica on public.ievs_sensibilidade for select to anon, authenticated using (true);
-- Sem políticas de INSERT/UPDATE/DELETE: anon/authenticated não escrevem. O ETL usa service_role (ignora RLS).

revoke insert, update, delete, truncate on all tables in schema public from anon, authenticated;
grant select on all tables in schema public to anon, authenticated;
