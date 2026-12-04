"""Executa o ETL completo, na ordem. Uso: python etl/run_all.py [--carga]"""
import runpy
import sys
from pathlib import Path

AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI))
ETAPAS = ["01_download.py", "02_ibge.py", "03_epe.py", "04_ipea.py", "05_ievs.py", "06_montar_tabelas.py", "07_relatorio_qualidade.py"]
if "--carga" in sys.argv:
    ETAPAS.append("08_carga_supabase.py")

for etapa in ETAPAS:
    print(f"\n===== {etapa} =====")
    runpy.run_path(str(AQUI / etapa), run_name="__main__")
