"""Regras de texto compartilhadas pelos hooks e pelo loop de diagramação.

Os hooks aplicam estas regras a cada edição; o loop aplica as mesmas regras a
todos os arquivos .tex a cada verificação, para que nada escape quando a edição
for feita por script ou por outra ferramenta.
"""
import json
import re
from pathlib import Path

PADRAO_CITE = re.compile(
    r"\\(?:[Cc]ite(?!style)[a-zA-Z]*|[Pp]arencite|[Tt]extcite|[Ff]ootcite[a-z]*|[Aa]utocite|smartcite|supercite|fullcite|footfullcite)"
    r"\*?(?:\[[^\]]*\]){0,2}\{([^}]+)\}")


def carregar_perfil(raiz):
    p = Path(raiz) / "harness" / "perfil.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def sem_comentarios(texto):
    return re.sub(r"(?<!\\)%.*", "", texto)


def chaves_bibliografia(raiz, perfil):
    chaves = set()
    for arq in perfil.get("fontes_de_chaves", []):
        p = Path(raiz) / arq
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8", errors="replace")
        if p.suffix == ".tex":
            s = sem_comentarios(s)
        chaves |= set(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", s))
        chaves |= set(re.findall(r"^@\w+\{\s*([^,\s]+)\s*,", s, re.M))
    return chaves


def chaves_citadas(texto):
    citadas = set()
    for m in PADRAO_CITE.finditer(sem_comentarios(texto)):
        citadas |= {k.strip() for k in m.group(1).split(",") if k.strip()}
    return citadas


def linha_de(texto, padrao, flags=0):
    m = re.search(padrao, texto, flags)
    return texto.count("\n", 0, m.start()) + 1 if m else None


def analisar_texto(texto, rel, perfil, chaves_conhecidas=None):
    """Devolve (bloqueios, alertas) para um trecho ou arquivo .tex."""
    regras = perfil.get("regras_texto", {})
    bloqueios, alertas = [], []

    isento = any(rel.startswith(p) for p in regras.get("traco_duplo_isento_em", []))
    if regras.get("proibir_traco_duplo", False) and not isento:
        n = linha_de(texto.replace("-{}-", "    "), r"(?<!\{)--+")
        if n:
            bloqueios.append(f"contém '--' (linha {n}; use vírgula, dois-pontos, parênteses ou 'entre X e Y'; opção de linha de comando vai como -{{}}-)")
    if regras.get("proibir_travessao", False):
        n = linha_de(texto, "[\u2013\u2014]")
        if n:
            bloqueios.append(f"contém travessão (linha {n})")
    if regras.get("proibir_footnote", False):
        n = linha_de(texto, r"\\footnote(?:mark|text)?\b")
        if n:
            bloqueios.append(f"contém \\footnote (linha {n}; a informação vai para o corpo do texto)")

    if chaves_conhecidas:
        faltando = sorted(chaves_citadas(texto) - chaves_conhecidas)
        if faltando:
            bloqueios.append("cita chave inexistente na bibliografia: " + ", ".join(faltando))

    limpo = sem_comentarios(texto)
    idioma = perfil.get("idioma", "pt")
    for expr in regras.get("expressoes_a_evitar", []) + regras.get("expressoes_por_idioma", {}).get(idioma, []):
        n = linha_de(limpo, expr, re.I)
        if n:
            alertas.append(f"expressão a evitar /{expr}/ (linha {n})")
    for expr in regras.get("padroes_de_data_execucao", []):
        n = linha_de(limpo, expr)
        if n:
            alertas.append(f"possível data ou horário de execução /{expr}/ (linha {n})")
    return bloqueios, alertas


def resolver(raiz, caminhos):
    return [Path(p) if Path(p).is_absolute() else Path(raiz) / p for p in caminhos]


def dentro_de(caminho, pastas):
    try:
        c = str(Path(caminho).resolve()).lower().replace("\\", "/")
    except OSError:
        return False
    for p in pastas:
        q = str(Path(p).resolve()).lower().replace("\\", "/").rstrip("/")
        if c == q or c.startswith(q + "/"):
            return True
    return False


def citado_em_comando(cmd, pastas):
    """Indica se o comando de terminal menciona uma das pastas (pelo nome ou pelo caminho)."""
    texto = cmd.replace("\\", "/").lower()
    for p in pastas:
        nome = Path(p).name.lower()
        completo = str(p).replace("\\", "/").lower()
        if (nome and re.search(rf"(^|[\s/\"'=]){re.escape(nome)}([\s/\"']|$)", texto)) or completo in texto:
            return True
    return False
