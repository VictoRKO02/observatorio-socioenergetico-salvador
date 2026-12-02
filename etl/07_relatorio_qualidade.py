"""Etapa 7 do ETL: gera docs/relatorio_qualidade.md a partir das estatísticas registradas pelas etapas anteriores."""
import json
from datetime import date

import pandas as pd

from config import BAIRROS_FOCO, DOCS, PROCESSED


def j(nome):
    p = PROCESSED / nome
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def main():
    ib, ep, iv, ip = j("_stats_ibge.json"), j("_stats_epe.json"), j("_ievs_resumo.json"), j("_stats_ipea.json")
    man = pd.read_csv(PROCESSED / "manifesto_downloads.csv")
    obs = pd.read_csv(PROCESSED / "db/observacoes.csv")
    ter = pd.read_csv(PROCESSED / "db/territorios.csv")
    ind = pd.read_csv(PROCESSED / "db/indicadores.csv")
    L = ["# Relatório de qualidade dos dados", "",
         f"Gerado automaticamente por `etl/07_relatorio_qualidade.py` em {date.today().isoformat()}.", "",
         "## 1. Arquivos baixados (rastreabilidade)", "",
         f"{len(man)} arquivos oficiais registrados em `data/processed/manifesto_downloads.csv`, com URL, tamanho e SHA-256.", "",
         "| Arquivo | Bytes | SHA-256 (início) | Acesso |", "|---|---:|---|---|"]
    for r in man.itertuples():
        L.append(f"| `{r.arquivo}` | {r.bytes:,} | `{r.sha256[:12]}…` | {r.data_acesso} |")

    L += ["", "## 2. Validação de códigos e consistência territorial", "",
          f"- Bairros de Salvador na malha 2022: **{ib.get('bairros_malha')}**; com agregados: **{ib.get('bairros_salvador')}**.",
          f"- Setores de Salvador na malha: **{ib.get('setores_salvador_malha')}**; setores dos bairros-foco: **{ib.get('setores_foco_malha')}** "
          f"(sem dados agregados: {len(ib.get('setores_foco_sem_dados_agregados', []))}).",
          "- Formatos validados: `CD_SETOR` com 15 dígitos, `CD_BAIRRO` com 10 dígitos, todos com prefixo `2927408` (Salvador).",
          "- Nomes oficiais conferidos: " + "; ".join(f"`{k}` = {v}" for k, v in BAIRROS_FOCO.items()) + ".", "",
          "| Verificação de população | Σ setores (malha) | Agregado | Confere? |", "|---|---:|---:|---|"]
    for c in ib.get("consistencia_populacao", []):
        L.append(f"| {c['bairro']} | {c['pop_setores_malha']:,} | {c['pop_agregado_bairro']:,} | {'sim' if c['ok'] else 'NÃO'} |")
    L += ["", "> Na última linha, \"Confere?\" compara a soma dos agregados por bairro com a população municipal publicada (2.417.678). "
          "A soma dos setores da malha difere em poucas centenas de pessoas porque a malha com atributos e o arquivo Básico têm "
          "versões de publicação diferentes (`BA_setores_CD2022.gpkg` vs. `basico_BR_20260520`). Os indicadores usam os agregados.", ""]

    L += ["## 3. Ausências e sigilo (IBGE)", "",
          "| Nível | Tema | Linhas (Salvador) | Células `X` (sigilo) | Células vazias/`.` |", "|---|---|---:|---:|---:|"]
    for s in ib.get("leituras", []):
        L.append(f"| {s['nivel']} | {s['tema']} | {s['linhas']} | {s['suprimidos_X']} | {s['vazios']} |")
    L += ["", "**Tratamento:** nenhum valor foi imputado. `X` e `.` viram nulos. Indicadores com denominador nulo ou zero ficam nulos. "
          "Em somas de categorias minoritárias (ex.: V00310 fossa ligada à rede, V00398 caçamba, V00112–V00118 formas raras de abastecimento), "
          "`X` conta como 0, desde que a categoria principal (V00111) esteja presente. O viés é pequeno, porque o IBGE suprime apenas contagens muito baixas.", "",
          "Indicadores ainda nulos por setor (dos " + str(ib.get("setores_foco_malha")) + " setores-foco):", ""]
    aus = {k: v for k, v in ib.get("ausentes_por_indicador_setor", {}).items() if v}
    L += [", ".join(f"`{k}`: {v}" for k, v in aus.items()) or "nenhum", ""]
    ausb = {k: v for k, v in ib.get("ausentes_por_indicador_bairro", {}).items() if v}
    L += ["Indicadores nulos por bairro (de " + str(ib.get("bairros_salvador")) + " bairros de Salvador): " +
          (", ".join(f"`{k}`: {v}" for k, v in ausb.items()) or "nenhum") + ".", ""]

    L += ["### Outliers e pontos de atenção", "",
          "- A variância do rendimento do responsável (V06005) em Beiru/Tancredo Neves é muito alta (≈3,4×10⁹), "
          "o que indica um rendimento extremo isolado. Por isso a **mediana** (R$ 1.212) é mais representativa que a média nos dois bairros.",
          "- Setores com renda média muito alta em Pernambués (máx. > R$ 30 mil) puxam a média do bairro para cima. "
          "O IEVS usa winsorização p5–p95 antes do min-max.",
          "- Os percentuais do entorno usam como base os domicílios em setores pesquisados no entorno (V05000), que inclui \"não declarado\".", ""]

    L += ["## 4. EPE: verificações", "",
          f"- Linhas totais: {ep.get('linhas_total'):,}; período {ep.get('periodo')}; UFs: {ep.get('ufs')}.",
          f"- Residencial BA: {ep.get('linhas_residencial_BA')} linhas; consumo nulo: {ep.get('nulos_consumo_residencial_BA')}; "
          f"consumidores nulos: {ep.get('nulos_consumidores_residencial_BA')}; consumo negativo: {ep.get('negativos_residencial_BA')}.",
          f"- Tratamento: {ep.get('tratamento_nulos')}.",
          "- Dupla contagem: verificado que não há linhas `TOTAL` na subclasse residencial. As linhas são folhas (subclasse × tensão × faixa), por isso a soma é válida.",
          f"- Anos incompletos excluídos: BA {ep.get('anos_incompletos_BA')}, BR {ep.get('anos_incompletos_BR')}.",
          "- Regra de escala: o ETL **falha** se algum indicador da EPE for associado a bairro ou setor.", ""]

    L += ["## 5. IPEA", ""]
    if ip.get("status") == "ok":
        L += [f"- Arquivo(s): {', '.join(ip.get('arquivos', []))}; linhas lidas: {ip.get('linhas_lidas')}; linhas de interesse: {ip.get('linhas_foco')}.",
              f"- Territórios: {', '.join(ip.get('territorios_foco', []))}.",
              f"- Valores fora do intervalo [0,1]: {ip.get('fora_do_intervalo_0_1')}.", ""]
    else:
        L += ["- **Pendente:** a exportação manual do IVS ainda não foi feita. O painel mostra o IVS como indisponível.", ""]

    L += ["## 6. IEVS (exploratório)", "",
          f"- Bairros elegíveis: {iv.get('bairros_elegiveis')} (população ≥ {iv.get('pop_min')} e sem ausências); "
          f"excluídos: {len(iv.get('bairros_excluidos', []))}.",
          f"- Setores válidos: {iv.get('setores_validos')}; sem dados completos: {len(iv.get('setores_sem_dados', []))}.",
          f"- Menor correlação de Spearman entre o ranking base e os 11 cenários alternativos: "
          f"bairros {min(iv.get('spearman_vs_base_bairros', {0: 0}).values())}, setores {min(iv.get('spearman_vs_base_setores', {0: 0}).values())}.", ""]

    L += ["## 7. Integridade do banco (pré-carga)", "",
          f"- Territórios: {len(ter)} ({', '.join(f'{k}: {v}' for k, v in ter.tipo.value_counts().items())}).",
          f"- Indicadores: {len(ind)}; observações: {len(obs):,}.",
          "- Chave única (território, indicador, fonte, ano) verificada; todas as FKs foram resolvidas antes da carga.",
          f"- Valores nulos em `observacoes.valor`: {int(obs.valor.isna().sum())} (nulos não são carregados)."]
    (DOCS / "relatorio_qualidade.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("docs/relatorio_qualidade.md gerado")


if __name__ == "__main__":
    main()
