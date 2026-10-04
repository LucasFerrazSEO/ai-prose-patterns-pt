#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ai-prose-patterns-pt: aponta seis construcoes estruturais comuns em texto de IA, em portugues.

Uso:
    python ai_prose_patterns_pt.py arquivo.txt [outro.md ...]   # txt, md ou html
    python ai_prose_patterns_pt.py --texto "trecho aqui"
    cat texto.md | python ai_prose_patterns_pt.py               # le a entrada padrao

E heuristica com falso positivo: cada aviso pede revisao humana. Codigo de saida 0
sempre (a ferramenta nao reprova, so avisa). Biblioteca padrao apenas, Python 3.9+.
"""
import argparse
import html
import re
import sys

PADROES = [
    ("pergunta retórica respondida na hora",
     r"(?:^|[.!?]\s+)([A-ZÀ-Ú][^.?!\n]{0,30}\?)\s+([A-ZÀ-Ú][^.?!\n]{1,45}[.!])", 0),
    ("listagem negativa",
     r"\bN[ãa]o (?:é|e|são) [^.!?\n]{1,50}[.!]\s+N[ãa]o (?:é|e|são) [^.!?\n]{1,50}[.!]", 0),
    ("gerúndio de análise no fim da frase",
     r",\s+(?:reforçando|destacando|evidenciando|ressaltando|sublinhando|demonstrando|refletindo|consolidando)"
     r"\s+(?:a|o|as|os|que|como)\b[^.!?\n]{0,80}[.!]", re.IGNORECASE),
    ("falsa amplitude",
     r"\b(?:de|desde) (?:pequen\w+|micro\w*|iniciante\w*|quem está começando)\b[^.,;!?\n]{0,40}"
     r"\b(?:a|até|ao) (?:grand\w+|especialista\w*|quem já)\b", re.IGNORECASE),
    ("franqueza autocertificada",
     r"\b(?:a resposta honesta|sendo bem honest[oa]|sendo honest[oa]|para ser sincer[oa]|a verdade é que)\b",
     re.IGNORECASE),
    ("fragmentação dramática",
     r"(?:^|(?<=[.!?]))[ \t]*(?:[A-ZÀ-Ú]\w*(?:[ \t]+\w+){0,2}[.!](?:[ \t]+|$)){3,}", 0),
]


def sem_tags(texto):
    texto = re.sub(r"(?is)<(script|style).*?</\1>", " ", texto)
    texto = re.sub(r"(?i)</(h[1-6]|li|summary|dt|th|td|p)>", ".\n", texto)
    return html.unescape(re.sub(r"<[^>]+>", " ", texto))


def analisar(texto):
    if "<" in texto and ">" in texto:
        texto = sem_tags(texto)
    saida = []
    for nome, padrao, flags in PADROES:
        achados = [m.group(0).strip()[:70] for m in re.finditer(padrao, texto, flags | re.MULTILINE)]
        if achados:
            saida.append((nome, len(achados), achados[0]))
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("arquivos", nargs="*")
    ap.add_argument("--texto", default=None)
    a = ap.parse_args()
    entradas = []
    if a.texto is not None:
        entradas.append(("--texto", a.texto))
    for f in a.arquivos:
        try:
            with open(f, encoding="utf-8") as fh:
                entradas.append((f, fh.read()))
        except (OSError, UnicodeDecodeError) as e:
            print(f"ERRO {f}: {e}", file=sys.stderr)
            sys.exit(2)
    if not entradas:
        entradas.append(("stdin", sys.stdin.read()))
    for nome, txt in entradas:
        achados = analisar(txt)
        if not achados:
            print(f"OK {nome}: nenhuma das 6 construções encontrada")
        for n, q, ex in achados:
            print(f"AVISO {nome}: {n} x{q} (ex.: {ex!r})")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    main()
