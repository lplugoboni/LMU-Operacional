#!/usr/bin/env bash
# ──────────────────────────────────────────────────────────────────────────────
# PostToolUse: roda o _auditar_vba.py depois de TODA escrita em
# "Versões dos códigos/VBA/*.txt" — e BLOQUEIA (exit 2) quando acha problema.
#
# 26/10/2026, pedido do auditor depois de o MESMO erro de sintaxe travar a
# compilação do projeto duas vezes: "veja porque está cometendo esse erro
# reiterado e ajuste seus parâmetros pra não ocorrer novamente".
#
# MEDIDO: o 'DadosSiam - 23.10.2026 - 16.49.08.txt' ficou TRÊS DIAS no
# repositório com dois 'End If' órfãos. O check que os pega existe e os acusa
# nas duas linhas exatas — o que faltava era RODÁ-LO, e rodá-lo dependia de eu
# lembrar. Regra que depende de alguém lembrar não é regra (CLAUDE.md).
#
# Erro de sintaxe em VBA derruba o PROJETO INTEIRO, inclusive o
# AtualizarModulos, que é quem traria o conserto: a saída é editar a linha à
# mão no VBE. Por isso o hook bloqueia em vez de avisar.
#
# 🚩 COBRE Write/Edit **E** Bash, e o Bash é o que importa: o arquivo
# defeituoso de 23/10 foi gerado por SCRIPT (um `t.replace(...)` em python
# rodado pelo Bash), não por Write. Um hook só de Write/Edit não teria pegado
# justamente o caso que o originou.
# ──────────────────────────────────────────────────────────────────────────────
set -uo pipefail

ENTRADA=$(cat)

LIDO=$(printf '%s' "$ENTRADA" | python3 -c '
import json, sys
try:
    d = json.load(sys.stdin)
except Exception:
    print("\t"); raise SystemExit
ti = d.get("tool_input") or {}
print("%s\t%s" % (d.get("tool_name") or "", ti.get("file_path") or ti.get("command") or ""))
' 2>/dev/null)

FERRAMENTA=${LIDO%%$'\t'*}
ALVO=${LIDO#*$'\t'}
[ -z "$ALVO" ] && exit 0

PASTA=""
case "$FERRAMENTA" in
  Write|Edit|NotebookEdit)
    # O caminho escrito. Só nos .txt da pasta de VBA — o Python tem auditoria própria.
    case "$ALVO" in
      */Versões\ dos\ códigos/VBA/*.txt) PASTA=$(dirname "$ALVO") ;;
    esac
    ;;
  Bash)
    # Comando que menciona a pasta de VBA (gerar versão por script é a rota
    # mais comum aqui, e é a que produziu o defeito de 23/10).
    # `*VBA*` de propósito, largo: o nome da pasta é acentuado e o comando pode
    # escapá-lo de várias formas. Casar o acento é a armadilha do `grep` sem
    # acento (CLAUDE.md) — e o preço do falso positivo é a auditoria rodar à
    # toa (~2s), enquanto o do falso negativo é o projeto parar de compilar.
    case "$ALVO" in
      *VBA*) PASTA="${CLAUDE_PROJECT_DIR:-.}/Versões dos códigos/VBA" ;;
    esac
    ;;
esac

[ -z "$PASTA" ] && exit 0
[ -f "$PASTA/_auditar_vba.py" ] || exit 0

SAIDA=$(cd "$PASTA" && python3 -I _auditar_vba.py 2>&1)
RC=$?

# O auditor devolve 2 quando NÃO auditou nada ("0 em 0 arquivo(s)" tem a mesma
# cara de "auditei tudo e está limpo" — CLAUDE.md) e 1 quando achou problema.
if [ "$RC" -ne 0 ]; then
  {
    echo "🚩 _auditar_vba.py REPROVOU o VBA desta pasta:"
    echo "   $PASTA"
    echo
    printf '%s\n' "$SAIDA" | grep -vE '^ *OK ' | tail -40
    echo
    echo "Erro de sintaxe em VBA derruba o projeto INTEIRO (inclusive o"
    echo "AtualizarModulos, que é quem traria o conserto — a saída seria editar"
    echo "a linha à mão no VBE). Conserte ANTES de commitar."
    echo "O VBE para no PRIMEIRO erro: varra o arquivo todo, não só a linha citada."
  } >&2
  exit 2
fi

exit 0
