import { useEffect, useMemo, useState } from 'react'
import { GeoJSON, MapContainer, TileLayer } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'
import { getGeometrias, getObservacoesPorTipo } from '../lib/api'
import { useDados } from '../lib/DataContext'
import { BarraFiltros, Filtro } from '../components/Filtros'
import { ChartCard, Fonte } from '../components/Cartoes'
import { Carregando } from '../components/Layout'
import { CODIGO_BEIRU, fmt, fmtUnidade } from '../lib/format'

// Rampa sequencial azul (1 matiz, claro -> escuro), 5 classes por quantis
const RAMPA = ['#cce3fd', '#84b9f3', '#338ced', '#1b64be', '#0e3d7e']
const SEM_DADO = '#bdbdbd'

function quantis(valores, n = 5) {
  const v = [...valores].sort((a, b) => a - b)
  if (!v.length) return []
  const cortes = []
  for (let i = 1; i < n; i++) cortes.push(v[Math.floor((i / n) * (v.length - 1))])
  return [...new Set(cortes)]
}
const classe = (x, cortes) => cortes.filter((c) => x > c).length

export default function Mapa() {
  const { indicadores, indPorCodigo, territorios, fontePorId } = useDados()
  const [camada, setCamada] = useState('setor')
  const [indCod, setIndCod] = useState('renda_media_responsavel')
  const [geo, setGeo] = useState({})
  const [obs, setObs] = useState(null)
  const [fcu, setFcu] = useState('sim')

  useEffect(() => {
    if (!geo.bairro) getGeometrias('bairro').then((g) => setGeo((s) => ({ ...s, bairro: g })))
    if (!geo.setor) getGeometrias('setor').then((g) => setGeo((s) => ({ ...s, setor: g })))
  }, [geo.bairro, geo.setor])

  const disponiveis = useMemo(() => {
    const cods = camada === 'setor'
      ? ['populacao', 'densidade_demografica', 'renda_media_responsavel', 'renda_mediana_responsavel', 'pct_60_mais', 'pct_0_14', 'media_moradores',
        'pct_esgoto_adequado', 'pct_lixo_coletado', 'pct_iluminacao_publica', 'pct_via_pavimentada', 'pct_bueiro', 'pct_calcada', 'pct_sem_arborizacao', 'ievs', 'ievs_renda', 'ievs_habitacao', 'ievs_urbano']
      : indicadores.filter((i) => !['energetica'].includes(i.dimensao) && !i.codigo.startsWith('ivs')).map((i) => i.codigo)
    return cods.filter((c) => indPorCodigo[c])
  }, [camada, indicadores, indPorCodigo])

  useEffect(() => {
    if (!disponiveis.includes(indCod)) setIndCod(disponiveis.includes('renda_media_responsavel') ? 'renda_media_responsavel' : disponiveis[0])
  }, [disponiveis, indCod])

  useEffect(() => {
    setObs(null)
    getObservacoesPorTipo(indPorCodigo[indCod].id, camada, territorios).then(setObs)
  }, [indCod, camada, indPorCodigo, territorios])

  const ind = indPorCodigo[indCod]
  const valores = useMemo(() => Object.fromEntries((obs || []).map((o) => [o.territorio_id, o.valor])), [obs])
  const cortes = useMemo(() => quantis(Object.values(valores)), [valores])
  const feats = (lista, filtro = () => true) => ({
    type: 'FeatureCollection',
    features: (lista || []).filter((t) => t.geometria && filtro(t)).map((t) => ({ type: 'Feature', geometry: t.geometria, properties: t })),
  })
  const camadaDados = feats(geo[camada])
  const limitesFoco = feats(geo.bairro, (t) => t.foco)
  const setoresFcu = feats(geo.setor, (t) => t.em_fcu)

  const estilo = (f) => {
    const v = valores[f.properties.id]
    const cor = v == null ? SEM_DADO : RAMPA[classe(v, cortes)]
    return { fillColor: cor, fillOpacity: 0.78, color: '#ffffff', weight: camada === 'setor' ? 1 : 0.8 }
  }
  const tooltip = (f, layer) => {
    const t = f.properties
    const v = valores[t.id]
    layer.bindTooltip(`<strong>${t.nome}</strong><br/>${ind.nome}: ${v == null ? 'sem dado' : fmtUnidade(v, ind)}${t.em_fcu ? '<br/><em>Setor em Favela/Comunidade Urbana (IBGE)</em>' : ''}`, { sticky: true })
    layer.on({ mouseover: () => layer.setStyle({ weight: 3, color: '#191919' }), mouseout: () => layer.setStyle({ weight: camada === 'setor' ? 1 : 0.8, color: '#ffffff' }) })
  }
  const limites = [0, ...cortes]
  const centro = camada === 'setor' ? [-12.958, -38.455] : [-12.94, -38.45]
  const zoom = camada === 'setor' ? 14 : 12

  const vals = Object.values(valores)
  const n = vals.length
  const ausentes = (camada === 'setor' ? (geo.setor || []).length : (geo.bairro || []).length) - n
  const ordenados = [...vals].sort((a, b) => a - b)
  const med = n ? ordenados[Math.floor(n / 2)] : null

  const interpretacao = () => {
    if (!obs || !n) return null
    if (camada === 'setor') {
      const porBairro = (cod) => {
        const pai = territorios.find((t) => t.codigo_ibge === cod && t.tipo === 'bairro')
        const vs = (geo.setor || []).filter((s) => s.territorio_pai_id === pai?.id).map((s) => valores[s.id]).filter((x) => x != null).sort((a, b) => a - b)
        return vs.length ? { med: vs[Math.floor(vs.length / 2)], min: vs[0], max: vs[vs.length - 1] } : null
      }
      const b = porBairro(CODIGO_BEIRU)
      const p = porBairro('2927408117')
      return <>Dentro dos bairros há heterogeneidade que a média esconde. Em Beiru/Tancredo Neves, a mediana dos setores é {fmtUnidade(b?.med, ind)}{' '}
        (de {fmtUnidade(b?.min, ind)} a {fmtUnidade(b?.max, ind)}). Em Pernambués, é {fmtUnidade(p?.med, ind)} (de {fmtUnidade(p?.min, ind)} a {fmtUnidade(p?.max, ind)}).
        Os setores em Favela/Comunidade Urbana (contorno tracejado) concentram os valores mais vulneráveis. Isso aponta onde priorizar ações, mas não identifica famílias.</>
    }
    return <>Mapa de {n} bairros de Salvador. A mediana entre os bairros é {fmtUnidade(med, ind)}. Os dois bairros-foco aparecem com contorno escuro.
      As classes são quintis: cada cor reúne cerca de 20% dos bairros. Bairros pouco populosos podem ter valores extremos.</>
  }

  return (
    <>
      <div className="titulo-pagina">
        <h1>Mapa de vulnerabilidade</h1>
        <p>Limites oficiais do IBGE (malha 2022) sobre o OpenStreetMap. A camada temática pode ser por <strong>setor censitário</strong> (dentro dos dois bairros) ou por <strong>bairro</strong> (todo o município).</p>
      </div>
      <BarraFiltros>
        <Filtro id="f-camada" rotulo="Camada" valor={camada} onChange={setCamada}
          opcoes={[['setor', 'Setores censitários dos bairros-foco'], ['bairro', 'Bairros de Salvador']]} />
        <Filtro id="f-ind-mapa" rotulo="Indicador" valor={indCod} onChange={setIndCod} opcoes={disponiveis.map((c) => [c, indPorCodigo[c].nome])} />
        <Filtro id="f-fcu" rotulo="Destacar FCU" valor={fcu} onChange={setFcu} opcoes={[['sim', 'Sim'], ['nao', 'Não']]} />
      </BarraFiltros>
      <ChartCard id="v-mapa" titulo={`${ind.nome} (${ind.unidade})`}
        subtitulo={`${camada === 'setor' ? 'Setores censitários de Beiru/Tancredo Neves e Pernambués' : 'Bairros de Salvador'} · quintis · ${n} territórios com dado${ausentes > 0 ? `, ${ausentes} sem dado (cinza)` : ''}`}
        interpretacao={interpretacao()}
        rodape={<Fonte fonte={fontePorId[ind.fonte_id]} ano={2022} classificacao={ind.classificacao} escala={camada === 'setor' ? 'setor censitário' : 'bairro'} />}>
        {!geo[camada] || !obs ? <Carregando texto="Carregando limites e dados…" /> : (
          <div className="mapa-wrap">
            <MapContainer key={camada} center={centro} zoom={zoom} scrollWheelZoom className="mapa">
              <TileLayer attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
              <GeoJSON key={`${camada}-${indCod}-${n}`} data={camadaDados} style={estilo} onEachFeature={tooltip} />
              {fcu === 'sim' && geo.setor ? <GeoJSON key={`fcu-${camada}`} data={setoresFcu} style={{ fill: false, color: '#191919', weight: 1.2, dashArray: '3 3' }} interactive={false} /> : null}
              {geo.bairro ? <GeoJSON key="limites" data={limitesFoco} style={{ fill: false, color: '#191919', weight: 3 }} interactive={false} /> : null}
            </MapContainer>
            <div className="legenda-mapa" aria-label="Legenda">
              <strong>{ind.unidade}</strong>
              {RAMPA.slice(0, limites.length).map((cor, i) => (
                <div key={cor}><i style={{ background: cor }} />{i === 0 ? `≤ ${fmt(cortes[0], ind.casas_decimais)}` : i === limites.length - 1 ? `> ${fmt(cortes[i - 1], ind.casas_decimais)}` : `${fmt(cortes[i - 1], ind.casas_decimais)} – ${fmt(cortes[i], ind.casas_decimais)}`}</div>
              ))}
              <div><i style={{ background: SEM_DADO }} />sem dado</div>
              <div><i className="contorno" />limite dos bairros-foco</div>
              {fcu === 'sim' ? <div><i className="contorno tracejado" />setor em FCU</div> : null}
            </div>
          </div>
        )}
      </ChartCard>
    </>
  )
}
