import { useEffect, useMemo, useState } from 'react'
import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { getObservacoes, getSensibilidade } from '../lib/api'
import { useDados } from '../lib/DataContext'
import { BarraFiltros, Filtro, FiltroDimensao } from '../components/Filtros'
import { ChartCard, Fonte, KpiCard } from '../components/Cartoes'
import { Carregando } from '../components/Layout'
import { CODIGO_BEIRU, DIMENSOES, fmt, nomeCurto } from '../lib/format'

const DESTAQUES = [
  'populacao', 'domicilios_ocupados', 'densidade_demografica', 'renda_media_responsavel',
  'renda_mediana_responsavel', 'pct_esgoto_adequado', 'pct_lixo_coletado', 'pct_iluminacao_publica',
]
const INFRA = ['pct_agua_rede', 'pct_esgoto_adequado', 'pct_lixo_coletado', 'pct_iluminacao_publica', 'pct_via_pavimentada', 'pct_bueiro', 'pct_calcada']
const IEVS = [['ievs_renda', 'Renda'], ['ievs_habitacao', 'Habitação'], ['ievs_urbano', 'Entorno urbano'], ['ievs', 'IEVS']]

export default function VisaoGeral() {
  const { foco, indicadores, indPorId, indPorCodigo, fontePorId } = useDados()
  const [bairro, setBairro] = useState(String(foco.beiru.id))
  const [dim, setDim] = useState('todas')
  const [ano, setAno] = useState('todos')
  const [obs, setObs] = useState(null)
  const [sens, setSens] = useState([])

  useEffect(() => {
    getObservacoes({ territorioIds: [foco.beiru.id, foco.pernambues.id, foco.salvador.id] }).then(setObs)
    getSensibilidade().then(setSens).catch(() => setSens([]))
  }, [foco])

  const anos = useMemo(() => (obs ? [...new Set(obs.filter((o) => o.territorio_id === Number(bairro)).map((o) => o.ano))].sort() : []), [obs, bairro])
  const ok = (o) => ano === 'todos' || o.ano === Number(ano)
  const valor = (terrId, codigo) => {
    const ind = indPorCodigo[codigo]
    return obs?.find((o) => o.territorio_id === terrId && o.indicador_id === ind?.id && ok(o))
  }

  if (!obs) return <Carregando />
  const terrSel = Number(bairro)
  const outro = terrSel === foco.beiru.id ? foco.pernambues : foco.beiru
  const tSel = terrSel === foco.beiru.id ? foco.beiru : foco.pernambues
  const dimsDisponiveis = [...new Set(obs.filter((o) => o.territorio_id === terrSel).map((o) => indPorId[o.indicador_id].dimensao))]

  const lista = (dim === 'todas' ? DESTAQUES.map((c) => indPorCodigo[c]) : indicadores.filter((i) => i.dimensao === dim))
    .filter((i) => i && valor(terrSel, i.codigo))

  const dadosInfra = INFRA.map((c) => ({
    nome: indPorCodigo[c].nome.replace('Domicílios ', '').replace('com ', '').replace('em face ', ''),
    bairro: valor(terrSel, c)?.valor,
    salvador: valor(foco.salvador.id, c)?.valor,
  }))
  const piorInfra = [...dadosInfra].sort((a, b) => a.bairro - b.bairro)[0]
  const dadosIevs = IEVS.map(([c, r]) => ({ nome: r, beiru: valor(foco.beiru.id, c)?.valor, pernambues: valor(foco.pernambues.id, c)?.valor }))
  const faixa = (nome) => {
    const s = sens.filter((x) => x.bairro === nome)
    return s.length ? [Math.min(...s.map((x) => x.ranking)), Math.max(...s.map((x) => x.ranking)), s[0].n_bairros] : null
  }
  const fb = faixa(foco.beiru.nome)
  const fp = faixa(foco.pernambues.nome)
  const base = (nome) => sens.find((x) => x.bairro === nome && x.normalizacao === 'min-max' && x.pesos.startsWith('iguais'))

  return (
    <>
      <div className="titulo-pagina">
        <h1>Visão geral</h1>
        <p>População, domicílios, rendimento e infraestrutura do bairro selecionado, com Salvador como referência. Cada número traz a fonte, o ano e a classificação metodológica.</p>
      </div>
      <BarraFiltros>
        <Filtro id="f-bairro" rotulo="Bairro" valor={bairro} onChange={setBairro}
          opcoes={[[String(foco.beiru.id), 'Beiru / Tancredo Neves'], [String(foco.pernambues.id), 'Pernambués']]} />
        <FiltroDimensao valor={dim} onChange={setDim} dimensoes={Object.keys(DIMENSOES).filter((d) => dimsDisponiveis.includes(d))} />
        <Filtro id="f-ano" rotulo="Ano" valor={ano} onChange={setAno} opcoes={[['todos', 'Todos'], ...anos.map((a) => [String(a), String(a)])]} />
      </BarraFiltros>
      {tSel.codigo_ibge === CODIGO_BEIRU ? (
        <p className="nota">Beiru e Tancredo Neves formam <strong>um único bairro</strong> na malha oficial do IBGE 2022 (código 2927408018), com nome composto.</p>
      ) : null}

      <div className="grade-kpi">
        {lista.map((ind) => (
          <KpiCard key={ind.id} ind={ind} obs={valor(terrSel, ind.codigo)} fonte={fontePorId[valor(terrSel, ind.codigo).fonte_id]}
            referencia={valor(foco.salvador.id, ind.codigo)} refRotulo="Salvador" />
        ))}
        {!lista.length ? <p className="nota">Nenhum indicador para esse filtro.</p> : null}
      </div>

      <div className="grade-2">
        <ChartCard id="v-infra" titulo={`Infraestrutura domiciliar e do entorno: ${nomeCurto(tSel)} × Salvador`}
          subtitulo="% de domicílios particulares permanentes ocupados · Censo 2022"
          interpretacao={<>A cobertura de água, esgoto, lixo, iluminação e pavimentação é praticamente universal (acima de 95%) em {nomeCurto(tSel)}. As carências aparecem
            no entorno: o pior item é <strong>{piorInfra.nome.toLowerCase()}</strong> ({fmt(piorInfra.bairro)}% contra {fmt(piorInfra.salvador)}% em Salvador).
            Iluminação pública mede a rua, não o fornecimento de energia ao domicílio.</>}
          rodape={<Fonte fonte={fontePorId[indPorCodigo.pct_iluminacao_publica.fonte_id]} ano={2022} classificacao="derivado" escala="bairro e município" />}>
          <ResponsiveContainer width="100%" height={320}>
            <BarChart data={dadosInfra} layout="vertical" margin={{ left: 10, right: 20 }} barGap={2}>
              <CartesianGrid horizontal={false} stroke="var(--grade)" />
              <XAxis type="number" domain={[0, 100]} tickFormatter={(v) => `${v}%`} stroke="var(--texto-2)" />
              <YAxis type="category" dataKey="nome" width={150} tick={{ fontSize: 12 }} stroke="var(--texto-2)" />
              <Tooltip formatter={(v) => `${fmt(v)}%`} />
              <Legend />
              <Bar dataKey="bairro" name={nomeCurto(tSel)} fill={tSel.id === foco.beiru.id ? 'var(--series-1)' : 'var(--series-2)'} radius={[0, 4, 4, 0]} />
              <Bar dataKey="salvador" name="Salvador" fill="var(--series-3)" radius={[0, 4, 4, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>

        <ChartCard id="v-ievs" titulo="IEVS exploratório (não oficial): componentes"
          subtitulo="0 = menor e 1 = maior vulnerabilidade relativa entre 163 bairros de Salvador · pesos iguais · min-max (p5–p95)"
          interpretacao={<>Os dois bairros têm o componente <strong>renda</strong> perto do máximo de Salvador: nos dois, a renda mediana do responsável é 1 salário mínimo.
            Beiru/Tancredo Neves fica acima de Pernambués em habitação (mais moradores por domicílio e mais população em favelas e comunidades urbanas) e no entorno (menos arborização, menos bueiros).
            {fb && fp ? <> No cenário base, Beiru/Tancredo Neves ocupa a posição {base(foco.beiru.nome)?.ranking}ª e Pernambués a {base(foco.pernambues.nome)?.ranking}ª entre {fb[2]} bairros.
              Nos 12 cenários de sensibilidade, as posições variam de {fb[0]}ª a {fb[1]}ª e de {fp[0]}ª a {fp[1]}ª.</> : null}
            {' '}O IEVS não é medida validada de pobreza energética.</>}
          rodape={<Fonte fonte={fontePorId[indPorCodigo.ievs.fonte_id]} ano={2022} classificacao="proxy" escala="bairro (relativo a Salvador)" />}>
          <ResponsiveContainer width="100%" height={320}>
            <BarChart data={dadosIevs} margin={{ left: 0, right: 10 }} barGap={2}>
              <CartesianGrid vertical={false} stroke="var(--grade)" />
              <XAxis dataKey="nome" stroke="var(--texto-2)" />
              <YAxis domain={[0, 1]} stroke="var(--texto-2)" />
              <Tooltip formatter={(v) => fmt(v, 3)} />
              <Legend />
              <Bar dataKey="beiru" name="Beiru/Tancredo Neves" fill="var(--series-1)" radius={[4, 4, 0, 0]} />
              <Bar dataKey="pernambues" name="Pernambués" fill="var(--series-2)" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
      </div>
      <p className="nota">Outro bairro-foco: {nomeCurto(outro)}. Use a tela <em>Comparativo</em> para ver as diferenças absolutas e percentuais.</p>
    </>
  )
}
