import { DIMENSOES } from '../lib/format'

export function Filtro({ rotulo, valor, onChange, opcoes, id }) {
  return (
    <label className="filtro" htmlFor={id}>
      <span>{rotulo}</span>
      <select id={id} value={valor} onChange={(e) => onChange(e.target.value)}>
        {opcoes.map(([v, r]) => (
          <option key={v} value={v}>
            {r}
          </option>
        ))}
      </select>
    </label>
  )
}

export function FiltroDimensao({ valor, onChange, incluirTodas = true, dimensoes = Object.keys(DIMENSOES) }) {
  const opcoes = [...(incluirTodas ? [['todas', 'Todas']] : []), ...dimensoes.map((d) => [d, DIMENSOES[d]])]
  return <Filtro id="f-dim" rotulo="Dimensão" valor={valor} onChange={onChange} opcoes={opcoes} />
}

export function BarraFiltros({ children }) {
  return (
    <div className="barra-filtros" role="group" aria-label="Filtros">
      {children}
    </div>
  )
}
