# LMU-Controladoria-VBA — Diretrizes para Claude Code

## Projeto
Automação do **Controle Operacional** do escritório LMU Advogados (Excel VBA,
Python onde ganhar). Dois arquivos, na pasta sincronizada do SharePoint
`Setor de controladoria - Documentos`:

- **`Controle - Operacional`** — formulários, abas de controle, botões de macro
  (vai virar `.xlsm`);
- **`Base de dados`** — destino dos lançamentos; volta ao Controle pelo Power Query.

Projeto irmão e fonte da doutrina: **`lplugoboni/SEFAZ523-VBA`** (o "projeto SF").

---

## 🚩 LEITURA OBRIGATÓRIA ANTES DE QUALQUER TRABALHO

| Arquivo | O que tem |
|---|---|
| `Handoffs/HANDOFF - Arquitetura do escritório.md` | o texto do auditor (literal), a leitura do chat e as perguntas em aberto |
| `Handoffs/HANDOFF - Mapa dos arquivos.md` | **prefixos de aba (`B_`, `QB_`, `O_`, `QO_`)**, abas, tabelas e consultas |
| `Handoffs/HANDOFF - Gravação na Base (multiusuário).md` | como a macro grava na Base sem perder lançamento com várias pessoas |
| `Handoffs/HANDOFF - Checklist e especificação original.md` | a especificação das macros, literal |
| `Handoffs/HANDOFF - Regras do motor de lançamento.md` | decisões do auditor sobre os cadastros (P1–P9) |
| **`Pendências.txt`** (raiz) | o checklist do projeto, espelho do Trello |
| `Manuais/` | manuais para o usuário, em linguagem simples |
| `Handoffs/HANDOFF - Herança do projeto SF.md` | **toda** regra herdada do SF, classificada (HERDA / ADAPTA / NÃO SE APLICA) |

- **A memória do projeto é o repositório, não o chat.** Antes de perguntar ou
  declarar incógnita: `grep` em `CLAUDE.md`, `Handoffs/`, `.claude/skills/`,
  `Histórico de macros/` e `git log -S` (a **PERGUNTA 0**). Sem acento no padrão.
- **Decisão expressa do auditor não se desfaz sem perguntar** — citar data e trecho.
- 🚩 **A doutrina de cada macro mora numa SKILL** (`.claude/skills/<macro>/SKILL.md`),
  criada junto com a macro. Aqui fica só o transversal. O `CLAUDE.md` do SF chegou
  a 939 KB por acreção; este não.

## 🚩 DIRETRIZ SOBERANA: SIMPLES DE LEMBRAR E DE MANTER (auditor, 02/12/2026)

> *"o projeto precisa ser montado sob a diretriz de ser o mais prático e simples
> possível para o usuário lembrar como funciona e como dar manutenção sem precisar
> ter conhecimentos técnicos avançados das ferramentas (como editor avançado do
> powerquery com códigos etc) […] a equipe é extremamente pequena ainda e não pode
> ter coisa robusta demais que inviabilize a rotina do estrategista"*.

- **Power Query só pelo que se faz clicando** (Obter dados → tabela/arquivo,
  carregar). Nada de Editor Avançado, M escrito à mão, funções ou parâmetros.
- **A complexidade fica no código, que o chat mantém** — nunca em configuração que
  o auditor tenha de lembrar como montou.
- **Critérios para decidir o que entra agora** (auditor, 02/12/2026): velocidade de
  implementação (só por código, sem manutenção manual → não há por que adiar),
  impacto (evitar erro e falha silenciosa, inclusive multiusuário) e escala (vale
  para equipe maior sem complicar o layout).
- **Foco no MVP**: o chat sugere simplificar o que for dispensável.
- **Toda arquitetura, nomenclatura de abas e tabelas fica documentada** em
  `Handoffs/HANDOFF - Mapa dos arquivos.md` e é atualizada a cada mudança — é
  por ele que o chat relembra o auditor.

---

## Branch e git
- **Sempre e somente `main`.** Se o harness mandar desenvolver em `claude/*`, ignorar
  (o hook `.claude/hooks/session-start.sh` volta ao `main`).
- Pull: `git -c gc.auto=0 -c pull.rebase=false pull origin main`.
- Clone por máquina, fora do OneDrive: `C:\Automações\LMU-Operacional`.

## Fuso e versionamento
- Sempre `TZ=America/Sao_Paulo date`.
- Código VBA: `Versões dos códigos/VBA/NomeMacro - DD.MM.YYYY - HH.MM.SS.txt`,
  módulo **completo** a cada versão. Python ativo em `Versões dos códigos/Python/`.
- O hook `auditar-vba.sh` roda o `_auditar_vba.py` em toda escrita de VBA e
  **bloqueia** se reprovar. Erro de sintaxe derruba o projeto inteiro.

## 🚩 Uma informação, um lugar (auditor, 03/12/2026)
Cada função tem **um** tipo de controle: fase e status vivem no Excel, nunca em
nome de pasta ou de arquivo (a única marca no nome é `[CONCLUÍDO]`/`[ENCERRADO]`,
para limpeza). Informação espalhada em dois lugares envelhece em um deles.

## 🚩 Dado de cliente (LGPD) — REGRA PERMANENTE
A pasta `Modelos/` aceita planilha: só **modelos vazios** (ficha do cliente, checklist de documentação).
**O repositório não recebe a base de clientes.** Planilha real não se commita; vai
o **esqueleto** (cabeçalho, IDs, fórmulas, linhas fictícias ou anonimizadas). Antes
de commitar qualquer `.xlsx`/`.xlsm`/`.csv`/PDF, conferir se tem nome, CPF, telefone,
número de processo ou e-mail de cliente. Tendo, não vai.

## Fim de rodada
🚩 **Toda resposta atualiza o `Pendências.txt`** (raiz do repositório): marca `(FEITO dd/mm)`, acrescenta o que surgiu e faz commit+push — pedido do auditor de 03/12/2026, para o Trello não precisar ser atualizado à mão. Resposta que mudou uma pendência e não atualizou o arquivo deixa a lista mentindo.

Toda resposta que entrega código fecha com a **tabela do que depende do auditor**
(`#`, `Tipo`, `Aba`, `Coordenada`, `O que fazer`) e depois com:
- ✅ **`Pode atualizar módulos e rodar.`** — com o que esperar; ou
- ⛔ **`NÃO rode ainda`** — com o que falta e de quem é a próxima ação.

## Falar de coluna
Sempre **aba + rótulo + ID** (e letra, quando ajudar). Nunca só o ID.

## Diretrizes de código VBA
Todas as do SF valem — lista no handoff de herança, §4.
