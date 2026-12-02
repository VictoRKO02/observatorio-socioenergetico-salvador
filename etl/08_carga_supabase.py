"""Etapa 8 do ETL: carga no Supabase.

Credenciais em etl/.env (NUNCA versionado; ver etl/.env.example):
  SUPABASE_URL=https://<projeto>.supabase.co
  SUPABASE_SERVICE_ROLE_KEY=<service_role>     # chave privilegiada: SOMENTE aqui, nunca no frontend
  SUPABASE_DB_URL=postgresql://...             # opcional: se presente, aplica supabase/schema.sql antes da carga

Modos:
  python etl/08_carga_supabase.py            -> (schema se DB_URL) + carga via API REST (service_role)
  python etl/08_carga_supabase.py --verificar -> só confere contagens com a anon key (como o frontend)
"""
import json
import os
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

from config import PROCESSED, ROOT

load_dotenv(Path(__file__).with_name(".env"))
URL = os.environ.get("SUPABASE_URL", "").rstrip("/")
KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
ANON = os.environ.get("SUPABASE_ANON_KEY", "")
DB_URL = os.environ.get("SUPABASE_DB_URL", "")
DB = PROCESSED / "db"
ORDEM = ["fontes", "indicadores", "territorios", "observacoes", "analises", "ievs_sensibilidade"]


def headers(key, extra=None):
    h = {"apikey": key, "Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    h.update(extra or {})
    return h


def aplicar_schema():
    import psycopg
    sql = (ROOT / "supabase" / "schema.sql").read_text(encoding="utf-8")
    with psycopg.connect(DB_URL, autocommit=True) as con:
        con.execute(sql)
        con.execute("notify pgrst, 'reload schema'")
    print("[ok] schema.sql aplicado")
    time.sleep(3)


def limpar(tabela):
    filtro = "id=gte.0" if tabela != "observacoes" else "id=gte.0"
    r = requests.delete(f"{URL}/rest/v1/{tabela}?{filtro}", headers=headers(KEY), timeout=120)
    if r.status_code not in (200, 204):
        raise RuntimeError(f"falha ao limpar {tabela}: {r.status_code} {r.text[:300]}")


def inserir(tabela, linhas, lote=1000):
    for i in range(0, len(linhas), lote):
        parte = linhas[i:i + lote]
        r = requests.post(f"{URL}/rest/v1/{tabela}", headers=headers(KEY, {"Prefer": "return=minimal"}),
                          data=json.dumps(parte, ensure_ascii=False, default=str).encode("utf-8"), timeout=300)
        if r.status_code not in (200, 201, 204):
            raise RuntimeError(f"{tabela} lote {i}: {r.status_code} {r.text[:500]}")
    print(f"[ok] {tabela}: {len(linhas)} linhas")


def contar(tabela, key):
    r = requests.get(f"{URL}/rest/v1/{tabela}?select=id", headers=headers(key, {"Prefer": "count=exact", "Range": "0-0"}), timeout=60)
    r.raise_for_status()
    return int(r.headers.get("content-range", "*/0").split("/")[-1])


def main():
    if not URL:
        sys.exit("Defina SUPABASE_URL em etl/.env (veja etl/.env.example)")
    if "--verificar" in sys.argv:
        for t in ORDEM:
            print(t, contar(t, ANON or KEY))
        return
    if not KEY:
        sys.exit("Defina SUPABASE_SERVICE_ROLE_KEY em etl/.env")
    if DB_URL:
        aplicar_schema()
    dados = {t: json.loads((DB / f"{t}.json").read_text(encoding="utf-8")) for t in ORDEM}
    # territórios: pais antes dos filhos (FK auto-referenciada)
    nivel = {"pais": 0, "estado": 1, "municipio": 2, "bairro": 3, "udh": 3, "setor": 4}
    dados["territorios"].sort(key=lambda t: nivel[t["tipo"]])
    for t in reversed(ORDEM):  # limpa na ordem inversa das FKs (recarga idempotente)
        limpar(t)
    for t in ORDEM:
        inserir(t, dados[t])
    print("\nContagens no banco (service_role):")
    for t in ORDEM:
        n = contar(t, KEY)
        print(f"  {t}: {n} (esperado {len(dados[t])}) {'OK' if n == len(dados[t]) else 'DIVERGENTE'}")
    if ANON:
        print(f"Leitura com anon key (RLS): observacoes={contar('observacoes', ANON)}")
        r = requests.post(f"{URL}/rest/v1/fontes", headers=headers(ANON), data=json.dumps({"id": 999}), timeout=60)
        print(f"Escrita com anon key bloqueada? {'SIM' if r.status_code >= 400 else 'NÃO (verifique RLS!)'} ({r.status_code})")


if __name__ == "__main__":
    main()
