import { NavLink, Outlet } from 'react-router-dom'
import { useDados } from '../lib/DataContext'
import { modoLocal } from '../lib/supabase'

const PAGINAS = [
  ['/', 'Visão geral'],
  ['/comparativo', 'Comparativo'],
  ['/mapa', 'Mapa'],
  ['/energia', 'Análise energética'],
  ['/metodologia', 'Metodologia e fontes'],
]

export default function Layout() {
  const { carregando, erro } = useDados()
  return (
    <div className="app">
      <header className="topo">
        <div className="marca">
          <span className="marca-titulo">Observatório de Vulnerabilidade Socioenergética</span>
          <span className="marca-sub">Salvador · Beiru/Tancredo Neves e Pernambués · dados IBGE, IPEA e EPE</span>
        </div>
        <nav className="nav" aria-label="Telas">
          {PAGINAS.map(([to, rotulo]) => (
            <NavLink key={to} to={to} end={to === '/'} className={({ isActive }) => (isActive ? 'ativo' : '')}>
              {rotulo}
            </NavLink>
          ))}
        </nav>
      </header>
      <main className="conteudo">
        {modoLocal ? (
          <div className="aviso alerta" role="note">
            <strong>Modo local de pré-visualização:</strong> sem <code>web/.env.local</code>, o painel lê as tabelas geradas pelo ETL (<code>data/processed/db</code>).
            O build de produção lê sempre do Supabase.
          </div>
        ) : null}
        {erro === 'config' ? (
          <div className="aviso erro">
            Configure <code>VITE_SUPABASE_URL</code> e <code>VITE_SUPABASE_ANON_KEY</code> (arquivo <code>web/.env.local</code> ou variáveis da Vercel).
          </div>
        ) : erro ? (
          <div className="aviso erro">Erro ao consultar o Supabase: {erro}</div>
        ) : carregando ? (
          <Carregando />
        ) : (
          <Outlet />
        )}
      </main>
      <footer className="rodape">
        Projeto integrador (UC Desenvolvimento Fullstack). Dados públicos oficiais: IBGE (Censo 2022), IPEA (Atlas da Vulnerabilidade Social) e EPE (Anuário Estatístico de Energia Elétrica).
        O IEVS é um índice exploratório da equipe, <strong>não oficial</strong>. Mapa: © colaboradores do OpenStreetMap.
      </footer>
    </div>
  )
}

export function Carregando({ texto = modoLocal ? 'Carregando dados…' : 'Consultando o Supabase…' }) {
  return (
    <div className="carregando" role="status">
      <span className="spinner" aria-hidden="true" /> {texto}
    </div>
  )
}
