"""Procura frases quase iguais no texto (conteúdo duplicado).

Uso, a partir da raiz do projeto:
    python -X utf8 harness/duplicatas.py            # limiar padrão 0,6
    python -X utf8 harness/duplicatas.py --limiar 0.5

Compara frases de 12 palavras ou mais pelo índice de Jaccard sobre
sequências de 5 palavras. Os arquivos vêm de 'arquivos_de_texto' no perfil
(padrões glob); sem esse campo, usa secoes/**/*.tex e apendices/*.tex.
"""
import argparse
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def limpa(t):
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(ref|eqref|label|citep|citet|cite|citeonline)\{[^}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[{}~\\$&]", " ", t)
    return re.sub(r"\s+", " ", t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limiar", type=float, default=0.6)
    args = ap.parse_args()
    perfil = json.loads((RAIZ / "harness" / "perfil.json").read_text(encoding="utf-8"))
    padroes = perfil.get("arquivos_de_texto", ["secoes/**/*.tex", "apendices/*.tex"])
    arquivos = sorted({p for g in padroes for p in RAIZ.glob(g) if p.is_file()})

    frases = []
    for arq in arquivos:
        for f in re.split(r"(?<=[.;:])\s+", limpa(arq.read_text(encoding="utf-8"))):
            w = re.findall(r"\w+", f.lower())
            if len(w) >= 12:
                frases.append((arq.relative_to(RAIZ).as_posix(), f.strip(), {tuple(w[i:i + 5]) for i in range(len(w) - 4)}))

    achados = []
    for i in range(len(frases)):
        for j in range(i + 1, len(frases)):
            a, b = frases[i][2], frases[j][2]
            if not a or not b:
                continue
            jac = len(a & b) / len(a | b)
            if jac >= args.limiar:
                achados.append((jac, frases[i], frases[j]))

    achados.sort(key=lambda x: -x[0])
    for jac, a, b in achados:
        print(f"{jac:.2f}  {a[0]}  <->  {b[0]}\n  A: {a[1][:160]}\n  B: {b[1][:160]}\n")
    print(f"{len(achados)} par(es) com semelhança >= {args.limiar}")


if __name__ == "__main__":
    main()
