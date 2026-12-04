"""Análises textuais carregadas na tabela `analises`.

Fonte única: docs/relatorio.md. Cada seção "## N. <pergunta>" (perguntas 1-8 da seção 9 do enunciado)
e a seção "## Conclusões" viram uma linha. Tabelas e marcação markdown são removidas: fica só o texto
interpretativo, que a tela Metodologia exibe.
"""
import re

from config import ROOT

DIMENSAO_POR_PERGUNTA = {1: "demografica", 2: "economica", 3: "habitacional", 4: "urbana",
                         5: "socioenergetica", 6: "energetica", 7: "energetica", 8: "socioenergetica"}


def _limpar(bloco):
    linhas = []
    for ln in bloco.splitlines():
        s = ln.strip()
        if not s or s.startswith("|") or s.startswith("###") or s == "---":
            if linhas and linhas[-1] != "":
                linhas.append("")
            continue
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)        # links
        s = re.sub(r"[*`]", "", s)                             # negrito/itálico/código
        s = re.sub(r"^\s*-\s+", "• ", s)
        linhas.append(s)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(linhas)).strip()


def _carregar():
    md = (ROOT / "docs" / "relatorio.md").read_text(encoding="utf-8")
    secoes = re.split(r"^## ", md, flags=re.M)[1:]
    out = []
    for s in secoes:
        titulo, _, corpo = s.partition("\n")
        m = re.match(r"(\d)\.\s+(.*)", titulo.strip())
        if m:
            p = int(m.group(1))
            out.append({"titulo": m.group(2), "descricao": _limpar(corpo), "pergunta": p,
                        "dimensao": DIMENSAO_POR_PERGUNTA[p], "territorio_id": None})
        elif titulo.strip() in ("Conclusões", "Limitações gerais"):
            out.append({"titulo": titulo.strip(), "descricao": _limpar(corpo), "pergunta": None,
                        "dimensao": None, "territorio_id": None})
    return out


ANALISES = _carregar()
