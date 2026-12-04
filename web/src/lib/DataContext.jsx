import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import { getFontes, getIndicadores, getTerritorios } from './api'
import { configurado, modoLocal } from './supabase'
import { CODIGO_BEIRU, CODIGO_PERNAMBUES, CODIGO_SALVADOR } from './format'

const Ctx = createContext(null)
const ativo = configurado || modoLocal

export function DataProvider({ children }) {
  const [estado, setEstado] = useState({ carregando: ativo, erro: ativo ? null : 'config', dados: null })

  useEffect(() => {
    if (!ativo) return
    Promise.all([getIndicadores(), getFontes(), getTerritorios()])
      .then(([indicadores, fontes, territorios]) => setEstado({ carregando: false, erro: null, dados: { indicadores, fontes, territorios } }))
      .catch((e) => setEstado({ carregando: false, erro: e.message || String(e), dados: null }))
  }, [])

  const valor = useMemo(() => {
    if (!estado.dados) return estado
    const { indicadores, fontes, territorios } = estado.dados
    const indPorId = Object.fromEntries(indicadores.map((i) => [i.id, i]))
    const indPorCodigo = Object.fromEntries(indicadores.map((i) => [i.codigo, i]))
    const fontePorId = Object.fromEntries(fontes.map((f) => [f.id, f]))
    const terrPorId = Object.fromEntries(territorios.map((t) => [t.id, t]))
    const acha = (cod, tipo) => territorios.find((t) => t.codigo_ibge === cod && t.tipo === tipo)
    const foco = {
      beiru: acha(CODIGO_BEIRU, 'bairro'),
      pernambues: acha(CODIGO_PERNAMBUES, 'bairro'),
      salvador: acha(CODIGO_SALVADOR, 'municipio'),
      bahia: territorios.find((t) => t.tipo === 'estado'),
      brasil: territorios.find((t) => t.tipo === 'pais'),
    }
    return { ...estado, indicadores, fontes, territorios, indPorId, indPorCodigo, fontePorId, terrPorId, foco }
  }, [estado])

  return <Ctx.Provider value={valor}>{children}</Ctx.Provider>
}

export const useDados = () => useContext(Ctx)
