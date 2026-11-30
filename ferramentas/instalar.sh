#!/usr/bin/env sh
# Instala o harness num projeto (macOS e Linux). Não depende de Python.
#
# Uso:
#     sh ferramentas/instalar.sh <pasta> [--modelo <nome>] [--perfil <arquivo>] [--excluir-do-git]
#     sh ferramentas/instalar.sh <pasta> --ativar-hooks
#     sh ferramentas/instalar.sh <pasta> --atualizar [--aplicar]
#     sh ferramentas/instalar.sh <pasta> --desinstalar [--confirmar]
#
# --modelo          copia modelos/<nome>/ para o projeto e usa o perfil do modelo
# --perfil          perfil a usar no lugar do perfil do modelo ou do genérico
# --excluir-do-git  acrescenta os arquivos do harness a .git/info/exclude
# --ativar-hooks    só grava .claude/settings.json com o Python encontrado
# --atualizar       compara os arquivos do kit com os do projeto e lista novos e alterados;
#                   com --aplicar, guarda os antigos em harness/saida/atualizacao-<data>/ e atualiza
#                   (perfil.json e NORMAS_INSTITUICAO.md nunca são substituídos; o perfil só ganha campos novos)
# --desinstalar     lista os arquivos do harness no projeto; com --confirmar, move todos para
#                   harness-removido-<data>/ (nada é apagado)
#
# Na instalação, nunca sobrescreve arquivo existente: lista os conflitos e para.

set -e
RAIZ=$(cd "$(dirname "$0")/.." && pwd)
KIT="$RAIZ/kit"
[ -n "$1" ] || { sed -n '2,22p' "$0"; exit 1; }
mkdir -p "$1"
DEST=$(cd "$1" && pwd); shift
MODELO=""; PERFIL=""; EXCLUIR=0; ATIVAR=0; ATUALIZAR=0; APLICAR=0; DESINSTALAR=0; CONFIRMAR=0
while [ $# -gt 0 ]; do
  case "$1" in
    --modelo) MODELO="$2"; shift 2 ;;
    --perfil) PERFIL="$2"; shift 2 ;;
    --excluir-do-git) EXCLUIR=1; shift ;;
    --ativar-hooks) ATIVAR=1; shift ;;
    --atualizar) ATUALIZAR=1; shift ;;
    --aplicar) APLICAR=1; shift ;;
    --desinstalar) DESINSTALAR=1; shift ;;
    --confirmar) CONFIRMAR=1; shift ;;
    *) echo "Opção desconhecida: $1"; exit 1 ;;
  esac
done

achar_python() {
  for c in python3 python; do
    if command -v "$c" >/dev/null 2>&1; then
      v=$("$c" -c 'import sys;print(sys.version.split()[0])' 2>/dev/null) || v=""
      maior=$(echo "$v" | cut -d. -f1); menor=$(echo "$v" | cut -d. -f2)
      if [ -n "$maior" ] && { [ "$maior" -gt 3 ] || { [ "$maior" -eq 3 ] && [ "$menor" -ge 10 ]; }; }; then
        echo "$c"; return
      fi
    fi
  done
}

gravar_settings() {
  PY=$(achar_python) || PY=""
  HOOK="$DEST/.claude/hooks/harness_hooks.py"
  command -v cygpath >/dev/null 2>&1 && HOOK=$(cygpath -m "$HOOK")
  if [ -n "$PY" ]; then
    sed -e "s#{PYTHON}#$PY#g" -e "s#{HOOK}#$HOOK#g" "$KIT/.claude/settings.modelo.json" > "$DEST/.claude/settings.json"
    rm -f "$DEST/.claude/settings.hooks-pendentes.json"
    echo "Hooks ativos com: $PY"
  else
    sed -e "s#{HOOK}#$HOOK#g" "$KIT/.claude/settings.modelo.json" > "$DEST/.claude/settings.hooks-pendentes.json"
    echo "Python 3.10+ não encontrado: os hooks ficaram em .claude/settings.hooks-pendentes.json."
    echo "Instale o Python e rode de novo com --ativar-hooks."
  fi
}

if [ "$ATIVAR" = "1" ]; then
  if [ -e "$DEST/.claude/settings.json" ]; then
    echo "O projeto já tem .claude/settings.json. Apague-o (se for o do harness) e rode de novo."; exit 1
  fi
  mkdir -p "$DEST/.claude"; gravar_settings; exit 0
fi

# Arquivos do kit que o harness gerencia (dados do trabalho ficam de fora)
lista_kit() {
  (cd "$KIT" && find . -type f ! -path '*__pycache__*' ! -name settings.modelo.json      ! -path ./harness/perfil.json ! -path ./harness/NORMAS_INSTITUICAO.md | sed 's#^\./##' | sort)
}

