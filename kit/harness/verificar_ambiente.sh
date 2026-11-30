#!/usr/bin/env sh
# Verificação do ambiente do harness (macOS e Linux).
#
# Não depende de Python nem de LaTeX: roda em qualquer sh.
# Uso:
#     sh verificar_ambiente.sh
#
# Mostra o que está instalado, o que falta e como instalar.
# Código de saída 0 quando todos os itens obrigatórios estão presentes; 1 quando falta algum.

SISTEMA=$(uname -s 2>/dev/null)
if [ "$SISTEMA" = "Darwin" ]; then
  GER="brew"
elif command -v apt-get >/dev/null 2>&1; then
  GER="apt"
elif command -v dnf >/dev/null 2>&1; then
  GER="dnf"
else
  GER="outro"
fi

dica() {
  # dica <item>
  case "$GER:$1" in
    brew:python)  echo "brew install python" ;;
    apt:python)   echo "sudo apt-get install python3 python3-pip" ;;
    dnf:python)   echo "sudo dnf install python3 python3-pip" ;;
    *:python)     echo "https://www.python.org/downloads/" ;;
    brew:pillow)  echo "$PY -m pip install --user pillow" ;;
    apt:pillow)   echo "sudo apt-get install python3-pil" ;;
    dnf:pillow)   echo "sudo dnf install python3-pillow" ;;
    *:pillow)     echo "python3 -m pip install --user pillow" ;;
    brew:latex)   echo "brew install --cask mactex-no-gui (ou https://tug.org/mactex/)" ;;
    apt:latex)    echo "sudo apt-get install texlive-latex-extra texlive-lang-portuguese texlive-publishers texlive-bibtex-extra biber latexmk" ;;
    dnf:latex)    echo "sudo dnf install texlive-scheme-medium texlive-abntex2 latexmk biber" ;;
    *:latex)      echo "TeX Live: https://tug.org/texlive/" ;;
    brew:poppler) echo "brew install poppler" ;;
    apt:poppler)  echo "sudo apt-get install poppler-utils" ;;
    dnf:poppler)  echo "sudo dnf install poppler-utils" ;;
    *:poppler)    echo "https://poppler.freedesktop.org/" ;;
    brew:pandoc)  echo "brew install pandoc" ;;
    apt:pandoc)   echo "sudo apt-get install pandoc" ;;
    dnf:pandoc)   echo "sudo dnf install pandoc" ;;
    *:pandoc)     echo "https://pandoc.org/installing.html" ;;
    brew:git)     echo "brew install git" ;;
    apt:git)      echo "sudo apt-get install git" ;;
    dnf:git)      echo "sudo dnf install git" ;;
    *:git)        echo "https://git-scm.com/downloads" ;;
    *:claude)     echo "curl -fsSL https://claude.ai/install.sh | bash (ou https://code.claude.com/docs/en/setup)" ;;
    *:pacotes)    echo "TeX Live: tlmgr install <pacote> (ou o pacote texlive correspondente do sistema)" ;;
  esac
}

FALTAS=0
PENDENTES=""

item() {
  # item <ok 0|1> <nivel> <nome> <versao> <chave-da-dica>
  if [ "$1" = "1" ]; then
    printf '[ok]    %s (%s) %s\n' "$3" "$2" "$4"
  else
    printf '[falta] %s (%s) %s\n' "$3" "$2" "$4"
    PENDENTES="$PENDENTES
- $3: $(dica "$5")"
    [ "$2" = "obrigatório" ] && FALTAS=$((FALTAS + 1))
  fi
}

tem() { command -v "$1" >/dev/null 2>&1; }
linha1() { "$@" 2>&1 | sed -n '1p'; }

echo ""
echo "Verificação do ambiente do harness"
echo "=================================="

# Python 3.10 ou superior
PY=""
for c in python3 python; do
  if tem "$c"; then
    v=$("$c" -c 'import sys;print(sys.version.split()[0])' 2>/dev/null)
    maior=$(echo "$v" | cut -d. -f1); menor=$(echo "$v" | cut -d. -f2)
    if [ -n "$maior" ] && { [ "$maior" -gt 3 ] || { [ "$maior" -eq 3 ] && [ "$menor" -ge 10 ]; }; }; then
      PY="$c"; break
    fi
  fi
done
if [ -n "$PY" ]; then item 1 obrigatório "Python 3.10+" "$v" python; else item 0 obrigatório "Python 3.10+" "" python; fi

