"""Rodada de trabalho: cópia de segurança, DE/PARA gerado por script e desfazer.

Uso, a partir da raiz do projeto:
    python -X utf8 harness/rodada.py iniciar          # guarda a versão atual de todos os arquivos de texto
    python -X utf8 harness/rodada.py de-para          # tabela DE/PARA do que mudou desde a base
    python -X utf8 harness/rodada.py desfazer ARQUIVO # volta um arquivo à versão da base
    python -X utf8 harness/rodada.py desfazer --tudo  # volta todos os arquivos da rodada
    python -X utf8 harness/rodada.py fechar           # encerra a rodada (apaga a base)

O hook de edição também guarda a versão de cada arquivo antes da primeira
edição da rodada, então a base existe mesmo sem `iniciar`. O `iniciar` serve
para rodadas em que a edição vai ser feita por script.

O DE/PARA completo vai para harness/saida/de_para.md; na tela sai a tabela resumida.
Funciona com ou sem Git; com Git, o histórico de commits continua sendo o registro permanente.
"""
import difflib
import shutil
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RODADA = RAIZ / "harness" / "saida" / "rodada"
BASE = RODADA / "base"
NOVOS = RODADA / "novos.txt"
RELATORIO = RAIZ / "harness" / "saida" / "de_para.md"
EXTENSOES = (".tex", ".bib", ".sty", ".cls", ".md", ".txt")
IGNORAR = ("harness/", ".claude/", ".git/", "build/")


def arquivos_texto():
    for p in RAIZ.rglob("*"):
        rel = p.relative_to(RAIZ).as_posix()
        if p.is_file() and rel.endswith(EXTENSOES) and not rel.startswith(IGNORAR):
            yield rel


def novos():
    return [l for l in NOVOS.read_text(encoding="utf-8").splitlines() if l.strip()] if NOVOS.exists() else []


def iniciar():
    if BASE.exists() and any(BASE.rglob("*")):
        print("Já existe uma rodada aberta. Feche com `fechar` ou desfaça antes de iniciar outra.")
        sys.exit(1)
    n = 0
    for rel in arquivos_texto():
        destino = BASE / rel
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ / rel, destino)
        n += 1
    (RODADA / "inicio.txt").write_text(time.strftime("%Y-%m-%d %H:%M:%S") + "\n", encoding="utf-8")
    print(f"Rodada iniciada: {n} arquivo(s) guardados.")


def ler(p):
    return p.read_text(encoding="utf-8", errors="replace").splitlines() if p.exists() else []


def blocos(rel):
    de, para = ler(BASE / rel), ler(RAIZ / rel)
    m = difflib.SequenceMatcher(a=de, b=para, autojunk=False)
    for tag, i1, i2, j1, j2 in m.get_opcodes():
        if tag != "equal":
            yield i1 + 1, j1 + 1, "\n".join(de[i1:i2]), "\n".join(para[j1:j2])


def curto(t, n=90):
    t = " ".join(t.split())
    return (t[:n] + "…") if len(t) > n else (t or "(vazio)")


def de_para():
    if not BASE.exists() and not NOVOS.exists():
        print("Nenhuma rodada aberta: nada a comparar.")
        return
    arquivos = sorted({p.relative_to(BASE).as_posix() for p in BASE.rglob("*") if p.is_file()} | set(novos()))
    tabela, completo, k = [], ["# DE/PARA da rodada", ""], 0
    for rel in arquivos:
        for linha_de, linha_para, de, para in blocos(rel):
            k += 1
            tabela.append(f"| {k} | `{rel}`, linha {linha_para} | {curto(de)} | {curto(para)} |")
            completo += [f"## {k}. `{rel}`, linha {linha_de} (antes) e {linha_para} (depois)", "",
                         "DE", "", "```latex", de or "(vazio)", "```", "", "PARA", "", "```latex", para or "(vazio)", "```", ""]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(completo) + "\n", encoding="utf-8")
    if not tabela:
        print("Nenhuma mudança desde o início da rodada.")
        return
    print("| # | Arquivo e local | DE | PARA |\n|---|---|---|---|")
    print("\n".join(tabela))
    print(f"\nDE/PARA completo em harness/saida/de_para.md ({k} bloco(s)).")


def desfazer(alvo):
    if alvo == "--tudo":
        alvos = [p.relative_to(BASE).as_posix() for p in BASE.rglob("*") if p.is_file()] if BASE.exists() else []
        for rel in alvos:
            shutil.copy2(BASE / rel, RAIZ / rel)
        for rel in novos():
            (RAIZ / rel).unlink(missing_ok=True)
        print(f"{len(alvos)} arquivo(s) restaurados e {len(novos())} arquivo(s) novos removidos.")
        return
    rel = Path(alvo).as_posix()
    if (BASE / rel).exists():
        shutil.copy2(BASE / rel, RAIZ / rel)
        print(f"Restaurado: {rel}")
    elif rel in novos():
        (RAIZ / rel).unlink(missing_ok=True)
        print(f"Removido (era novo na rodada): {rel}")
    else:
        print(f"{rel} não mudou nesta rodada.")
        sys.exit(1)


def fechar():
    if RODADA.exists():
        shutil.rmtree(RODADA)
    print("Rodada fechada.")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "iniciar":
        iniciar()
    elif cmd == "de-para":
        de_para()
    elif cmd == "desfazer" and len(sys.argv) > 2:
        desfazer(sys.argv[2])
    elif cmd == "fechar":
        fechar()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
