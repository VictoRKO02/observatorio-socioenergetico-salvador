export const DIMENSOES = {
  demografica: 'Demográfica',
  economica: 'Econômica',
  social: 'Social',
  habitacional: 'Habitacional',
  urbana: 'Urbana',
  energetica: 'Energética',
  socioenergetica: 'Socioenergética',
}

export const CLASSIFICACOES = {
  observado: 'Dado observado',
  derivado: 'Indicador derivado',
  proxy: 'Proxy / estimativa',
}

export const CODIGO_BEIRU = '2927408018'
export const CODIGO_PERNAMBUES = '2927408117'
export const CODIGO_SALVADOR = '2927408'

// Paleta categórica validada (slots 1-3, válidos em "all-pairs" nos modos claro e escuro)
export const COR = {
  [CODIGO_BEIRU]: 'var(--series-1)',
  [CODIGO_PERNAMBUES]: 'var(--series-2)',
  [CODIGO_SALVADOR]: 'var(--series-3)',
}

export function nomeCurto(t) {
  if (!t) return ''
  if (t.codigo_ibge === CODIGO_BEIRU) return 'Beiru/Tancredo Neves'
  return t.nome
}

export function fmt(valor, casas = 1) {
  if (valor === null || valor === undefined || Number.isNaN(Number(valor))) return '—'
  return Number(valor).toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas })
}

export function fmtUnidade(valor, ind) {
  if (!ind) return fmt(valor)
  const casas = ind.casas_decimais ?? 1
  const u = ind.unidade
  if (u === '%') return `${fmt(valor, casas)}%`
  if (u.startsWith('R$')) return `R$ ${fmt(valor, 2)}`
  return `${fmt(valor, casas)} ${u}`
}

export function fmtCompacto(v) {
  return Number(v).toLocaleString('pt-BR', { notation: 'compact', maximumFractionDigits: 1 })
}
