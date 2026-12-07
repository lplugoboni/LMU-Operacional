# HANDOFF — O que este projeto herda do SEFAZ-523 (projeto SF)

**Criado em 02/12/2026**, a pedido do auditor: *"consulte o handoff do projeto
da SF e herde tudo que for aplicável nesse projeto criando um handoff dele
específico para consulta ao longo do projeto"*.

A fonte de cada regra é o repositório **`lplugoboni/SEFAZ523-VBA`** (`CLAUDE.md`,
`Handoffs/`, `.claude/skills/`). Aqui vai o **enunciado** e a **adaptação**; o
histórico e a evidência ficam lá. *Quando uma regra daqui parecer estranha, a
razão está lá — e quase sempre custou uma rodada.*

**Classificação:**
- **HERDA** — vale igual, desde o primeiro módulo.
- **ADAPTA** — vale, com a mudança dita.
- **NÃO SE APLICA** — dito, para ninguém procurar.

---

## 1. Método de trabalho

| # | Regra | Classe |
|---|---|---|
| 1.1 | **A memória do projeto é o repositório, não o chat.** Antes de declarar incógnita ou perguntar ao auditor, `grep` em `CLAUDE.md`, `Handoffs/`, skills, logs e `git log -S` (a **PERGUNTA 0**). Buscar sem acento (`lan.amento`, `Pr.ximo`): `grep` sem acento não acha palavra acentuada | HERDA |
| 1.2 | **Decisão consciente e expressa do auditor não se desfaz sem perguntar** — achando decisão dele, a linha vai para a tabela final com data e trecho literal, e as opções (a) manter / (b) mudar | HERDA |
| 1.3 | **Varredura por EIXO**: achado um defeito, nomear a classe, achar todos os membros (`grep`), medir o reflexo e aferir **sem rodada**, contra os artefatos do repositório. Os sãos são classificados e **não tocados** | HERDA |
| 1.4 | **Espiral de correções**: avisar quando estivermos corrigindo sintoma, e avaliar se há abordagem arquitetural melhor | HERDA (preferência do auditor) |
| 1.5 | **A doutrina de cada macro mora numa SKILL**; o `CLAUDE.md` guarda só o transversal. O do SF chegou a 939 KB e passou a compactar a cada rodada | HERDA **desde o dia 1** |
| 1.6 | **Toda resposta fecha com a tabela do que depende do auditor** (`#`, `Tipo`, `Aba`, `Coordenada`, `O que fazer`), e depois com **`Pode atualizar módulos e rodar.`** ou **`NÃO rode ainda`** | HERDA |
| 1.7 | **Falar de coluna: ABA + RÓTULO + ID**, nunca só o ID | HERDA |
| 1.8 | **O chat NÃO manda o auditor preparar a planilha para a macro rodar** (tirar filtro, reexibir linha): se a rotina precisa, ela cria e desfaz | HERDA |
| 1.9 | Antes de concluir pela régua (esqueleto, `grep`, teste), conferir **o que ela está medindo**. Expectativa que descreve estado vai como linha impressa; o que vai como check é o **invariante** | HERDA |
| 1.10 | **Módulo completo, nunca patch parcial**; preservar logs, comentários, fallback e tratamento de erro; não refatorar sem pedido | HERDA (preferência do auditor) |

## 2. Repositório e máquinas

| # | Regra | Classe |
|---|---|---|
| 2.1 | **Trabalhar sempre no `main`.** Commit noutro branch não chega às máquinas, porque o `Atualizar módulos` faz `git pull origin main`. Hook `session-start.sh` volta ao `main` sozinho | HERDA |
| 2.2 | `git pull` sempre com **`-c gc.auto=0 -c pull.rebase=false`** | HERDA |
| 2.3 | **Um clone por máquina, fora do OneDrive, no MESMO caminho em todas.** No SF: `C:\Automações\SEFAZ523\repo`. Aqui: **`C:\Automações\LMU-Operacional`** (criada pelo auditor em 02/12/2026). Árvore de trabalho no OneDrive custou meses de pull barrado, quarentena e versão andando para trás | ADAPTA (caminho) |
| 2.4 | **Quem identifica a máquina é o nome do Windows** (`%COMPUTERNAME%`, coluna `COMPUTADOR`); o nome humano vai na coluna `APELIDO`. Com o mesmo caminho nas máquinas, o caminho não identifica ninguém | HERDA |
| 2.5 | Máquinas já conhecidas (da `TB_COMPUTADOR` do SF, 02/12/2026): `LPL-G15`=G15 · `SF-780156`=SF · `Galaxy` · `PC0`=PC1 · `DESKTOP-GCV6I47`=Expert · `PC2`. Vêm para cá pela **macro de importação** pedida | ADAPTA |
| 2.6 | **Fuso de Brasília** em toda data e nome de arquivo (`TZ=America/Sao_Paulo date`) | HERDA |
| 2.7 | **Versão = arquivo novo** `Versões dos códigos/VBA/NomeMacro - DD.MM.YYYY - HH.MM.SS.txt`; recência sai do **nome**, nunca do mtime. Python ativo em `Versões dos códigos/Python/` | HERDA |
| 2.8 | **Exclusão automática nunca apaga código**: commit automático usa `git add --ignore-removal`; só a limpeza registra exclusão, e nas pastas dela | HERDA |
| 2.9 | **O repositório guarda o ESQUELETO da planilha, não o `.xlsx`/`.xlsm`** (cabeçalho, IDs, fórmulas da 1ª linha de dados, linhas marcadas) — gerado pelo `Atualizar módulos` com `Fazer upload do excel? = Sim`. Binário no git não encolhe o histórico | HERDA (ver §6, LGPD) |

