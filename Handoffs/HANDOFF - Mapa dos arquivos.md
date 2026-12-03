# HANDOFF — Mapa dos arquivos, abas e tabelas (para o auditor relembrar)

**Criado em 02/12/2026.** Este é o arquivo que o chat consulta quando o auditor
perguntar *"como isso foi montado mesmo?"*. Atualizar **a cada mudança** de
arquivo, aba, tabela ou consulta do Power Query — com data.

> Ainda vazio: será preenchido quando o chat analisar as cópias de
> `Controle - Operacional` e `Base de dados` (estrutura real medida, não suposta).

## 🚩 Convenção de nomes de aba (auditor, 03/12/2026) — REGRA PERMANENTE

| Prefixo | Onde mora | O que é | Quem grava |
|---|---|---|---|
| **`B_`** | `Base de dados` | tabela da base (fonte única de verdade) | **só macro** |
| **`QB_`** | `Controle - Operacional` | consulta do Power Query que **puxa** uma `B_` | **ninguém** (só o refresh) |
| **`O_`** | `Controle - Operacional` | aba de trabalho: dados dos `QB_` + dados digitados | usuário |
| **`QO_`** | controles futuros (tático, estratégico, financeiro…) | consulta que puxa do Controle Operacional | ninguém |

E assim sucessivamente para os níveis seguintes. **A cor de fundo segue a legenda
do `HANDOFF - Arquitetura do escritório.md`** e entra na análise de cada aba.

## Arquivos
| Arquivo | Onde | Papel | Quem grava |
|---|---|---|---|

## Abas do Controle - Operacional
| Aba | Cor da aba | Tipo | Origem dos dados |
|---|---|---|---|

## Tabelas da Base de dados
| Aba | Tabela | Chave (ID) | Quem grava |
|---|---|---|---|

## Consultas do Power Query
| Consulta | Lê de | Carrega em | Como foi feita (só cliques) |
|---|---|---|---|