if [ "$ATUALIZAR" = "1" ]; then
  [ -f "$DEST/harness/perfil.json" ] || { echo "O harness não está instalado em $DEST."; exit 1; }
  NOVOS=""; ALTERADOS=""
  for rel in $(lista_kit); do
    if [ ! -e "$DEST/$rel" ]; then NOVOS="$NOVOS $rel"
    elif ! cmp -s "$KIT/$rel" "$DEST/$rel"; then ALTERADOS="$ALTERADOS $rel"; fi
  done
  echo "| Situação | Arquivo |"; echo "|---|---|"
  for r in $NOVOS; do echo "| novo | \`$r\` |"; done
  for r in $ALTERADOS; do echo "| alterado | \`$r\` |"; done
  [ -z "$NOVOS$ALTERADOS" ] && echo "| (nada a atualizar) | |"
  PY=$(achar_python) || PY=""
  [ -n "$PY" ] && "$PY" -X utf8 "$KIT/harness/mesclar_perfil.py" "$DEST/harness/perfil.json" "$KIT/harness/perfil.json"
  if [ "$APLICAR" = "1" ]; then
    COPIA="$DEST/harness/saida/atualizacao-$(date +%Y%m%d-%H%M%S)"
    for rel in $ALTERADOS; do mkdir -p "$(dirname "$COPIA/$rel")"; cp "$DEST/$rel" "$COPIA/$rel"; done
    for rel in $NOVOS $ALTERADOS; do mkdir -p "$(dirname "$DEST/$rel")"; cp "$KIT/$rel" "$DEST/$rel"; done
    [ -n "$PY" ] && "$PY" -X utf8 "$KIT/harness/mesclar_perfil.py" "$DEST/harness/perfil.json" "$KIT/harness/perfil.json" --gravar >/dev/null
    if [ -f "$DEST/.claude/settings.json" ] && grep -q harness_hooks "$DEST/.claude/settings.json"; then
      mkdir -p "$COPIA/.claude"; cp "$DEST/.claude/settings.json" "$COPIA/.claude/settings.json"; gravar_settings
    fi
    echo "Atualizado. Versões antigas guardadas em $COPIA. Abra uma sessão nova do Claude Code para os hooks novos valerem."
  else
    echo "Nada foi alterado. Rode de novo com --aplicar depois da aprovação."
  fi
  exit 0
fi

if [ "$DESINSTALAR" = "1" ]; then
  PRESENTES=""
  for rel in $(lista_kit) harness/perfil.json harness/NORMAS_INSTITUICAO.md .claude/settings.hooks-pendentes.json; do
    [ -e "$DEST/$rel" ] && PRESENTES="$PRESENTES $rel"
  done
  if [ -f "$DEST/.claude/settings.json" ] && grep -q harness_hooks "$DEST/.claude/settings.json"; then PRESENTES="$PRESENTES .claude/settings.json"; fi
  [ -d "$DEST/harness/saida" ] && PRESENTES="$PRESENTES harness/saida"
  [ -n "$PRESENTES" ] || { echo "Nenhum arquivo do harness encontrado em $DEST."; exit 0; }
  echo "Arquivos do harness no projeto:"; for r in $PRESENTES; do echo "   $r"; done
  if [ "$CONFIRMAR" = "1" ]; then
    DESTINO="$DEST/harness-removido-$(date +%Y%m%d-%H%M%S)"
    for rel in $PRESENTES; do mkdir -p "$(dirname "$DESTINO/$rel")"; mv "$DEST/$rel" "$DESTINO/$rel"; done
    echo "Movidos para $DESTINO (nada foi apagado). O texto do trabalho não foi tocado."
  else
    echo "Nada foi movido. Rode de novo com --confirmar para mover tudo para harness-removido-<data>/."
  fi
  exit 0
fi

PERFIL_ORIGEM="$KIT/harness/perfil.json"
if [ -n "$MODELO" ]; then
  PM="$RAIZ/modelos/$MODELO"
  [ -d "$PM" ] || { echo "Modelo inexistente: $MODELO"; exit 1; }
  [ -f "$PM/perfil.json" ] && PERFIL_ORIGEM="$PM/perfil.json"
fi
[ -n "$PERFIL" ] && PERFIL_ORIGEM="$PERFIL"

LISTA=$(mktemp)
(cd "$KIT" && find . -type f ! -path '*__pycache__*' ! -name settings.modelo.json ! -path ./harness/perfil.json | sed 's#^\./#kit:#') > "$LISTA"
[ -n "$MODELO" ] && (cd "$PM" && find . -type f ! -name perfil.json | sed 's#^\./#modelo:#') >> "$LISTA"

CONFLITOS=""
while IFS= read -r l; do
  rel=${l#*:}
  [ -e "$DEST/$rel" ] && CONFLITOS="$CONFLITOS
   $rel"
done < "$LISTA"
[ -e "$DEST/.claude/settings.json" ] && CONFLITOS="$CONFLITOS
   .claude/settings.json"
[ -e "$DEST/harness/perfil.json" ] && CONFLITOS="$CONFLITOS
   harness/perfil.json"
if [ -n "$CONFLITOS" ]; then
  echo "Já existem no projeto (nada foi copiado):$CONFLITOS"; rm -f "$LISTA"; exit 1
fi

while IFS= read -r l; do
  orig=${l%%:*}; rel=${l#*:}
  if [ "$orig" = "kit" ]; then base="$KIT"; else base="$PM"; fi
  mkdir -p "$(dirname "$DEST/$rel")"
  cp "$base/$rel" "$DEST/$rel"
done < "$LISTA"
rm -f "$LISTA"
cp "$PERFIL_ORIGEM" "$DEST/harness/perfil.json"
gravar_settings

if [ "$EXCLUIR" = "1" ] && [ -d "$DEST/.git" ]; then
  EXC="$DEST/.git/info/exclude"; mkdir -p "$(dirname "$EXC")"; touch "$EXC"
  for linha in "# harness de escrita acadêmica" /CLAUDE.md /.claude/settings.json /.claude/settings.hooks-pendentes.json \
               /.claude/hooks/ "/.claude/skills/acad-*/" "/.claude/agents/acad-*.md" /harness/; do
    grep -qxF "$linha" "$EXC" || echo "$linha" >> "$EXC"
  done
fi

echo "Harness instalado em $DEST"
echo 'Próximos passos: revisar harness/perfil.json, abrir o Claude Code nessa pasta e pedir "iniciar trabalho".'
