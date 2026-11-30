"""Pacote de evidências: estrutura, hashes e conferência.

Uso, a partir da raiz do projeto:
    python -X utf8 harness/evidencias.py criar <pasta-do-pacote>
    python -X utf8 harness/evidencias.py nova-coleta <pasta-do-pacote> <nome-curto>
    python -X utf8 harness/evidencias.py hashes <pasta-do-pacote>
    python -X utf8 harness/evidencias.py conferir <pasta-do-pacote>

criar        cria o pacote com README.md, DIARIO.md e SHA256SUMS.txt vazio
nova-coleta  cria a próxima pasta numerada (01_..., 02_...) para uma coleta nova
hashes       recalcula o SHA256SUMS.txt de todos os arquivos do pacote
conferir     confere cada arquivo contra o SHA256SUMS.txt e lista divergências

O SHA256SUMS.txt usa o formato do sha256sum (hash, espaço, asterisco, caminho),
com fim de linha LF, e pode ser conferido também com `sha256sum -c`.
"""
import hashlib
import re
import sys
from pathlib import Path

SOMAS = "SHA256SUMS.txt"

README = """# Pacote de evidências

Cada procedimento do trabalho tem uma pasta numerada, na ordem em que foi feito.
Uma coleta congelada nunca é editada: uma coleta nova cria uma pasta nova.
Todos os arquivos estão identificados por SHA-256 em `SHA256SUMS.txt`.

Conferir: `sha256sum -c SHA256SUMS.txt` ou `python -X utf8 harness/evidencias.py conferir <pasta>`.
"""

DIARIO = """# Diário do pacote

| # | Procedimento | Base no plano do trabalho | Evidência (pasta e arquivo) | Resultado |
|---|---|---|---|---|
"""


def arquivos(pacote):
    return sorted(p for p in pacote.rglob("*") if p.is_file() and p.name != SOMAS)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def criar(pacote):
    pacote.mkdir(parents=True, exist_ok=True)
    for nome, conteudo in (("README.md", README), ("DIARIO.md", DIARIO)):
        alvo = pacote / nome
        if not alvo.exists():
            alvo.write_text(conteudo, encoding="utf-8", newline="\n")
    hashes(pacote)
    print(f"Pacote criado em {pacote}")


def nova_coleta(pacote, nome):
    nums = [int(m.group(1)) for d in pacote.iterdir() if d.is_dir() and (m := re.match(r"(\d+)_", d.name))]
    proximo = max(nums, default=0) + 1
    slug = re.sub(r"[^a-z0-9]+", "_", nome.lower()).strip("_")
    pasta = pacote / f"{proximo:02d}_{slug}"
    pasta.mkdir()
    print(pasta)


def hashes(pacote):
    linhas = [f"{sha256(p)} *{p.relative_to(pacote).as_posix()}" for p in arquivos(pacote)]
    (pacote / SOMAS).write_text("\n".join(linhas) + ("\n" if linhas else ""), encoding="utf-8", newline="\n")
    print(f"{len(linhas)} arquivo(s) registrados em {SOMAS}")


def conferir(pacote):
    registro = {}
    for ln in (pacote / SOMAS).read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, caminho = ln.split(" ", 1)
            registro[caminho.lstrip("*")] = h
    atuais = {p.relative_to(pacote).as_posix(): p for p in arquivos(pacote)}
    problemas = []
    for caminho, h in registro.items():
        if caminho not in atuais:
            problemas.append(f"ausente: {caminho}")
        elif sha256(atuais[caminho]) != h:
            problemas.append(f"alterado: {caminho}")
    problemas += [f"sem hash: {c}" for c in atuais if c not in registro]
    print("\n".join(problemas) if problemas else f"OK: {len(registro)} arquivo(s) conferem")
    sys.exit(1 if problemas else 0)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, pacote = sys.argv[1], Path(sys.argv[2]).resolve()
    if cmd == "criar":
        criar(pacote)
    elif cmd == "nova-coleta" and len(sys.argv) > 3:
        nova_coleta(pacote, sys.argv[3])
    elif cmd == "hashes":
        hashes(pacote)
    elif cmd == "conferir":
        conferir(pacote)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
