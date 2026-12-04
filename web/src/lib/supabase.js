import { createClient } from '@supabase/supabase-js'

// Somente a chave pública (anon). O acesso é de leitura, garantido por RLS no banco.
// A chave service_role NUNCA deve aparecer no frontend.
const url = import.meta.env.VITE_SUPABASE_URL
const anonKey = import.meta.env.VITE_SUPABASE_ANON_KEY

export const configurado = Boolean(url && anonKey)
export const supabase = configurado ? createClient(url, anonKey, { auth: { persistSession: false } }) : null

// Pré-visualização em desenvolvimento sem Supabase: lê os JSON do ETL (ver vite.config.js).
export const modoLocal = import.meta.env.DEV && !configurado
