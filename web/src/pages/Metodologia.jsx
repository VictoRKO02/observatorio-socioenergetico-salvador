import { useEffect, useState } from 'react'
import { getAnalises, getSensibilidade } from '../lib/api'
import { useDados } from '../lib/DataContext'
import { BarraFiltros, Filtro, FiltroDimensao } from '../components/Filtros'
import { CLASSIFICACOES, DIMENSOES, fmt } from '../lib/format'

export default function Metodologia() {
  const { indicadores, fontes, fontePorId } = useDados()
  const [dim, setDim] = useState('todas')
  const [cls, setCls] = useState('todas')
  const [analises, setAnalises] = useState([])
  const [sens, setSens] = useState([])

  useEffect(() => {
    getAnalises().then(setAnalises).catch(() => setAnalises([]))
    getSensibilidade().then(setSens).catch(() => setSens([]))
  }, [])

  const lista = indicadores.filter((i) => (dim === 'todas' || i.dimensao === dim) && (cls === 'todas' || i.classificacao === cls))
  const bairros = [...new Set(sens.map((s) => s.bairro))]

  return (
    <>
      <div className="titulo-pagina">
        <h1>Metodologia e fontes</h1>
        <p>Dicionário de indicadores com fórmula, unidade, escala geográfica, fonte, arquivo, data de acesso e limitações. Todo o conteúdo vem das tabelas <code>indicadores</code> e <code>fontes</code> do Supabase.</p>
      </div>

      <section className="cartao">
        <header><h2>Fluxo de dados</h2></header>
        <ol className="fluxo">
          <li><strong>Fontes oficiais:</strong> IBGE (Censo 2022: agregados por bairro, setor e município; renda do responsável; entorno; malhas 2022), IPEA (Atlas IVS) e EPE (Anuário: dados abertos mensais por UF).</li>
          <li><strong>ETL em Python</strong> (<code>etl/</code>): download com manifesto SHA-256, padronização de códigos, tratamento de sigilo e ausências, validações (soma setores = bairro; nenhum dado da EPE em bairro) e cálculo dos indicadores.</li>
          <li><strong>Supabase/PostgreSQL:</strong> tabelas <code>territorios</code>, <code>fontes</code>, <code>indicadores</code>, <code>observacoes</code> e <code>analises</code>, com RLS somente leitura para o público.</li>
          <li><strong>Dashboard React + Vite</strong> (Recharts e Leaflet/OpenStreetMap), publicado na Vercel a cada commit na <code>main</code>.</li>
        </ol>
      </section>

      <section className="cartao">
        <header><h2>Classificação obrigatória dos indicadores</h2></header>
        <ul className="lista-cls">
          <li><span className="tag tag-observado">Dado observado</span> valor publicado diretamente pela fonte oficial para o território e o período.</li>
          <li><span className="tag tag-derivado">Indicador derivado</span> cálculo sobre variáveis oficiais, com a fórmula documentada abaixo.</li>
          <li><span className="tag tag-proxy">Proxy / estimativa</span> aproximação de um fenômeno não medido diretamente, com justificativa e limitações.</li>
        </ul>
        <p className="nota">Baixa renda não comprova pobreza energética de uma família. Iluminação pública não mede a continuidade nem a qualidade do fornecimento residencial.
          Beiru e Tancredo Neves formam um único bairro na malha IBGE 2022 (código 2927408018). Dados da EPE são estaduais e nunca são atribuídos a bairros.</p>
      </section>

      <BarraFiltros>
        <FiltroDimensao valor={dim} onChange={setDim} />
        <Filtro id="f-cls" rotulo="Classificação" valor={cls} onChange={setCls} opcoes={[['todas', 'Todas'], ...Object.entries(CLASSIFICACOES)]} />
      </BarraFiltros>
      <section className="cartao">
        <header><h2>Dicionário de indicadores</h2><p className="subtitulo">{lista.length} de {indicadores.length} indicadores</p></header>
        <div className="tabela-rolagem">
          <table className="tabela tabela-dicionario">
            <thead>
              <tr><th>Indicador</th><th>Dimensão</th><th>Classificação</th><th>Unidade</th><th>Fórmula / variável</th><th>Fonte e escala</th><th>Justificativa e limitações</th></tr>
            </thead>
            <tbody>
              {lista.map((i) => {
                const f = fontePorId[i.fonte_id]
                return (
                  <tr key={i.id}>
                    <td><strong>{i.nome}</strong><br /><code>{i.codigo}</code><br /><small>{i.descricao}</small></td>
                    <td>{DIMENSOES[i.dimensao]}</td>
                    <td><span className={`tag tag-${i.classificacao}`}>{CLASSIFICACOES[i.classificacao]}</span></td>
                    <td>{i.unidade}</td>
                    <td><code className="formula">{i.metodologia}</code></td>
                    <td><a href={f.url} target="_blank" rel="noreferrer">{f.instituicao}</a>: {f.titulo}<br /><small>Escala: {f.escala} · acesso em {f.data_acesso}</small></td>
                    <td>{i.justificativa ? <><em>Justificativa:</em> {i.justificativa}<br /></> : null}<em>Limitações:</em> {i.limitacoes}</td>
                  </tr>
                )
              })}
            </tbody>
          </table>
        </div>
      </section>

      <section className="cartao">
        <header><h2>Fontes e arquivos</h2></header>
        <div className="tabela-rolagem">
          <table className="tabela">
            <thead><tr><th>Instituição</th><th>Base</th><th>Escala</th><th>Arquivos</th><th>Acesso</th></tr></thead>
            <tbody>
              {fontes.map((f) => (
                <tr key={f.id}>
                  <td>{f.instituicao}</td>
                  <td><a href={f.url} target="_blank" rel="noreferrer">{f.titulo}</a></td>
                  <td>{f.escala}</td>
                  <td><small>{f.arquivos}</small></td>
                  <td>{f.data_acesso}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <section className="cartao">
        <header>
          <h2>IEVS exploratório: teste de sensibilidade</h2>
          <p className="subtitulo">Posição no ranking (1 = mais vulnerável) entre os bairros de Salvador, sob 3 normalizações e 4 esquemas de pesos. <strong>Índice não oficial.</strong></p>
        </header>
        {sens.length ? (
          <div className="tabela-rolagem">
            <table className="tabela">
              <thead><tr><th>Normalização</th><th>Pesos</th>{bairros.map((b) => <th key={b} className="num">{b}: IEVS (posição)</th>)}</tr></thead>
              <tbody>
                {[...new Set(sens.map((s) => `${s.normalizacao}|${s.pesos}`))].map((k) => {
                  const [n, p] = k.split('|')
                  return (
                    <tr key={k}>
                      <td>{n}</td><td>{p}</td>
                      {bairros.map((b) => {
                        const r = sens.find((s) => s.bairro === b && s.normalizacao === n && s.pesos === p)
                        return <td key={b} className="num">{fmt(r?.ievs, 3)} ({r?.ranking}º de {r?.n_bairros})</td>
                      })}
                    </tr>
                  )
                })}
              </tbody>
            </table>
          </div>
        ) : <p className="nota">Sem dados de sensibilidade.</p>}
      </section>

      {analises.length ? (
        <section className="cartao">
          <header><h2>Análises registradas (tabela <code>analises</code>)</h2></header>
          {analises.map((a) => (
            <details key={a.id} className="analise">
              <summary>{a.pergunta ? `${a.pergunta}. ` : ''}{a.titulo}</summary>
              <p style={{ whiteSpace: 'pre-line' }}>{a.descricao}</p>
            </details>
          ))}
        </section>
      ) : null}
    </>
  )
}
