// Reproduz, sobre os JSON do ETL (data/processed/db), as mesmas consultas e views do Supabase.
// Usado apenas em `npm run dev` quando não há .env.local. Ver supabase/schema.sql para as views.
const cache = {}
const tabela = (nome) => (cache[nome] ??= fetch(`/__dados_locais/${nome}.json`).then((r) => {
  if (!r.ok) throw new Error(`Rode o ETL antes: data/processed/db/${nome}.json não encontrado`)
  return r.json()
}))
const semGeo = ({ geometria, ...t }) => t // eslint-disable-line no-unused-vars
const porId = (lista) => Object.fromEntries(lista.map((x) => [x.id, x]))

export const local = {
  indicadores: () => tabela('indicadores'),
  fontes: () => tabela('fontes'),
  territorios: async () => (await tabela('territorios')).map(semGeo),
  geometrias: async (tipo) => (await tabela('territorios')).filter((t) => t.tipo === tipo),
  observacoes: async ({ territorioIds, indicadorIds, anos } = {}) => {
    const s = (a) => (a?.length ? new Set(a) : null)
    const [ts, is, as] = [s(territorioIds), s(indicadorIds), s(anos)]
    return (await tabela('observacoes')).filter((o) => (!ts || ts.has(o.territorio_id)) && (!is || is.has(o.indicador_id)) && (!as || as.has(o.ano)))
  },
  analises: () => tabela('analises'),
  sensibilidade: async () => {
    const [s, t] = await Promise.all([tabela('ievs_sensibilidade'), tabela('territorios')])
    const tp = porId(t)
    return s.map((x) => ({ normalizacao: x.normalizacao, pesos: x.pesos, bairro: tp[x.territorio_id].nome, ievs: x.ievs, ranking: x.ranking,
      n_bairros: x.n_bairros, percentil_vulnerabilidade: x.percentil_vulnerabilidade }))
      .sort((a, b) => a.normalizacao.localeCompare(b.normalizacao) || a.pesos.localeCompare(b.pesos))
  },
  energia: async () => {
    const [o, t, i, f] = await Promise.all(['observacoes', 'territorios', 'indicadores', 'fontes'].map(tabela))
    const [tp, ip, fp] = [porId(t), porId(i), porId(f)]
    return o.filter((x) => ip[x.indicador_id].dimensao === 'energetica' && ['estado', 'pais'].includes(tp[x.territorio_id].tipo))
      .map((x) => ({ territorio: tp[x.territorio_id].nome, territorio_tipo: tp[x.territorio_id].tipo, ano: x.ano, indicador_codigo: ip[x.indicador_id].codigo,
        indicador: ip[x.indicador_id].nome, unidade: ip[x.indicador_id].unidade, classificacao: ip[x.indicador_id].classificacao, valor: x.valor,
        fonte: fp[x.fonte_id].titulo, fonte_url: fp[x.fonte_id].url }))
      .sort((a, b) => a.ano - b.ano)
  },
  comparativo: async () => {
    const [o, t, i, f] = await Promise.all(['observacoes', 'territorios', 'indicadores', 'fontes'].map(tabela))
    const [tp, ip, fp] = [porId(t), porId(i), porId(f)]
    const grupos = new Map()
    for (const x of o) {
      const tr = tp[x.territorio_id]
      if (!(tr.tipo === 'municipio' || (tr.tipo === 'bairro' && tr.foco))) continue
      const k = `${x.indicador_id}|${x.ano}`
      const ind = ip[x.indicador_id]
      const g = grupos.get(k) ?? { indicador_id: ind.id, codigo: ind.codigo, nome: ind.nome, unidade: ind.unidade, dimensao: ind.dimensao,
        classificacao: ind.classificacao, maior_pior: ind.maior_pior, casas_decimais: ind.casas_decimais, ano: x.ano,
        beiru_tancredo_neves: null, pernambues: null, salvador: null, _f: new Set() }
      if (tr.tipo === 'municipio') g.salvador = x.valor
      else if (tr.codigo_ibge === '2927408018') g.beiru_tancredo_neves = x.valor
      else if (tr.codigo_ibge === '2927408117') g.pernambues = x.valor
      g._f.add(`${fp[x.fonte_id].instituicao} - ${fp[x.fonte_id].titulo}`)
      grupos.set(k, g)
    }
    return [...grupos.values()]
      .filter((g) => g.beiru_tancredo_neves != null || g.pernambues != null)
      .map(({ _f, ...g }) => {
        const b = g.beiru_tancredo_neves
        const p = g.pernambues
        return { ...g, fontes: [..._f].sort().join(' | '), diferenca_absoluta: b != null && p != null ? b - p : null,
          diferenca_percentual: b != null && p ? Math.round((10000 * (b - p)) / Math.abs(p)) / 100 : null }
      })
      .sort((a, b) => a.dimensao.localeCompare(b.dimensao) || a.nome.localeCompare(b.nome))
  },
}
