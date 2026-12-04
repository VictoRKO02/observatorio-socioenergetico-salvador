import { modoLocal, supabase } from './supabase'
import { local } from './localApi'

const PAGINA = 1000 // limite padrão de linhas por requisição do PostgREST

/** Busca todas as linhas paginando com .range(); `montar` recebe o query builder base. */
async function buscarTudo(montar) {
  let todas = []
  for (let de = 0; ; de += PAGINA) {
    const { data, error } = await montar().range(de, de + PAGINA - 1)
    if (error) throw error
    todas = todas.concat(data)
    if (data.length < PAGINA) return todas
  }
}

export const getIndicadores = () => modoLocal ? local.indicadores() :
  buscarTudo(() => supabase.from('indicadores').select('*').order('id'))

export const getFontes = () => modoLocal ? local.fontes() : buscarTudo(() => supabase.from('fontes').select('*').order('id'))

export const getTerritorios = () => modoLocal ? local.territorios() :
  buscarTudo(() =>
    supabase
      .from('territorios')
      .select('id,nome,codigo_ibge,tipo,territorio_pai_id,area_km2,foco,em_fcu')
      .order('id'),
  )

export const getGeometrias = (tipo) => modoLocal ? local.geometrias(tipo) :
  buscarTudo(() =>
    supabase.from('territorios').select('id,nome,codigo_ibge,tipo,territorio_pai_id,foco,em_fcu,geometria').eq('tipo', tipo).order('id'),
  )

/** Observações filtradas por território, indicador e ano (qualquer filtro pode ser omitido). */
export const getObservacoes = ({ territorioIds, indicadorIds, anos } = {}) => modoLocal ? local.observacoes({ territorioIds, indicadorIds, anos }) :
  buscarTudo(() => {
    let q = supabase.from('observacoes').select('territorio_id,indicador_id,fonte_id,ano,valor,nota').order('id')
    if (territorioIds?.length) q = q.in('territorio_id', territorioIds)
    if (indicadorIds?.length) q = q.in('indicador_id', indicadorIds)
    if (anos?.length) q = q.in('ano', anos)
    return q
  })

/** Observações de um indicador para todos os territórios de um tipo (ex.: todos os bairros). */
export const getObservacoesPorTipo = async (indicadorId, tipo, territorios) => {
  const ids = territorios.filter((t) => t.tipo === tipo).map((t) => t.id)
  const linhas = modoLocal ? await local.observacoes({ indicadorIds: [indicadorId] }) : await buscarTudo(() =>
    supabase.from('observacoes').select('territorio_id,indicador_id,fonte_id,ano,valor').eq('indicador_id', indicadorId).order('id'),
  )
  const set = new Set(ids)
  return linhas.filter((l) => set.has(l.territorio_id))
}

export const getComparativo = () => modoLocal ? local.comparativo() :
  buscarTudo(() => supabase.from('vw_comparativo_bairros').select('*').order('dimensao').order('nome'))

export const getEnergia = () => modoLocal ? local.energia() :
  buscarTudo(() => supabase.from('vw_energia_bahia').select('*').order('ano'))

export const getAnalises = () => modoLocal ? local.analises() : buscarTudo(() => supabase.from('analises').select('*').order('id'))

export const getSensibilidade = () => modoLocal ? local.sensibilidade() :
  buscarTudo(() => supabase.from('vw_ievs_sensibilidade').select('*').order('normalizacao').order('pesos'))