## 3. As macros de manutenção (o "kit" do SF)

| Módulo SF | Aqui | O que muda |
|---|---|---|
| `AtualizarModulos` (M3) | **HERDA** | lista de módulos, caminhos, e importar só na máquina que administra (ver §5) |
| `ReinstalarM3` (M2) | **HERDA** | nada; é o bootstrap quando o `Atualizar módulos` não compila |
| `ConfigurarPC` (M1) | **ADAPTA** | sem Playwright/Tesseract/Web Signer/VPN no começo; checa git, Python (se houver), caminho do clone, pasta sincronizada |
| `GeralUtils` (`GU_*`) | **ADAPTA** | só o núcleo: aba `Geral`, `GU_AcharTB`, `GU_ColPorID`, `GU_LerCaminhos`, `GU_Norm`, `GU_UltLinhaComDado`, `GU_SalvarPlanilha`, filtro da rodada, log |
| `CorrigirBotoes` | **HERDA** | o `.OnAction` com caminho `_vti_history` do SharePoint é o mesmo risco |
| `ImportacaoDeDados` (M4) | **ADAPTA** | é a "macro de importação" pedida: primeiro uso, trazer as máquinas do SF |
| `GerarDiagnostico` | ADAPTA, depois | conferência de prontidão do arquivo |
| `ExecutarCMD` | NÃO SE APLICA | absorvido pelo `ConfigurarPC` no SF |
| módulos de negócio do SF (SIAM, Prodigi, cotas) | NÃO SE APLICA | — |

## 4. Regras de código VBA (todas HERDAM)

As armadilhas abaixo derrubaram o projeto SF inteiro pelo menos uma vez cada. O
`_auditar_vba.py` (copiado do SF) e o hook `auditar-vba.sh` pegam a maioria
**antes do commit**.

- `Dim` duplicado no procedimento (**sem distinguir maiúsculas**) e variável com nome de palavra reservada (`iF`, `tO`) → o projeto não compila.
- `If`/`End If`, `For`/`Next`, `With`/`End With` têm de **aninhar**, não só contar.
- Comentário **entre** continuações `_` quebra o statement; máximo de **24 continuações**.
- `Const` só aceita expressão constante (nada de `Chr()`); acento vai literal, arquivo UTF-8.
- `Chr()` vai até 255; acima, `ChrW()`.
- **`IIf`, `And`, `Or` não fazem curto-circuito**: `colX > 0 And Cells(r, colX)` estoura com `colX = 0`.
- Declarações de módulo **antes** do primeiro procedimento.
- `Print #n` só depois do `Open`.
- String literal não atravessa linha; escape de aspa é `""`, nunca `\"`.
- **"É data?" é `VarType(v) = vbDate`, nunca `IsDate`** (`"1.1"` vira 30/12/1899).
- Escrever texto que parece número (`"1.10"`, `011`, CPF) → formatar a célula como `@` **antes** de escrever.
- `MsgBox` corta em ~1024 caracteres: o mais importante primeiro.
- Chamar `GU_*` **privada** de fora do `GeralUtils` trava o projeto.

## 5. Planilha, OneDrive e SharePoint

