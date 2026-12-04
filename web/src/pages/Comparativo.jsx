import { useEffect, useMemo, useState } from 'react'
import { Bar, BarChart, CartesianGrid, Cell, Legend, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { getComparativo, getObservacoesPorTipo } from '../lib/api'
import { useDados } from '../lib/DataContext'
import { BarraFiltros, Filtro, FiltroDimensao } from '../components/Filtros'
import { ChartCard, Fonte } from '../components/Cartoes'
import { Carregando } from '../components/Layout'
import IvsUdh from '../components/IvsUdh'
import { CLASSIFICACOES, CODIGO_BEIRU, CODIGO_PERNAMBUES, DIMENSOES, fmt, fmtUnidade } from '../lib/format'

export default function Comparativo() {
  const { indPorCodigo, indicadores, territorios, terrPorId, fontePorId, foco } = useDados()
  const [comp, setComp] = useState(null)
  const [dim, setDim] = useState('habitacional')
  const [ano, setAno] = useState('2022')
  const [indRank, setIndRank] = useState('renda_media_responsavel')
  const [dist, setDist] = useState(null)

  useEffect(() => {
    getComparativo().then(setComp)
  }, [])
  useEffect(() => {
    setDist(null)
    getObservacoesPorTipo(indPorCodigo[indRank].id, 'bairro', territorios).then(setDist)
  }, [indRank, indPorCodigo, territorios])

  const anos = useMemo(() => (comp ? [...new Set(comp.map((c) => c.ano))].sort() : []), [comp])
  if (!comp) return <Carregando />
  const linhas = comp.filter((c) => (dim === 'todas' || c.dimensao === dim) && (ano === 'todos' || c.ano === Number(ano)))
  const pcts = linhas.filter((c) => c.unidade === '%')
  const dadosBarras = pcts.map((c) => ({ nome: c.nome, beiru: c.beiru_tancredo_neves, pernambues: c.pernambues, salvador: c.salvador }))
  const maiorDif = [...pcts].sort((a, b) => Math.abs(b.diferenca_absoluta) - Math.abs(a.diferenca_absoluta))[0]

  // Distribuição entre bairros (ranking)
  const ind = indPorCodigo[indRank]
  const ordenado = (dist || [])
    .map((o) => ({ ...o, t: terrPorId[o.territorio_id] }))
    .sort((a, b) => a.valor - b.valor)
    .map((o, i) => ({ pos: i + 1, nome: o.t.nome, valor: o.valor, codigo: o.t.codigo_ibge, foco: o.t.foco }))
  const salv = comp.find((c) => c.codigo === indRank)?.salvador
  const posDe = (cod) => ordenado.find((o) => o.codigo === cod)
  const pb = posDe(CODIGO_BEIRU)
  const pp = posDe(CODIGO_PERNAMBUES)
  const indsRank = indicadores.filter((i) => ['demografica', 'economica', 'social', 'habitacional', 'urbana', 'socioenergetica'].includes(i.dimensao) &&
    comp.some((c) => c.codigo === i.codigo))
  const descricaoPos = (p, nomeB) => p ? `${nomeB} é o ${p.pos}º menor valor entre ${ordenado.length} bairros` : ''

  return (
    <>
      <div className="titulo-pagina">
        <h1>Comparativo territorial</h1>
        <p>Beiru/Tancredo Neves × Pernambués, com Salvador como referência. A diferença é calculada como <em>Beiru − Pernambués</em>. Para indicadores em %, a diferença absoluta está em pontos percentuais (p.p.).</p>
      </div>
      <BarraFiltros>
        <FiltroDimensao valor={dim} onChange={setDim} dimensoes={Object.keys(DIMENSOES).filter((d) => comp.some((c) => c.dimensao === d))} />
        <Filtro id="f-ano-c" rotulo="Ano" valor={ano} onChange={setAno} opcoes={[['todos', 'Todos'], ...anos.map((a) => [String(a), String(a)])]} />
      </BarraFiltros>

      {dadosBarras.length ? (
        <ChartCard id="v-barras" titulo="Indicadores percentuais por bairro"
          subtitulo={`Dimensão: ${DIMENSOES[dim] || 'todas'} · Censo 2022 (IBGE)`}
          interpretacao={maiorDif ? <>Nesta dimensão, a maior distância entre os bairros está em <strong>{maiorDif.nome.toLowerCase()}</strong>:
            {' '}{fmt(maiorDif.beiru_tancredo_neves)}% em Beiru/Tancredo Neves contra {fmt(maiorDif.pernambues)}% em Pernambués
            ({maiorDif.diferenca_absoluta > 0 ? '+' : ''}{fmt(maiorDif.diferenca_absoluta)} p.p.). Salvador tem {fmt(maiorDif.salvador)}%.
            Os dois bairros têm o mesmo ano (Censo 2022), a mesma fonte e a mesma definição, então são comparáveis.</> : null}
          rodape={<Fonte fonte={fontePorId[1]} ano={2022} escala="bairro e município" />}>
          <ResponsiveContainer width="100%" height={Math.max(260, dadosBarras.length * 56)}>
            <BarChart data={dadosBarras} layout="vertical" margin={{ left: 10, right: 20 }} barGap={2}>
              <CartesianGrid horizontal={false} stroke="var(--grade)" />
              <XAxis type="number" tickFormatter={(v) => `${v}%`} stroke="var(--texto-2)" />
              <YAxis type="category" dataKey="nome" width={190} tick={{ fontSize: 12 }} stroke="var(--texto-2)" />
              <Tooltip formatter={(v) => `${fmt(v)}%`} />
              <Legend />
              <Bar dataKey="beiru" name="Beiru/Tancredo Neves" fill="var(--series-1)" radius={[0, 4, 4, 0]} />
              <Bar dataKey="pernambues" name="Pernambués" fill="var(--series-2)" radius={[0, 4, 4, 0]} />
              <Bar dataKey="salvador" name="Salvador" fill="var(--series-3)" radius={[0, 4, 4, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
      ) : null}

      <section className="cartao">
        <header><h2>Tabela comparativa</h2><p className="subtitulo">{linhas.length} indicadores · clique no nome da fonte para abrir a origem</p></header>
        <div className="tabela-rolagem">
          <table className="tabela">
            <thead>
              <tr><th>Indicador</th><th>Classificação</th><th>Ano</th><th className="num">Beiru/T. Neves</th><th className="num">Pernambués</th>
                <th className="num">Salvador</th><th className="num">Diferença absoluta</th><th className="num">Diferença %</th><th>Fonte</th></tr>
            </thead>
            <tbody>
              {linhas.map((c) => {
                const i = indPorCodigo[c.codigo]
                const pp_ = c.unidade === '%'
                return (
                  <tr key={`${c.codigo}-${c.ano}`}>
                    <td title={i.descricao}>{c.nome}</td>
                    <td><span className={`tag tag-${c.classificacao}`}>{CLASSIFICACOES[c.classificacao]}</span></td>
                    <td>{c.ano}</td>
                    <td className="num">{fmtUnidade(c.beiru_tancredo_neves, i)}</td>
                    <td className="num">{fmtUnidade(c.pernambues, i)}</td>
                    <td className="num">{c.salvador != null ? fmtUnidade(c.salvador, i) : '—'}</td>
                    <td className="num">{c.diferenca_absoluta != null ? `${c.diferenca_absoluta > 0 ? '+' : ''}${fmt(c.diferenca_absoluta, i.casas_decimais)}${pp_ ? ' p.p.' : ''}` : '—'}</td>
                    <td className="num">{c.diferenca_percentual != null ? `${c.diferenca_percentual > 0 ? '+' : ''}${fmt(c.diferenca_percentual)}%` : '—'}</td>
                    <td><a href={fontePorId[i.fonte_id].url} target="_blank" rel="noreferrer">{fontePorId[i.fonte_id].instituicao}</a></td>
                  </tr>
                )
              })}
            </tbody>
          </table>
        </div>
      </section>

      <BarraFiltros>
        <Filtro id="f-rank" rotulo="Indicador para o ranking" valor={indRank} onChange={setIndRank}
          opcoes={indsRank.map((i) => [i.codigo, `${i.nome} (${i.unidade})`])} />
      </BarraFiltros>
      <ChartCard id="v-rank" titulo={`${ind.nome}: posição entre os bairros de Salvador`}
        subtitulo="Bairros ordenados do menor para o maior valor · cinza: demais bairros · linha: valor de Salvador"
        interpretacao={dist ? <>{descricaoPos(pb, 'Beiru/Tancredo Neves')} ({fmtUnidade(pb?.valor, ind)}). {descricaoPos(pp, 'Pernambués')} ({fmtUnidade(pp?.valor, ind)}).
          {salv != null ? <> O valor de Salvador é {fmtUnidade(salv, ind)}.</> : null}
          {' '}{ind.maior_pior === true ? 'Neste indicador, valores maiores indicam mais vulnerabilidade.' : ind.maior_pior === false ? 'Neste indicador, valores menores indicam mais vulnerabilidade.' : ''}
          {' '}Bairros pouco populosos têm valores mais instáveis.</> : null}
        rodape={<Fonte fonte={fontePorId[ind.fonte_id]} ano={2022} classificacao={ind.classificacao} escala="bairro" />}>
        {!dist ? <Carregando texto="Carregando bairros…" /> : (
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={ordenado} margin={{ left: 0, right: 10 }} barCategoryGap={1}>
              <CartesianGrid vertical={false} stroke="var(--grade)" />
              <XAxis dataKey="pos" tick={false} label={{ value: 'bairros de Salvador (ordenados)', position: 'insideBottom', fill: 'var(--texto-2)' }} stroke="var(--texto-2)" />
              <YAxis stroke="var(--texto-2)" tickFormatter={(v) => fmt(v, 0)} />
              <Tooltip formatter={(v) => fmtUnidade(v, ind)} labelFormatter={(_, p) => p?.[0]?.payload?.nome} />
              {salv != null ? <ReferenceLine y={salv} stroke="var(--series-3)" strokeDasharray="4 3" label={{ value: 'Salvador', fill: 'var(--texto-2)', position: 'insideTopLeft' }} /> : null}
              <Bar dataKey="valor" name={ind.nome}>
                {ordenado.map((o) => (
                  <Cell key={o.codigo} fill={o.codigo === CODIGO_BEIRU ? 'var(--series-1)' : o.codigo === CODIGO_PERNAMBUES ? 'var(--series-2)' : 'var(--neutro)'} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        )}
        <div className="legenda-manual">
          <span><i style={{ background: 'var(--series-1)' }} /> Beiru/Tancredo Neves</span>
          <span><i style={{ background: 'var(--series-2)' }} /> Pernambués</span>
          <span><i style={{ background: 'var(--neutro)' }} /> Demais bairros</span>
          <span><i className="tracejado" /> Salvador</span>
        </div>
      </ChartCard>
      <IvsUdh />
      <p className="nota">Referência de território: {terrPorId[foco.salvador.id].nome} (município, IBGE {foco.salvador.codigo_ibge}).</p>
    </>
  )
}
