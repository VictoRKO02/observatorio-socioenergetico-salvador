import fs from 'node:fs'
import path from 'node:path'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// Modo local (somente `npm run dev`, sem .env.local): serve as tabelas geradas pelo ETL
// em data/processed/db para pré-visualizar o painel antes de existir o projeto Supabase.
// Nada disso entra no build de produção, que sempre lê do Supabase.
const DB_LOCAL = path.resolve(import.meta.dirname, '../data/processed/db')
const dadosLocais = () => ({
  name: 'dados-locais-etl',
  apply: 'serve',
  configureServer(server) {
    server.middlewares.use('/__dados_locais', (req, res, next) => {
      const nome = path.basename(req.url.split('?')[0])
      const arq = path.join(DB_LOCAL, nome)
      if (!/^[a-z_]+\.json$/.test(nome) || !fs.existsSync(arq)) return next()
      res.setHeader('Content-Type', 'application/json; charset=utf-8')
      fs.createReadStream(arq).pipe(res)
    })
  },
})

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), dadosLocais()],
})
