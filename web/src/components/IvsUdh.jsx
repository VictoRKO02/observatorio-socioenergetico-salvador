import { useEffect, useState } from 'react'
import { Bar, BarChart, CartesianGrid, Legend, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { getObservacoes } from '../lib/api'
import { useDados } from '../lib/DataContext'
import { fmt } from '../lib/format'
import { ChartCard, Fonte } from './Cartoes'
import { Carregando } from './Layout'

const SUBINDICES = [
  ['ivs_infraestrutura', 'Infraestrutura urbana', 'var(--series-1)'],
  ['ivs_capital_humano', 'Capital humano', 'var(--series-2)'],
  ['ivs_renda_trabalho', 'Renda e trabalho', 'var(--series-3)'],
]
const ANO = 2010

/** IVS do IPEA (Censo 2010) nas UDHs que levam o nome dos bairros-foco, com Salvador como referência. */
export default function IvsUdh() {
  const { territorios, indPorCodigo, fontePorId, foco } = useDados()
  const [obs, setObs] = useState(null)
  const udhs = territorios.filter((t) => t.tipo === 'udh')
  const codigos = ['ivs', ...SUBINDICES.map((s) => s[0])].filter((c) => indPorCodigo[c])

  useEffect(() => {
    if (!udhs.length || !codigos.length) return
    getObservacoes({
      territorioIds: [...udhs.map((u) => u.id), foco.salvador.id],
      indicadorIds: codigos.map((c) => indPorCodigo[c].id),
      anos: [ANO],
    }).then(setObs)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [territorios, indPorCodigo])

  if (!udhs.length || !indPorCodigo.ivs) return null
  const val = (tid, cod) => obs?.find((o) => o.territorio_id === tid && o.indicador_id === indPorCodigo[cod].id)?.valor
  const linhas = udhs
    .map((u) => ({
      nome: u.nome.replace(/^UDH /, ''),
      ivs: val(u.id, 'ivs'),
      ...Object.fromEntries(SUBINDICES.map(([c]) => [c, val(u.id, c)])),
    }))
    .filter((l) => l.ivs != null)
    .sort((a, b) => b.ivs - a.ivs)
  const salvador = obs ? val(foco.salvador.id, 'ivs') : null
  const maior = linhas[0]
  const menor = linhas[linhas.length - 1]
  const faixa = (v) => (v <= 0.2 ? 'muito baixa' : v <= 0.3 ? 'baixa' : v <= 0.4 ? 'média' : v <= 0.5 ? 'alta' : 'muito alta')

  return (
    <ChartCard id="v-ivs" titulo="IVS do IPEA nas UDHs dos bairros-foco (2010)"
      subtitulo="Subíndices de infraestrutura urbana, capital humano e renda e trabalho · linha: IVS de Salvador · 0 = baixa, 1 = alta vulnerabilidade"
      interpretacao={obs && maior ? <>Dentro dos próprios bairros há grande heterogeneidade: a UDH <strong>{maior.nome}</strong> tem IVS {fmt(maior.ivs, 3)}
        {' '}(vulnerabilidade {faixa(maior.ivs)} na escala do IPEA), acima de Salvador ({fmt(salvador, 3)}), enquanto <strong>{menor.nome}</strong> tem {fmt(menor.ivs, 3)}.
        {' '}O subíndice de infraestrutura urbana é o mais alto na maioria das UDHs. Atenção: a UDH não coincide com o bairro, e o dado é do Censo 2010,
        {' '}doze anos antes do Censo 2022 usado nas demais telas. Por isso o IVS serve só como contexto, sem ser misturado aos indicadores de bairro.</> : null}
      rodape={<Fonte fonte={fontePorId[indPorCodigo.ivs.fonte_id]} ano={ANO} classificacao="observado" escala="UDH e município" />}>
      {!obs ? <Carregando texto="Carregando IVS…" /> : (
        <ResponsiveContainer width="100%" height={Math.max(280, linhas.length * 58)}>
          <BarChart data={linhas} layout="vertical" margin={{ top: 18, left: 10, right: 20 }} barGap={1}>
            <CartesianGrid horizontal={false} stroke="var(--grade)" />
            <XAxis type="number" domain={[0, 0.7]} stroke="var(--texto-2)" tickFormatter={(v) => fmt(v, 1)} />
            <YAxis type="category" dataKey="nome" width={260} tick={{ fontSize: 11 }} stroke="var(--texto-2)" />
            <Tooltip formatter={(v) => fmt(v, 3)} />
            <Legend />
            {salvador != null ? <ReferenceLine x={salvador} stroke="var(--texto-2)" strokeDasharray="4 3"
              label={{ value: `Salvador ${fmt(salvador, 3)}`, fill: 'var(--texto-2)', position: 'top', fontSize: 11 }} /> : null}
            {SUBINDICES.map(([c, rotulo, cor]) => <Bar key={c} dataKey={c} name={rotulo} fill={cor} radius={[0, 3, 3, 0]} />)}
          </BarChart>
        </ResponsiveContainer>
      )}
    </ChartCard>
  )
}