# Pillow
if [ -n "$PY" ] && pil=$("$PY" -c 'import PIL;print(PIL.__version__)' 2>/dev/null); then
  item 1 obrigatório "Pillow (Python)" "$pil" pillow
else
  item 0 obrigatório "Pillow (Python)" "" pillow
fi

# LaTeX
MOTORES=""
for m in pdflatex xelatex lualatex; do tem "$m" && MOTORES="$MOTORES $m"; done
if [ -n "$MOTORES" ]; then
  primeiro=$(echo $MOTORES | cut -d' ' -f1)
  item 1 obrigatório "Motor LaTeX" "$MOTORES | $(linha1 "$primeiro" --version)" latex
else
  item 0 obrigatório "Motor LaTeX" "" latex
fi
BIB=""
for b in bibtex biber; do tem "$b" && BIB="$BIB $b"; done
if [ -n "$BIB" ]; then item 1 obrigatório "Bibliografia (bibtex ou biber)" "$BIB" latex; else item 0 obrigatório "Bibliografia (bibtex ou biber)" "" latex; fi
if tem kpsewhich; then item 1 obrigatório "kpsewhich" "" latex; else item 0 obrigatório "kpsewhich" "" latex; fi
if tem latexmk; then item 1 recomendado "latexmk" "" latex; else item 0 recomendado "latexmk" "" latex; fi

# Pacotes LaTeX
if tem kpsewhich; then
  FALTAM=""
  for p in abntex2.cls abntex2cite.sty natbib.sty biblatex.sty tikz.sty pgfplots.sty booktabs.sty tabularx.sty \
           longtable.sty multirow.sty xurl.sty microtype.sty needspace.sty tcolorbox.sty lmodern.sty hyperref.sty \
           geometry.sty enumitem.sty caption.sty newfloat.sty fancyhdr.sty float.sty setspace.sty xcolor.sty brazil.ldf; do
    # no MiKTeX, buscar arquivo ausente pode abrir o instalador e travar: usa tempo-limite quando houver
    if command -v timeout >/dev/null 2>&1; then achado=$(timeout 15 kpsewhich "$p" 2>/dev/null); else achado=$(kpsewhich "$p" 2>/dev/null); fi
    [ -n "$achado" ] || FALTAM="$FALTAM $p"
  done
  if [ -z "$FALTAM" ]; then item 1 obrigatório "Pacotes LaTeX dos modelos" "todos encontrados" pacotes
  else item 0 obrigatório "Pacotes LaTeX dos modelos" "faltam:$FALTAM" pacotes; fi
fi

# Poppler
POPPLER=""
ANTIGO_IFS=$IFS; IFS=:
for d in $PATH; do
  for nome in pdftotext pdftotext.exe; do
    if [ -z "$POPPLER" ] && [ -x "$d/$nome" ] && "$d/$nome" -v 2>&1 | grep -q Poppler; then POPPLER="$d/$nome"; fi
  done
done
IFS=$ANTIGO_IFS
if [ -n "$POPPLER" ]; then
  item 1 obrigatório "pdftotext do Poppler" "$POPPLER" poppler
else
  item 0 obrigatório "pdftotext do Poppler" "" poppler
fi
if tem pdftoppm; then item 1 obrigatório "pdftoppm" "" poppler; else item 0 obrigatório "pdftoppm" "" poppler; fi

# Recomendados e condicionais
if tem git; then item 1 obrigatório "Git (histórico local)" "$(linha1 git --version)" git; else item 0 obrigatório "Git (histórico local)" "" git; fi
if tem pandoc; then item 1 condicional "Pandoc (converter .docx)" "$(linha1 pandoc --version)" pandoc; else item 0 condicional "Pandoc (converter .docx)" "" pandoc; fi
if tem claude; then item 1 recomendado "Claude Code" "$(linha1 claude --version)" claude; else item 0 recomendado "Claude Code" "" claude; fi

if [ -n "$PENDENTES" ]; then
  echo ""
  echo "Como instalar o que falta"
  echo "-------------------------"
  echo "$PENDENTES" | sed '/^$/d'
fi
echo ""
if [ "$FALTAS" -gt 0 ]; then
  echo "Faltam $FALTAS item(ns) obrigatório(s). Instale, abra o terminal de novo e rode esta verificação outra vez."
  exit 1
fi
echo "Ambiente pronto. Comando do Python para os hooks: $PY"
exit 0
