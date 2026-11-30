#!/usr/bin/env sh
# Registra o harness no perfil do usuário (macOS e Linux). Não depende de Python.
#
# Cria a skill harness-academico em ~/.claude/skills/, apontando para esta cópia
# do harness, para que /harness-academico funcione em qualquer sessão do Claude Code.
#
# Uso:
#     sh ferramentas/configurar_usuario.sh [--atualizar] [--pasta-claude <pasta>]

set -e
RAIZ=$(cd "$(dirname "$0")/.." && pwd)
command -v cygpath >/dev/null 2>&1 && RAIZ=$(cygpath -m "$RAIZ")
PASTA="$HOME/.claude"; ATUALIZAR=0
while [ $# -gt 0 ]; do
  case "$1" in
    --atualizar) ATUALIZAR=1; shift ;;
    --pasta-claude) PASTA="$2"; shift 2 ;;
    *) echo "Opção desconhecida: $1"; exit 1 ;;
  esac
done
DEST="$PASTA/skills/harness-academico/SKILL.md"
if [ -e "$DEST" ] && [ "$ATUALIZAR" = "0" ]; then
  echo "A skill já existe em $DEST. Use --atualizar para substituir."; exit 1
fi
mkdir -p "$(dirname "$DEST")"
sed "s#{HARNESS}#$RAIZ#g" "$(dirname "$0")/skill-usuario/SKILL.md" > "$DEST"
echo "Skill harness-academico registrada em $DEST"
echo "Harness em: $RAIZ"
echo "Em qualquer sessão nova do Claude Code, digite /harness-academico ou peça para começar um trabalho acadêmico."
