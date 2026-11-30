"""Acrescenta ao perfil de um trabalho os campos novos de uma versão mais nova do harness.

Uso:
    python -X utf8 mesclar_perfil.py <perfil-do-trabalho> <perfil-novo-do-kit> [--gravar]

Nunca altera um valor que já existe no perfil do trabalho: só acrescenta os campos
que faltam e mostra quais são. Sem --gravar, só mostra.
"""
import json
import sys
from pathlib import Path


def faltantes(atual, novo, prefixo=""):
    saida = []
    for k, v in novo.items():
        if k not in atual:
            saida.append((prefixo + k, v))
            atual[k] = v
        elif isinstance(v, dict) and isinstance(atual[k], dict) and k not in ("respostas",):
            saida += faltantes(atual[k], v, prefixo + k + ".")
    return saida


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    trabalho, kit = Path(sys.argv[1]), Path(sys.argv[2])
    atual = json.loads(trabalho.read_text(encoding="utf-8"))
    novos = faltantes(atual, json.loads(kit.read_text(encoding="utf-8")))
    if not novos:
        print("Perfil já tem todos os campos da versão nova.")
        return
    print("Campos novos do perfil:")
    for k, v in novos:
        print(f"- {k}: {json.dumps(v, ensure_ascii=False)[:100]}")
    if "--gravar" in sys.argv:
        trabalho.write_text(json.dumps(atual, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        print("Perfil atualizado.")


if __name__ == "__main__":
    main()