| # | Regra | Classe |
|---|---|---|
| 5.1 | **Localizar coluna SEMPRE pela linha de IDs**, nunca por letra nem pelo rótulo amigável (que o auditor renomeia). Meia leitura por ID não é leitura por ID | HERDA |
| 5.2 | Tabela de configuração na aba `Geral` com linha `TB_*` oculta + IDs estáveis; achar por `GU_AcharTB` **sem teto de linha** (o teto de 300 já deixou tabelas fora) | HERDA |
| 5.3 | **Última linha: `.Find` ou array, nunca `End(xlUp)` para ACRESCENTAR** — com filtro ativo o `End(xlUp)` para na última **visível** e a macro escreve **por cima** das escondidas (custou 16 casos no SF, 04/11/2026). A rodada desliga o filtro e o devolve | HERDA — **crítico aqui**, a `Base de dados` recebe linhas |
| 5.4 | **Gravação em massa**: cálculo manual, `ScreenUpdating`/`EnableEvents` desligados, **AutoSave desligado** durante mudança de estrutura, tudo restaurado em todo ponto de saída | HERDA |
| 5.5 | **`GU_SalvarPlanilha` antes da MsgBox final**: com AutoSave, a MsgBox modal deixada aberta + desligamento do PC perde o que só está na memória | HERDA |
| 5.6 | Nunca salvar em cálculo manual (o estado viaja no arquivo para as outras máquinas) | HERDA |
| 5.7 | Formatar o intervalo usado, nunca linha/coluna inteira (lento e "estoura" a cor) | HERDA |
| 5.8 | Fórmula de planilha lê **célula a célula**, não faixa, quando a faixa é um conjunto de perguntas (mover coluna encolhe a faixa em silêncio) | HERDA |
| 5.9 | **Coluna calculada pela planilha não é destino de escrita** da macro | HERDA |
| 5.10 | Aba permanente nasce **à mão** no arquivo; a macro só preenche (`Worksheets.Add` em pasta grande sincronizada não retornou no SF) | HERDA |
| 5.12 | 🚩 **Janela oculta é SALVA junto com o arquivo.** Abrir a Base com `Windows(1).Visible = False` e salvar faz ela abrir "cinza" para todos depois (04/12/2026, LMU). Antes de salvar um arquivo aberto escondido, devolver `Visible = True` (com `ScreenUpdating = False` não pisca). Conserto manual: Exibir → Reexibir → escolher o arquivo → salvar | NOVO (LMU) |
| 5.11 | Nunca lançar **PowerShell** a partir do Excel — o Kaspersky corporativo bloqueia. Só `cmd`, `reg`, `curl`, `certutil` | HERDA |

## 6. Diagnóstico e logs

| # | Regra | Classe |
|---|---|---|
| 6.1 | Toda macro grava log em `Histórico de macros/` e faz **auto-commit síncrono** (`WScript.Shell.Run …, 0, True`, nunca `Shell … vbHide`), retorna `Boolean` e a MsgBox avisa `>> ATENCAO: commit/push NAO confirmou`. Push com reserva `( push \|\| ( pull && push ) )` | HERDA (na máquina com git) |
| 6.2 | **Autoteste** no fim de cada macro: checks `[OK]/[X]/[!]`, versão, ponto de falha. A falha de um check não derruba o autoteste | HERDA |
| 6.3 | **Rastro em disco** etapa a etapa em macro que grava: crash do Excel não deixa log | HERDA |
| 6.4 | A 1ª linha do log é a **versão**, e a `Const` de versão bate com o nome do arquivo | HERDA |
| 6.5 | Aba **`Log`** com uma linha **por registro lançado** (quem, quando, o quê) — não uma por rodada | HERDA — é a semente do histórico de lançamentos da versão 3.0 |
| 6.6 | **`Verificar` é incerteza medida**, nunca "não fiz"; `Ok` quando não havia o que fazer e isso foi medido | ADAPTA (vocabulário dos status deste projeto ainda a definir) |
| 6.7 | Rodar de novo **não refaz** o que já está feito: antes de escrever, conferir se o registro já está lá (aqui: pelo ID único) | HERDA — é o que impede lançamento duplicado |

## 7. O que é NOVO aqui e não tinha no SF

| Tema | Por que é novo |
|---|---|
| **Gravação concorrente** (2–3 pessoas) | no SF só o auditor gravava. Duas macros acrescentando linha ao mesmo tempo calculam a **mesma** "próxima linha". Ver a proposta na resposta de 02/12/2026 (fila + consolidação com trava) |
| **Usuários sem git** | os atendentes não precisam de repositório nem de Python; o log deles tem de chegar por outro caminho (pasta sincronizada → a máquina do administrador commita) |
| **Dado pessoal de cliente** (LGPD) | no SF o dado era fiscal de processo público; aqui é cadastro de cliente de escritório de advocacia. **Repositório privado não é lugar de base de clientes.** O esqueleto leva estrutura e, no máximo, linhas fictícias/anonimizadas |
| **Escrever de um arquivo em outro** | no SF a macro gravava no próprio `.xlsm`. Aqui grava na `Base de dados`, que pode estar aberta por outra pessoa |
| **Power Query** entre arquivos | o caminho de origem tem de funcionar em todas as máquinas |


## Lição de 07/12/2026: tabela inteira nunca vai ByVal

Um `Variant` com a tabela lida de uma vez (`lo.DataBodyRange.Value`) passado a uma função `ByVal v As Variant` é COPIADO a cada chamada. Chamada por linha numa tabela de 10000 x 35 = o Excel fica "Não está respondendo" por minutos (foi o travamento do Painel de pesquisa). Array grande vai sempre `ByRef`.
