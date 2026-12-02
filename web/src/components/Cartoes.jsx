import { CLASSIFICACOES, fmtUnidade } from '../lib/format'

/** Rodapé padrão: fonte + ano + classificação. Todo indicador exibido carrega este selo. */
export function Fonte({ fonte, ano, classificacao, escala }) {
  if (!fonte) return null
  return (
    <p className="fonte">
      Fonte: <a href={fonte.url} target="_blank" rel="noreferrer">{fonte.instituicao}</a> · {fonte.titulo}
      {ano ? ` · Ano ${ano}` : ''}
      {escala ? ` · Escala: ${escala}` : ''}
      {classificacao ? <span className={`tag tag-${classificacao}`}>{CLASSIFICACOES[classificacao]}</span> : null}
    </p>
  )
}

export function KpiCard({ ind, obs, fonte, referencia, refRotulo }) {
  return (
    <article className="kpi">
      <h3 title={ind.descricao}>{ind.nome}</h3>
      <div className="kpi-valor">{obs ? fmtUnidade(obs.valor, ind) : '—'}</div>
      {referencia ? (
        <div className="kpi-ref">
          {refRotulo}: {fmtUnidade(referencia.valor, ind)}
        </div>
      ) : null}
      <Fonte fonte={fonte} ano={obs?.ano} classificacao={ind.classificacao} />
    </article>
  )
}

export function ChartCard({ titulo, subtitulo, children, interpretacao, rodape, id }) {
  return (
    <section className="cartao" aria-labelledby={id}>
      <header>
        <h2 id={id}>{titulo}</h2>
        {subtitulo ? <p className="subtitulo">{subtitulo}</p> : null}
      </header>
      <div className="grafico">{children}</div>
      {interpretacao ? (
        <div className="interpretacao">
          <strong>Interpretação:</strong> {interpretacao}
        </div>
      ) : null}
      {rodape}
    </section>
  )
}
