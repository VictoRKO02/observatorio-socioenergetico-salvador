"""Etapa 1 do ETL: download dos arquivos oficiais para data/raw/.

Uso:  python etl/01_download.py [--force]
- Pula arquivos já existentes (use --force para baixar de novo).
- Registra URL, tamanho, SHA-256 e data de acesso em data/processed/manifesto_downloads.csv
  (rastreabilidade: o que foi baixado, de onde e quando).
"""
import csv
import hashlib
import sys
import time
from datetime import date

import requests

from config import DOWNLOADS, PROCESSED, RAW, IPEA_DIR
from ipea_api import URL_CONSULTA, baixar_ivs

HEADERS = {"User-Agent": "observatorio-socioenergetico-etl/1.0"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def baixar(url, destino, tentativas=3):
    destino.parent.mkdir(parents=True, exist_ok=True)
    tmp = destino.with_suffix(destino.suffix + ".part")
    for i in range(1, tentativas + 1):
        try:
            with requests.get(url, headers=HEADERS, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(tmp, "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
            tmp.replace(destino)
            return True
        except Exception as e:  # noqa: BLE001
            print(f"  tentativa {i} falhou: {e}")
            time.sleep(3 * i)
    return False


def main():
    force = "--force" in sys.argv
    PROCESSED.mkdir(parents=True, exist_ok=True)
    manifesto, falhas = [], []
    for url, rel in DOWNLOADS:
        destino = RAW / rel
        if destino.exists() and not force:
            print(f"[ok] já existe: {rel}")
        else:
            print(f"[..] baixando {url}")
            if not baixar(url, destino):
                falhas.append((url, rel))
                continue
        manifesto.append({
            "arquivo": rel, "url": url, "bytes": destino.stat().st_size,
            "sha256": sha256(destino), "data_acesso": date.fromtimestamp(destino.stat().st_mtime).isoformat(),
        })
    # IPEA: sem link direto de arquivo; usa a API pública que a página "Consulta > Tabela" consome.
    ivs_rel = "ipea/ivs_salvador_municipio_udh.csv"
    ivs_dest = RAW / ivs_rel
    if ivs_dest.exists() and not force:
        print(f"[ok] já existe: {ivs_rel}")
    else:
        print(f"[..] consultando a API do IVS ({URL_CONSULTA})")
        try:
            print(f"     {baixar_ivs(ivs_dest)} linhas gravadas")
        except Exception as e:  # noqa: BLE001
            print(f"  falhou: {e}")
    if ivs_dest.exists():
        manifesto.append({
            "arquivo": ivs_rel, "url": URL_CONSULTA, "bytes": ivs_dest.stat().st_size,
            "sha256": sha256(ivs_dest), "data_acesso": date.fromtimestamp(ivs_dest.stat().st_mtime).isoformat(),
        })

    with open(PROCESSED / "manifesto_downloads.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(manifesto[0].keys()))
        w.writeheader()
        w.writerows(manifesto)

    IPEA_DIR.mkdir(parents=True, exist_ok=True)
    if not any(IPEA_DIR.glob("*.*")):
        print("\n[aviso] Nenhum arquivo do IPEA em data/raw/ipea/ (a API do IVS falhou). Exporte a tabela"
              " manualmente em https://ivs.ipea.gov.br/#/consulta-tabela (instruções em docs/catalogo_indicadores.md).")
    if falhas:
        print("\n[ERRO] Falharam os downloads abaixo. Baixe manualmente e salve no caminho indicado:")
        for url, rel in falhas:
            print(f"  {url}\n    -> data/raw/{rel}")
        sys.exit(1)
    print(f"\nConcluído: {len(manifesto)} arquivos registrados em data/processed/manifesto_downloads.csv")


if __name__ == "__main__":
    main()
