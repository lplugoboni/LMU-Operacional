#!/bin/bash
# Contingencia de inicio de sessao. Duas coisas, nesta ordem:
#   1. este projeto trabalha SEMPRE no main - o harness pode retomar a sessao
#      num branch claude/*, entao volta para main;
#   2. o clone do container precisa alcancar o origin/main.
# NUNCA bloqueia a sessao em erro de git (sempre exit 0).
#
# Por que o passo 2 existe (14/08/2026): o clone do container e' RASO (shallow).
# Container parado ~1 dia enquanto o repo recebe ~65 commits/dia sai da janela
# rasa: a janela local e a do remoto deixam de se sobrepor, nao ha ancestral
# comum e todo pull morre em "fatal: refusing to merge unrelated histories".
# A versao anterior mandava o stderr para /dev/null e chutava "(rede?)", que
# mandou o diagnostico para o lado errado. Agora o erro real aparece.
set -uo pipefail
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0

cur=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo "")
if [ -n "$cur" ] && [ "$cur" != "main" ]; then
  if git checkout main 2>/dev/null; then
    echo "[session-start] branch trocado para 'main' (estava em '$cur')."
  else
    echo "[session-start] AVISO: nao troquei para 'main' (estava em '$cur'); ha alteracoes nao commitadas? Rode 'git checkout main' manualmente."
    exit 0
  fi
fi

# Fetch separado do pull: distingue problema de REDE de problema de HISTORICO.
if ! erro=$(git -c gc.auto=0 fetch origin main 2>&1); then
  echo "[session-start] AVISO: 'git fetch origin main' falhou - rede/proxy:"
  echo "$erro" | tail -3 | sed 's/^/[session-start]   /'
  exit 0
fi

if erro=$(git -c gc.auto=0 -c pull.rebase=false pull origin main 2>&1); then
  echo "[session-start] git pull origin main OK."
  exit 0
fi

# Pull falhou com a rede boa. Mostra o motivo REAL antes de qualquer coisa.
echo "[session-start] AVISO: 'git pull origin main' falhou (rede OK - o fetch passou):"
echo "$erro" | tail -3 | sed 's/^/[session-start]   /'

# Cura automatica so' quando NADA local pode se perder.
sujo=$(git status --porcelain 2>/dev/null | wc -l)
if [ "$sujo" -ne 0 ]; then
  echo "[session-start] NAO sincronizei: $sujo alteracao(oes) nao commitada(s) na arvore. Resolva a mao."
  exit 0
fi
if [ -n "$(git stash list 2>/dev/null)" ]; then
  echo "[session-start] NAO sincronizei: ha stash guardado. Resolva a mao."
  exit 0
fi

# Rede rasa impede provar localmente que o HEAD ja esta no remoto, entao o HEAD
# antigo e' guardado num branch de resgate ANTES do reset. Nada e' descartado:
# commit local que por acaso nao estivesse no remoto continua alcancavel ali.
antigo=$(git rev-parse --short HEAD 2>/dev/null || echo "")
resgate="resgate-pre-sync-$(TZ=America/Sao_Paulo date '+%d.%m.%Y-%H.%M.%S')"
git branch -f "$resgate" HEAD 2>/dev/null \
  && echo "[session-start] HEAD antigo ($antigo) guardado no branch '$resgate'."
if git reset --hard origin/main 2>/dev/null; then
  echo "[session-start] clone sincronizado: main = origin/main ($(git rev-parse --short HEAD))."
  echo "[session-start] Se algo do HEAD antigo faltar, esta em '$resgate' (git log $resgate)."
else
  echo "[session-start] AVISO: 'git reset --hard origin/main' tambem falhou. Container precisa de sessao nova."
fi
exit 0
