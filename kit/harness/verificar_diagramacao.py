"""Loop de verificação de diagramação.

Compila o documento numa cópia limpa e procura, no log e no PDF:
  falhas  : erros do LaTeX, referências e citações indefinidas, '??' no texto,
            linhas que estouram a margem (Overfull acima do limiar), palavras
            fora da área de texto e palavras sobrepostas;
  alertas : Underfull com badness 10000, páginas com grande espaço em branco
            antes de um elemento flutuante, figura ou tabela distante da
            primeira citação, mudança no número de páginas.

Uso, a partir da raiz do projeto:
    python -X utf8 harness/verificar_diagramacao.py            # compila e verifica
    python -X utf8 harness/verificar_diagramacao.py --pdf X.pdf # só verifica um PDF pronto
    python -X utf8 harness/verificar_diagramacao.py --copiar-pdf DESTINO.pdf

Saída em harness/saida/: relatorio.md, relatorio.json e, em inspecionar/,
as páginas apontadas renderizadas para inspeção visual. Código de saída 0
quando não há falhas e 1 quando há.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HARNESS = RAIZ / "harness"
sys.path.insert(0, str(HARNESS))
SAIDA = HARNESS / "saida"
CM = 28.3465


def perfil():
    return json.loads((HARNESS / "perfil.json").read_text(encoding="utf-8"))


def pdftotext_poppler(cfg):
    """Devolve um pdftotext do Poppler (o do Xpdf não tem -bbox)."""
    candidatos = [cfg.get("pdftotext")] if cfg.get("pdftotext") else []
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for nome in ("pdftotext.exe", "pdftotext"):
            if (Path(d) / nome).is_file():
                candidatos.append(str(Path(d) / nome))
    candidatos += [r"C:\Program Files\MiKTeX\miktexind\pdftotext.exe",
                   "/usr/bin/pdftotext", "/opt/homebrew/bin/pdftotext", "/usr/local/bin/pdftotext"]
    for c in candidatos:
        try:
            r = subprocess.run([c, "-v"], capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            continue
        if b"Poppler" in (r.stdout + r.stderr):
            return c
    return None


def rodar(cmd, cwd, timeout=900):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=timeout,
                          shell=isinstance(cmd, str))


# === Compilação em cópia limpa ===

def copiar_fontes(destino, cfg=None):
    if destino.exists():
        shutil.rmtree(destino)
    destino.mkdir(parents=True)
    sensiveis = tuple(Path(p).as_posix().rstrip("/") + "/" for p in (cfg or {}).get("dados_sensiveis", [])
                      if not Path(p).is_absolute())
    r = rodar(["git", "ls-files", "-co", "--exclude-standard", "-z"], RAIZ)
    if r.returncode == 0 and r.stdout:
        arquivos = [a for a in r.stdout.decode("utf-8").split("\0") if a]
    else:
        arquivos = [p.relative_to(RAIZ).as_posix() for p in RAIZ.rglob("*") if p.is_file()]
    for a in arquivos:
        if a.startswith(("harness/saida/", ".git/") + sensiveis):
            continue
        origem = RAIZ / a
        if origem.is_file():
            alvo = destino / a
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(origem, alvo)


def compilar(cfg):
    build = SAIDA / "build"
    copiar_fontes(build, cfg)
    principal = Path(cfg["arquivo_principal"]).stem
    try:
        miktex = b"MiKTeX" in subprocess.run(["pdflatex", "--version"], capture_output=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        miktex = False
    for passo in cfg.get("compilacao", ["pdflatex -interaction=nonstopmode {principal}.tex",
                                         "bibtex {principal}",
                                         "pdflatex -interaction=nonstopmode {principal}.tex",
                                         "pdflatex -interaction=nonstopmode {principal}.tex"]):
        cmd = passo.format(principal=principal)
        if cmd.startswith(("bibtex", "biber")):
            # escolhe o motor pelo que o documento pediu: .bcf (biblatex) pede biber; \bibdata pede bibtex
            aux = build / f"{principal}.aux"
            if (build / f"{principal}.bcf").exists():
                cmd = f"biber {principal}"
            elif aux.exists() and "\\bibdata" in aux.read_text(encoding="utf-8", errors="replace"):
                cmd = f"bibtex {principal}"
            else:
                continue
        if miktex and cmd.split()[0] in ("pdflatex", "xelatex", "lualatex"):
            # sem o instalador do MiKTeX, pacote ausente vira erro no log em vez de travar esperando uma janela
            cmd = cmd.replace(cmd.split()[0], cmd.split()[0] + " --disable-installer", 1)
        rodar(cmd, build)
    return build / f"{principal}.pdf", build / f"{principal}.log"


# === Log do LaTeX ===

def analisar_log(log, limiar):
    falhas, alertas = [], []
    if not log or not log.exists():
        return falhas, alertas
    texto = log.read_text(encoding="latin-1", errors="replace")
    arquivo = "?"
    linhas = texto.splitlines()
    for i, ln in enumerate(linhas):
        for m in re.finditer(r"\(\.?/?([\w./-]+\.tex)", ln):
            arquivo = m.group(1)
        if ln.startswith("! "):
            falhas.append(f"Erro do LaTeX em {arquivo}: {ln[2:].strip()}")
        m = re.search(r"Overfull \\[hv]box \(([\d.]+)pt too (wide|high)\).*?lines? (\d+)", ln)
        if m and float(m.group(1)) > limiar:
            falhas.append(f"Overfull de {m.group(1)}pt em {arquivo}, linha {m.group(3)}")
        m = re.search(r"Underfull \\hbox \(badness 10000\).*?lines? (\d+)", ln)
        if m:
            alertas.append(f"Underfull (badness 10000) em {arquivo}, linha {m.group(1)}")
        m = re.search(r"(Reference|Citation) [`'](.+?)' on page (\d+) undefined", ln)
        if m:
            tipo = "Referência" if m.group(1) == "Reference" else "Citação"
            falhas.append(f"{tipo} indefinida '{m.group(2)}' na página {m.group(3)}")
        if "Float too large" in ln:
            falhas.append(f"Elemento flutuante maior que a página em {arquivo}")
        if "Missing character" in ln:
            alertas.append(f"Caractere ausente na fonte: {ln.strip()}")
    return falhas, list(dict.fromkeys(alertas))


# === PDF: geometria das palavras ===

def palavras_por_pagina(pdf, exe):
    r = rodar([exe, "-bbox", "-enc", "UTF-8", str(pdf), "-"], RAIZ)
    xml = r.stdout.decode("utf-8", "replace")
    paginas = []
    for m in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', xml, re.S):
        larg, alt = float(m.group(1)), float(m.group(2))
        ws = [(float(a), float(b), float(c), float(d), html.unescape(t))
              for a, b, c, d, t in re.findall(
                  r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',
                  m.group(3))]
        paginas.append((larg, alt, ws))
    return paginas


def rotacoes(pdf, exe_pdftotext):
    """Rotação de cada página, lida pelo pdfinfo do mesmo Poppler (páginas giradas pelo pdflscape)."""
    pasta = Path(exe_pdftotext).parent
    exe = next((str(pasta / n) for n in ("pdfinfo.exe", "pdfinfo") if (pasta / n).is_file()), "pdfinfo")
    r = rodar([exe, "-f", "1", "-l", "100000", str(pdf)], RAIZ)
    saida = r.stdout.decode("utf-8", "replace")
    return {int(m.group(1)): int(m.group(2)) for m in re.finditer(r"Page\s+(\d+)\s+rot:\s+(\d+)", saida)}


def formatos_especiais(paginas, rot=None):
    """Páginas em paisagem, giradas ou com tamanho diferente do mais comum (A3, pranchas, slides)."""
    rot = rot or {}
    tamanhos = Counter((round(l), round(a)) for l, a, _ in paginas)
    padrao = tamanhos.most_common(1)[0][0] if tamanhos else None
    return {n for n, (l, a, _) in enumerate(paginas, 1)
            if l > a or (round(l), round(a)) != padrao or rot.get(n, 0) % 180 != 0}


def checar_geometria(paginas, cfg, rot=None):
    falhas, marcadas, alertas = [], set(), []
    mg = cfg.get("margens_cm", {"esquerda": 3, "direita": 2, "superior": 3, "inferior": 2})
    tol = cfg.get("tolerancia_margem_pt", {})
    tol_h, tol_v = tol.get("horizontal", 5), tol.get("inferior", 8)
    isentas = set(cfg.get("paginas_isentas_de_margem", []))
    lim_sob = cfg.get("limiar_sobreposicao", 0.3)
    especiais = formatos_especiais(paginas, rot)
    if especiais:
        lista = sorted(especiais)
        alertas.append(f"{len(lista)} página(s) em formato especial (paisagem, tamanho diferente ou slides), fora da checagem "
                       f"de margem; conferir visualmente: {', '.join(map(str, lista[:20]))}{' ...' if len(lista) > 20 else ''}")
        marcadas |= especiais
    for n, (larg, alt, ws) in enumerate(paginas, 1):
        if n not in isentas and n not in especiais:
            x0, x1 = mg["esquerda"] * CM - tol_h, larg - mg["direita"] * CM + tol_h
            y1 = alt - mg["inferior"] * CM + tol_v
            # número de página no rodapé é permitido
            fora = [w for w in ws if (w[0] < x0 or w[2] > x1 or w[3] > y1) and not (w[4].isdigit() and w[1] > y1 - tol_v)]
            if fora:
                exemplos = ", ".join(f"'{w[4]}'" for w in fora[:4])
                falhas.append(f"Página {n}: {len(fora)} palavra(s) fora da área de texto ({exemplos})")
                marcadas.add(n)
        ordem = sorted(ws, key=lambda w: w[1])
        achados = []
        for i, a in enumerate(ordem):
            for b in ordem[i + 1:]:
                if b[1] >= a[3]:
                    break
                ix = min(a[2], b[2]) - max(a[0], b[0])
                iy = min(a[3], b[3]) - max(a[1], b[1])
                if ix <= 0 or iy <= 0 or (len(a[4]) <= 1 and len(b[4]) <= 1):
                    continue
                menor = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])) or 1
                if ix * iy / menor > lim_sob and (a[4], a[0], a[1]) != (b[4], b[0], b[1]):
                    achados.append(f"'{a[4]}' x '{b[4]}'")
        if achados:
            falhas.append(f"Página {n}: {len(achados)} sobreposição(ões) de texto ({', '.join(achados[:4])})")
            marcadas.add(n)
    return falhas, marcadas, alertas


def checar_texto(paginas):
    falhas, marcadas = [], set()
    for n, (_, _, ws) in enumerate(paginas, 1):
        if any("??" in w[4] for w in ws):
            falhas.append(f"Página {n}: '??' no texto (remissão ou citação quebrada)")
            marcadas.add(n)
    return falhas, marcadas


TOKEN_TECNICO = re.compile(
    r"[\w.@~-]*(/[\w.@~-]*)+|[\w.-]*\.(json|md|tex|js|ts|tsx|py|html|png|jpg|txt|ya?ml|toml|csv|pdf|sh|ps1|lock)\b")


def checar_quebras(paginas, cfg):
    """Nome de arquivo, caminho ou endereço partido entre duas linhas sem hífen de separação silábica."""
    alertas, marcadas = [], set()
    inicio = cfg.get("primeira_pagina_textual", 1)
    for n, (_, _, ws) in enumerate(paginas, 1):
        if n < inicio:
            continue
        for a, b in zip(ws, ws[1:]):
            nova_linha = b[1] > a[3] - 1 and b[0] < a[0]
            if not nova_linha or a[4].endswith(("-", ",", ".", ";", ":", ")")):
                continue
            parte_a = a[4].lstrip("(")
            fragmento = re.search(r"[/._@-]", parte_a) or b[4].startswith("/")
            junto = (parte_a + b[4]).strip("(),.;:")
            # o TeX nunca quebra palavra comum sem hífen; um nome técnico cortado entre duas letras é quebra indevida,
            # mesmo quando o nome continua por mais de uma linha e o trecho ainda não mostra a extensão
            corte_sem_hifen = (re.search(r"[/._@-]", parte_a[:-1]) and parte_a[-1:].isalnum() and b[4][:1].islower())
            if fragmento and ((TOKEN_TECNICO.fullmatch(junto) and not TOKEN_TECNICO.fullmatch(parte_a.rstrip(",.;:)")))
                              or corte_sem_hifen):
                meio = parte_a[-1:].isalnum() and b[4][:1].isalnum()
                tipo = "partido no meio de um nome" if meio else "partido num separador (/ . - _)"
                alertas.append(f"Página {n}: '{a[4]}' + '{b[4]}', nome técnico {tipo}")
                marcadas.add(n)
    return alertas, marcadas


# === PDF: espaço em branco e distância dos flutuantes ===

def texto_paginas(pdf, total, exe):
    r = rodar([exe, "-layout", "-enc", "UTF-8", str(pdf), "-"], RAIZ)
    partes = r.stdout.decode("utf-8", "replace").split("\f")
    return (partes + [""] * total)[:total]


def renderizar(pdf, pasta, dpi, primeira=None, ultima=None):
    pasta.mkdir(parents=True, exist_ok=True)
    cmd = ["pdftoppm", "-r", str(dpi), "-gray", "-png"]
    if primeira:
        cmd += ["-f", str(primeira), "-l", str(ultima or primeira)]
    rodar(cmd + [str(pdf), str(pasta / "pg")], RAIZ)
    return sorted(pasta.glob("pg-*.png"))


def checar_espacos(pdf, textos, cfg):
    alertas, marcadas = [], set()
    try:
        from PIL import Image
    except ImportError:
        return ["Pillow ausente: verificação de espaços em branco ignorada"], marcadas
    pasta = SAIDA / "miniaturas"
    if pasta.exists():
        shutil.rmtree(pasta)
    imgs = renderizar(pdf, pasta, 30)
    inicio = cfg.get("primeira_pagina_textual", 1)
    for n, f in enumerate(imgs, 1):
        if n < inicio or n >= len(imgs):
            continue
        im = Image.open(f).convert("L")
        w, h = im.size
        corpo = im.crop((0, int(h * 0.06), w, int(h * 0.90)))
        px, (bw, bh) = corpo.load(), corpo.size
        ultima = 0
        for y in range(bh):
            if any(px[x, y] < 200 for x in range(0, bw, 2)):
                ultima = y
        ocupacao = ultima / bh
        linhas = [l.strip() for l in (textos[n] if n < len(textos) else "").splitlines()
                  if l.strip() and not l.strip().isdigit()]
        proxima = linhas[0] if linhas else ""
        nova_secao = re.match(cfg.get("inicio_de_secao", INICIO_SECAO), proxima, re.I)
        if ocupacao < cfg.get("ocupacao_minima", 0.70) and not nova_secao:
            alertas.append(f"Página {n}: só {ocupacao:.0%} ocupada, e a seguinte continua a seção ('{proxima[:50]}')")
            marcadas.add(n)
    return alertas, marcadas


INICIO_SECAO = (r"^(\d+(\.\d+)*\s+\S|ap[êe]ndice|anexo|refer[êe]ncias|resumo|abstract|agradecimentos|"
                r"dedicat[óo]ria|ep[íi]grafe|sum[áa]rio|lista|gloss[áa]rio|[íi]ndice|folha de aprova)")


def citados(texto, tipo):
    """Números citados em 'Tabela 3', 'Tabelas 6 e 7', 'Figuras 25 a 27', 'Tabelas 4, 5 e 6'."""
    nums = set()
    texto = re.sub(r"\s+", " ", texto)
    for m in re.finditer(rf"\b{tipo}s? (\d+(?:(?:, | e | a | até )\d+)*)(?!\d|:)", texto):
        partes = re.split(r"(, | e | a | até )", m.group(1))
        anterior = None
        for i in range(0, len(partes), 2):
            n = int(partes[i])
            if anterior is not None and partes[i - 1].strip() in ("a", "até"):
                nums.update(range(anterior, n + 1))
            nums.add(n)
            anterior = n
    return nums


def checar_distancia(textos, cfg):
    alertas, marcadas = [], set()
    inicio = cfg.get("primeira_pagina_textual", 1) - 1
    for tipo in cfg.get("tipos_flutuantes", ["Figura", "Tabela", "Quadro"]):
        for k in range(1, 200):
            # legenda de verdade, e não a linha da lista de figuras ou tabelas (que termina em pontilhado e número)
            leg = [i for i in range(inicio, len(textos))
                   if re.search(rf"^\s*{tipo} {k}\s*[:–—-](?!.*(?:\.\s*){{3,}}\d+\s*$).*$", textos[i], re.M)]
            if not leg:
                continue
            c = leg[0]
            sem_legenda = lambda t: re.sub(rf"^\s*{tipo} {k}\s*[:–—-].*$", "", t, flags=re.M)
            cit = [i for i in range(inicio, len(textos)) if k in citados(sem_legenda(textos[i]), tipo)]
            if not cit:
                alertas.append(f"{tipo} {k} (página {c + 1}) não é citada no texto")
                continue
            antes = [i for i in cit if i <= c]
            ref = max(antes) if antes else min(cit)
            if abs(c - ref) > cfg.get("distancia_maxima_paginas", 1):
                alertas.append(f"{tipo} {k}: legenda na página {c + 1}, citação mais próxima na {ref + 1}")
                marcadas.add(c + 1)
    return alertas, marcadas


# === Fontes .tex: regras de texto, referências e siglas ===

def checar_fontes(cfg):
    """Aplica a todos os .tex as mesmas regras dos hooks, para pegar edições feitas por script."""
    import regras_texto as rt
    falhas, alertas = [], []
    ignorar = ("harness/", ".claude/", ".git/", "build/") + tuple(
        Path(p).as_posix().rstrip("/") + "/" for p in cfg.get("dados_sensiveis", []) if not Path(p).is_absolute())
    arquivos = sorted(p for p in RAIZ.rglob("*.tex") if not p.relative_to(RAIZ).as_posix().startswith(ignorar))
    chaves = rt.chaves_bibliografia(RAIZ, cfg)
    citadas, textos = set(), {}
    for p in arquivos:
        rel = p.relative_to(RAIZ).as_posix()
        texto = p.read_text(encoding="utf-8", errors="replace")
        textos[rel] = texto
        citadas |= rt.chaves_citadas(texto)
        if rel in [Path(f).as_posix() for f in cfg.get("fontes_de_chaves", [])]:
            continue
        bloqueios, avisos = rt.analisar_texto(texto, rel, cfg, chaves or None)
        falhas += [f"{rel}: {b}" for b in bloqueios]
        alertas += [f"{rel}: {a}" for a in avisos]

    # ABN-07: referência na lista sem citação no texto
    if chaves and citadas:
        sobrando = sorted(chaves - citadas)
        if sobrando:
            alertas.append(f"{len(sobrando)} referência(s) na lista sem citação no texto: {', '.join(sobrando[:10])}"
                           f"{' ...' if len(sobrando) > 10 else ''}")

    # ESC-11: siglas listadas e siglas usadas
    listadas = set()
    for texto in textos.values():
        for bloco in re.findall(r"\\begin\{siglas\}(.*?)\\end\{siglas\}", texto, re.S) + \
                     re.findall(r"Lista de Abreviaturas.*?\\begin\{description\}(.*?)\\end\{description\}", texto, re.S | re.I):
            listadas |= set(re.findall(r"\\item\[([^\]]+)\]", bloco))
    if listadas:
        # só o corpo do documento: o preâmbulo tem nomes como HTML em \definecolor
        corpo = "\n".join(t.split("\\begin{document}", 1)[-1] for r, t in textos.items() if "siglas" not in r.lower())
        corpo = rt.sem_comentarios(corpo)
        corpo = re.sub(r"\\begin\{siglas\}.*?\\end\{siglas\}", " ", corpo, flags=re.S)
        corpo = re.sub(r"\\(cite[a-z]*|ref|eqref|label|url|arquivo|texttt|input|include|includegraphics|bibitem)\*?(\[[^\]]*\])?\{[^}]*\}", " ", corpo)
        usos = {}
        for s in re.findall(r"\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9]{1,7}\b", corpo):
            usos[s] = usos.get(s, 0) + 1
        nao_usadas = sorted(s for s in listadas if usos.get(s, 0) == 0)
        if nao_usadas:
            alertas.append(f"sigla(s) na lista e não usadas no texto: {', '.join(nao_usadas[:10])}")
        romano = re.compile(r"^[IVXLCDM]+$")
        sem_lista = sorted(s for s, n in usos.items() if n >= 3 and s not in listadas and not romano.match(s))
        if sem_lista:
            alertas.append(f"possível(is) sigla(s) usada(s) 3 vezes ou mais e fora da lista: {', '.join(sem_lista[:10])}")
    return falhas, alertas


# === Execução ===

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", help="verificar um PDF pronto, sem compilar")
    ap.add_argument("--log", help="log correspondente ao --pdf")
    ap.add_argument("--copiar-pdf", help="copiar o PDF compilado para este caminho")
    args = ap.parse_args()

    inicio = time.time()
    cfg = perfil()
    SAIDA.mkdir(parents=True, exist_ok=True)
    if args.pdf:
        pdf, log = Path(args.pdf), Path(args.log) if args.log else None
    else:
        pdf, log = compilar(cfg)
    if not pdf.exists():
        print("FALHA: o PDF não foi gerado. Veja o log em", log)
        sys.exit(1)

    falhas, alertas = analisar_log(log, cfg.get("limiar_overfull_pt", 0.5))
    f_fontes, a_fontes = checar_fontes(cfg)
    falhas += f_fontes
    alertas += a_fontes
    exe = pdftotext_poppler(cfg)
    if not exe:
        print("FALHA: nenhum pdftotext do Poppler encontrado (o do Xpdf não serve). Indique o caminho em perfil.json, campo 'pdftotext'.")
        sys.exit(1)
    paginas = palavras_por_pagina(pdf, exe)
    total = len(paginas)
    if total == 0:
        print("FALHA: o PDF não pôde ser lido (0 páginas).")
        sys.exit(1)
    textos = texto_paginas(pdf, total, exe)
    marcadas = set()
    f, m, a_geo = checar_geometria(paginas, cfg, rotacoes(pdf, exe))
    falhas += f
    marcadas |= m
    alertas += a_geo
    f, m = checar_texto(paginas)
    falhas += f
    marcadas |= m
    for a, m in (checar_quebras(paginas, cfg), checar_espacos(pdf, textos, cfg), checar_distancia(textos, cfg)):
        alertas += a
        marcadas |= m

    estado_p = SAIDA / "estado.json"
    estado = json.loads(estado_p.read_text(encoding="utf-8")) if estado_p.exists() else {}
    anterior = estado.get("paginas")
    if anterior and anterior != total:
        alertas.append(f"Número de páginas mudou de {anterior} para {total}")

    insp = SAIDA / "inspecionar"
    if insp.exists():
        shutil.rmtree(insp)
    for n in sorted(marcadas)[:cfg.get("max_paginas_inspecao", 12)]:
        for f in renderizar(pdf, insp / f"p{n:03d}", 90, n, n):
            f.rename(insp / f"pagina-{n:03d}.png")
        shutil.rmtree(insp / f"p{n:03d}", ignore_errors=True)

    if args.copiar_pdf:
        Path(args.copiar_pdf).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pdf, args.copiar_pdf)

    ok = not falhas
    rel = {"ok": ok, "paginas": total, "pdf": str(pdf), "falhas": falhas, "alertas": alertas,
           "paginas_para_inspecao": sorted(marcadas)}
    (SAIDA / "relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Verificação de diagramação", "",
          f"- Situação: {'aprovada' if ok else 'reprovada'}",
          f"- Páginas: {total}", f"- Falhas: {len(falhas)}", f"- Alertas: {len(alertas)}", ""]
    md += ["## Falhas", ""] + [f"- {f}" for f in falhas] + ([""] if falhas else ["- nenhuma", ""])
    md += ["## Alertas", ""] + [f"- {a}" for a in alertas] + ([""] if alertas else ["- nenhum", ""])
    md += ["## Páginas para inspeção visual", "",
           ", ".join(map(str, sorted(marcadas))) or "nenhuma",
           "", "Imagens em `harness/saida/inspecionar/`."]
    (SAIDA / "relatorio.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    estado.update({"verificado_em": inicio, "ok": ok, "paginas": total, "arquivos_alterados": []})
    estado_p.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")

    print("\n".join(md))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
