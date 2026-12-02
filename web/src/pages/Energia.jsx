import { useEffect, useMemo, useState } from 'react'
import { Bar, BarChart, CartesianGrid, Legend, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { getEnergia, getObservacoes } from '../lib/api'
import { useDados } from '../lib/DataContext'
import { BarraFiltros, Filtro } from '../components/Filtros'
import { ChartCard, Fonte, KpiCard } from '../components/Cartoes'
import { Carregando } from '../components/Layout'
import { fmt } from '../lib/format'

export default function Energia() {
  const { foco, indPorCodigo, fontePorId } = useDados()
  const [linhas, setLinhas] = useState(null)
  const [local, setLocal] = useState(null)
  const [ini, setIni] = useState('2011')
  const [fim, setFim] = useState('2025')

  useEffect(() => {
    getEnergia().then(setLinhas)
    const cods = ['renda_mediana_responsavel', 'renda_mediana_sm', 'pct_sem_arborizacao', 'media_moradores']
    getObservacoes({ territorioIds: [foco.beiru.id, foco.pernambues.id], indicadorIds: cods.map((c) => indPorCodigo[c].id) }).then(setLocal)
  }, [foco, indPorCodigo])

  const anos = useMemo(() => (linhas ? [...new Set(linhas.map((l) => l.ano))].sort() : []), [linhas])
  if (!linhas || !local) return <Carregando />
  const fonte = fontePorId[indPorCodigo.epe_consumo_residencial.fonte_id]
  const dentro = (a) => a >= Number(ini) && a <= Number(fim)
  const serie = (terr, cod) => Object.fromEntries(linhas.filter((l) => l.territorio === terr && l.indicador_codigo === cod).map((l) => [l.ano, l.valor]))
  const s = {
    tot: serie('Bahia', 'epe_consumo_residencial'), br: serie('Bahia', 'epe_consumo_res_baixa_renda'),
    medBA: serie('Bahia', 'epe_consumo_medio_residencial'), medBR: serie('Brasil', 'epe_consumo_medio_residencial'),
    medBABR: serie('Bahia', 'epe_consumo_medio_baixa_renda'),
    pctBR: serie('Bahia', 'epe_pct_consumidores_baixa_renda'), pct100: serie('Bahia', 'epe_pct_res_ate_100kwh'),
    cons: serie('Bahia', 'epe_consumidores_residenciais'), consBR: serie('Bahia', 'epe_consumidores_baixa_renda'),
  }
  const dados = anos.filter(dentro).map((a) => ({
    ano: a, total: s.tot[a], baixaRenda: s.br[a], convencional: s.tot[a] - s.br[a], medBA: s.medBA[a], medBR: s.medBR[a], medBABR: s.medBABR[a],
    pctBR: s.pctBR[a], pct100: s.pct100[a],
  }))
  const a0 = dados[0]?.ano
  const a1 = dados[dados.length - 1]?.ano
  const cresc = (x) => (x[a1] / x[a0] - 1) * 100
  const ult = anos[anos.length - 1]
  const ind = (c) => indPorCodigo[c]
  const kpi = (c, terr = 'Bahia') => ({ valor: serie(terr, c)[ult], ano: ult })
  const loc = (terrId, c) => local.find((o) => o.territorio_id === terrId && o.indicador_id === indPorCodigo[c].id)

  return (
    <>
      <div className="titulo-pagina">
        <h1>Análise energética</h1>
        <p>Consumo e consumidores residenciais de energia elétrica da <strong>Bahia</strong> (EPE), com o Brasil como referência.</p>
      </div>
      <div className="aviso alerta" role="note">
        <strong>Escala estadual.</strong> Os dados da EPE são publicados por UF e <strong>não</strong> são atribuídos a Beiru/Tancredo Neves nem a Pernambués.
        Eles contextualizam os bairros, mas não medem o consumo ou o acesso à energia nesses territórios. O Censo 2022 também não pergunta sobre energia elétrica no domicílio.
      </div>
      <BarraFiltros>
        <Filtro id="f-ini" rotulo="Ano inicial" valor={ini} onChange={setIni} opcoes={anos.filter((a) => a < Number(fim)).map((a) => [String(a), String(a)])} />
        <Filtro id="f-fim" rotulo="Ano final" valor={fim} onChange={setFim} opcoes={anos.filter((a) => a > Number(ini)).map((a) => [String(a), String(a)])} />
      </BarraFiltros>

      <h2 className="secao">Bahia: estado (EPE), {ult}</h2>
      <div className="grade-kpi">
        {['epe_consumo_residencial', 'epe_consumidores_residenciais', 'epe_pct_consumidores_baixa_renda', 'epe_consumo_medio_residencial'].map((c) => (
          <KpiCard key={c} ind={ind(c)} obs={kpi(c)} fonte={fonte} referencia={c === 'epe_consumo_medio_residencial' ? kpi(c, 'Brasil') : null} refRotulo="Brasil" />
        ))}
      </div>

      <div className="grade-2">
        <ChartCard id="v-consumo" titulo="Consumo residencial na Bahia por subclasse" subtitulo="GWh/ano · barras empilhadas: Convencional + Baixa Renda (Tarifa Social)"
          interpretacao={<>Entre {a0} e {a1}, o consumo residencial da Bahia variou {fmt(cresc(s.tot))}%. O consumo da subclasse Baixa Renda variou {fmt(cresc(s.br))}%.
            As quedas e recuperações da Baixa Renda refletem também mudanças de regras e de cadastro da Tarifa Social (ex.: a inclusão automática de famílias do CadÚnico, prevista na Lei 14.203/2021), e não só mudanças de consumo.</>}
          rodape={<Fonte fonte={fonte} ano={`${a0}–${a1}`} classificacao="observado" escala="estado (BA)" />}>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={dados} margin={{ left: 0, right: 10 }}>
              <CartesianGrid vertical={false} stroke="var(--grade)" />
              <XAxis dataKey="ano" stroke="var(--texto-2)" />
              <YAxis stroke="var(--texto-2)" tickFormatter={(v) => fmt(v, 0)} />
              <Tooltip formatter={(v) => `${fmt(v, 1)} GWh`} />
              <Legend />
              <Bar dataKey="convencional" name="Convencional" stackId="a" fill="var(--series-1)" stroke="var(--superficie)" strokeWidth={1} />
              <Bar dataKey="baixaRenda" name="Baixa Renda" stackId="a" fill="var(--series-2)" stroke="var(--superficie)" strokeWidth={1} radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>

        <ChartCard id="v-medio" titulo="Consumo médio mensal por unidade consumidora residencial" subtitulo="kWh/mês · Bahia × Brasil × Bahia Baixa Renda"
          interpretacao={<>Em {a1}, o consumo médio residencial na Bahia ({fmt(s.medBA[a1])} kWh/mês) ficou abaixo da média do Brasil ({fmt(s.medBR[a1])} kWh/mês).
            Na Baixa Renda baiana, foi de {fmt(s.medBABR[a1])} kWh/mês. Consumo médio mais baixo é compatível com restrição de renda, mas também com clima, tamanho do domicílio e eficiência dos equipamentos. Sozinho, não prova privação.</>}
          rodape={<Fonte fonte={fonte} ano={`${a0}–${a1}`} classificacao="derivado" escala="estado (BA) e país" />}>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={dados} margin={{ left: 0, right: 10 }}>
              <CartesianGrid vertical={false} stroke="var(--grade)" />
              <XAxis dataKey="ano" stroke="var(--texto-2)" />
              <YAxis stroke="var(--texto-2)" domain={['auto', 'auto']} />
              <Tooltip formatter={(v) => `${fmt(v)} kWh/mês`} />
              <Legend />
              <Line type="monotone" dataKey="medBA" name="Bahia" stroke="var(--series-1)" strokeWidth={2} dot={{ r: 3 }} />
              <Line type="monotone" dataKey="medBR" name="Brasil" stroke="var(--series-3)" strokeWidth={2} dot={{ r: 3 }} />
              <Line type="monotone" dataKey="medBABR" name="Bahia Baixa Renda" stroke="var(--series-2)" strokeWidth={2} dot={{ r: 3 }} />
            </LineChart>
          </ResponsiveContainer>
        </ChartCard>
      </div>

      <ChartCard id="v-pct" titulo="Tarifa Social e consumo restrito na Bahia" subtitulo="% das unidades consumidoras residenciais em dezembro"
        interpretacao={<>Em {a1}, {fmt(s.pctBR[a1])}% das unidades residenciais baianas estavam na Tarifa Social, e {fmt(s.pct100[a1])}% consumiram até 100 kWh no mês.
          O consumo até 100 kWh é uma <em>proxy</em> de consumo restrito. Ele pode indicar privação, mas também imóveis vazios ou domicílios pequenos.</>}
        rodape={<Fonte fonte={fonte} ano={`${a0}–${a1}`} classificacao="proxy" escala="estado (BA)" />}>
        <ResponsiveContainer width="100%" height={280}>
          <LineChart data={dados} margin={{ left: 0, right: 10 }}>
            <CartesianGrid vertical={false} stroke="var(--grade)" />
            <XAxis dataKey="ano" stroke="var(--texto-2)" />
            <YAxis stroke="var(--texto-2)" domain={[0, 100]} tickFormatter={(v) => `${v}%`} />
            <Tooltip formatter={(v) => `${fmt(v)}%`} />
            <Legend />
            <Line type="monotone" dataKey="pctBR" name="% na Tarifa Social (Baixa Renda)" stroke="var(--series-2)" strokeWidth={2} dot={{ r: 3 }} />
            <Line type="monotone" dataKey="pct100" name="% com consumo ≤ 100 kWh" stroke="var(--series-1)" strokeWidth={2} dot={{ r: 3 }} />
          </LineChart>
        </ResponsiveContainer>
      </ChartCard>

      <h2 className="secao">Dados locais dos bairros (IBGE, Censo 2022): proxies de risco socioenergético</h2>
      <p className="nota">Estes indicadores <strong>não</strong> medem consumo de energia. Eles sinalizam condições associadas a riscos energéticos: baixa renda (capacidade de pagar a conta), adensamento (carga e calor) e falta de arborização (desconforto térmico).</p>
      <div className="grade-kpi">
        {[foco.beiru, foco.pernambues].flatMap((t) =>
          ['renda_mediana_sm', 'pct_sem_arborizacao'].map((c) => {
            const o = loc(t.id, c)
            return <KpiCard key={`${t.id}-${c}`} ind={{ ...ind(c), nome: `${ind(c).nome}: ${t.id === foco.beiru.id ? 'Beiru/T. Neves' : 'Pernambués'}` }} obs={o} fonte={o ? fontePorId[o.fonte_id] : null} />
          }),
        )}
      </div>
    </>
  )
}
