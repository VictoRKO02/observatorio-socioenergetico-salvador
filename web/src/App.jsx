import { lazy, Suspense } from 'react'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import Layout, { Carregando } from './components/Layout'
import { DataProvider } from './lib/DataContext'

// Cada tela é carregada sob demanda (code-splitting): o mapa (Leaflet) e os gráficos (Recharts) só baixam quando usados.
const VisaoGeral = lazy(() => import('./pages/VisaoGeral'))
const Comparativo = lazy(() => import('./pages/Comparativo'))
const Mapa = lazy(() => import('./pages/Mapa'))
const Energia = lazy(() => import('./pages/Energia'))
const Metodologia = lazy(() => import('./pages/Metodologia'))

const P = ({ children }) => <Suspense fallback={<Carregando texto="Carregando tela…" />}>{children}</Suspense>

export default function App() {
  return (
    <DataProvider>
      <BrowserRouter>
        <Routes>
          <Route element={<Layout />}>
            <Route index element={<P><VisaoGeral /></P>} />
            <Route path="comparativo" element={<P><Comparativo /></P>} />
            <Route path="mapa" element={<P><Mapa /></P>} />
            <Route path="energia" element={<P><Energia /></P>} />
            <Route path="metodologia" element={<P><Metodologia /></P>} />
            <Route path="*" element={<P><VisaoGeral /></P>} />
          </Route>
        </Routes>
      </BrowserRouter>
    </DataProvider>
  )
}
