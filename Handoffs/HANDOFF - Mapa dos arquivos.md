# HANDOFF — Mapa dos arquivos, abas e tabelas (para o auditor relembrar)

**Criado em 02/12/2026.** Este é o arquivo que o chat consulta quando o auditor
perguntar *"como isso foi montado mesmo?"*. Atualizar **a cada mudança** de
arquivo, aba, tabela ou consulta do Power Query — com data.

> **Medido em 03/12/2026** nas cópias enviadas pelo auditor (apagadas do
> repositório no mesmo dia). Detalhe coluna a coluna em
> `Layouts/Excel/Estrutura inicial dos arquivos.txt`.

## 🚩 Como a planilha se identifica — o "ID" deste projeto

Não há linha de IDs como no SF: **cada aba é uma TABELA do Excel** (Inserir →
Tabela), com cabeçalho na **linha 5** e dados da **linha 6** em diante. O código
localiza sempre por **nome da tabela + nome da coluna** (`TB_Comercial`,
`[Cliente]`), nunca por letra. **Renomear um cabeçalho de tabela é mexer no
código** — avisar o chat antes.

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
| `Base de dados.xlsx` | `Setor de controladoria - Documentos` | fonte única de verdade | só macro |
| `Controle - Operacional.xlsx` (vai virar `.xlsm`) | idem | formulários, controles, botões | usuário + macro (formulários) |

## Abas do Controle - Operacional
| Aba | Visível | Tabela | O que é |
|---|---|---|---|
| `O_Cadastro` | sim, protegida | — (formulário em células) | 4 formulários lado a lado: Comercial (col. E/F), Jurídico 1 (M/N), Histórico (U/V), Tarefas (AB/AC); Jurídico 2 a partir da linha 96 |
| `O_Fluxo` | sim | `TO_Fluxo` | fluxo de atividades |
| `O_Legenda` | sim | `TO_Legenda` | legenda (siglas, cores, pontos) |
| `O_Comercial` | sim, protegida | `TO_Comercial` (35 col.) | follow-up comercial; botões *Modo view*, *Painel de Opções*, *Atualizar Planilha* |
| `O_Jurídico` | sim, protegida | `TO_Jurídico` (46 col.) | controle jurídico; botões *Modo view*, *Filtros*, *Cadastrar*, *Desbloquear* |
| `O_Pós_vendas` | sim | `TO_Pós_vendas` | aniversários, avaliação, indicação |
| `O_Parcerias` | sim, protegida | `TO_Parcerias` | parceiros |
| `O_Clínicas` | sim, protegida | `TO_Clínicas` | clínicas |
| `O_Movts` | sim | `TO_Movts` (83 col.) | últimas movimentações; botões *Limpar caixa de entrada*, *Filtrar casos do escritório* — fora do MVP |
| `O_Calculadora` | sim | `TO_Calculadora` | prazos e feriados |
| `O_Agenda` | sim | `TO_Agenda` | agenda |
| `O_Erros` | sim | `TO_Erros` | painel de erros (*Ligar/Desligar*) |
| `Miriam` | sim | — | aba solta (a confirmar) |
| `QB_Base_de_dados` | oculta | — | consulta-mãe: abre a Base inteira |
| `QB_Comercial` / `QB_Jurídico` / `QB_Legenda` | ocultas | `TQB_*` | cópias da Base via Power Query |
| `QB_Tarefas` | **visível** | `TQB_Tarefas` | idem (as outras `QB_` estão ocultas) |

## Tabelas da Base de dados
| Aba | Tabela | Linhas pré-criadas | Com dado | Chave |
|---|---|---|---|---|
| `B_Comercial` | `TB_Comercial` (16 col.) | 10.000 | **639** | `Cód. de registro` = `RC<n>`; `Cód. do caso` = `C<n>` (já escritos nas 10.000 linhas) |
| `B_Jurídico` | `TB_Jurídico` (53 col.) | 10.000 | **627** | `RJ<n>`; **Cliente, Representante, Telefone e Cód. do caso vêm da MESMA LINHA da `TB_Comercial`** (`[#This Row]`) |
| `B_Histórico` | `TB_Histórico` (15 col.) | 30.000 | **42** | `RH<n>` |
| `B_Tarefas` | `TB_Tarefas` (9 col.) | 30.000 | **0** | `RT<n>` |
| `B_Macros` | `TB_Macros` (9 col.) | 10.000 | 6 | `RM<n>` — registro de versões de macro |
| `B_Legenda` | `TB_Legenda` (7 col.) | 1.004 | 572 | `RL<n>` |

🚩 **Duas regras que a macro de lançamento tem de respeitar:**
1. **As tabelas já têm as linhas criadas** (com o código de registro escrito).
   Gravar é **preencher a primeira linha vazia**, nunca `ListRows.Add`.
2. **O caso `C<n>` mora na linha n da `TB_Comercial` E na linha n da
   `TB_Jurídico`** — a posição é a identidade. Ordenar ou apagar linha numa das
   duas desalinha o caso inteiro, calado.

## Consultas do Power Query
| Consulta | Lê de | Carrega em |
|---|---|---|
| `QB_Base_de_dados` | **SharePoint, site `Setoresgerais`**, o 1º arquivo chamado `Base de dados.xlsx` que achar | só conexão |
| `QB_Comercial` · `QB_Jurídico` · `QB_Tarefas` · `QB_Legenda` | a `QB_Base_de_dados`, tabela `TB_*` de mesmo nome | aba `QB_*` |

⚠️ `TB_Histórico` e `TB_Macros` **não têm consulta** no Controle. Nenhuma consulta
atualiza ao abrir (medido: `refreshOnLoad` ausente nas 5).

## `B_Legenda` — a coluna F muda de sentido conforme a coluna `Campo` (03/12/2026)

| `Campo` | Coluna F (`Sigla de ação/Msg de saudação`) |
|---|---|
| `Serviço` | **nome da pasta de área** (`Previdenciário`, `Saúde`…) onde ficam as pastas dos casos |
| outros | sigla de ação ou mensagem de saudação |

Serviços medidos no print de 03/12: `S1.1`–`S1.15` → `Previdenciário`; `S2.1`–`S2.11`
→ `Saúde`. **Sem pasta:** `S0 Outro`, `S1.0 Prev.em.verif.`, `S2.0 Saúde.em.verif.`.

## Aba `O_Admin.` do Controle - Operacional (decidida em 04/12/2026)

> Nomes reais criados pelo auditor: **`O_Painel`** (só os botões de manutenção) e
> **`O_Admin.`** (configuração), as duas no fim do arquivo.

Aba utilitária (cor **azul claro**), com o **painel do administrador** (botões de
manutenção, no alto) e as tabelas de configuração das macros.

**Tabela `TB_Computador`** — Inserir → Tabela, cabeçalho na **linha 5**, a partir da
coluna **B** (a coluna A fica livre, como nas outras abas). Cabeçalhos, nesta ordem:

| Coluna | Cabeçalho | Quem preenche | O que é |
|---|---|---|---|
| B | `Computador` | Configurar PC | nome do Windows (`%COMPUTERNAME%`) — é o que identifica a máquina |
| C | `Apelido` | o auditor (uma vez) | nome humano (`G15`, `PC1`, `SF`…) |
| D | `Repositório` | Configurar PC | `C:\Automações\LMU-Operacional` nas máquinas do administrador; vazio nas da equipe |
| E | `Git` | Configurar PC | `Ok` / o que falta |
| F | `Acesso ao VBA` | Configurar PC | `Ok` / o que falta |
| G | `Bibliotecas` | Configurar PC | `Ok` / qual biblioteca do SharePoint não está sincronizada |
| H | `Última conferência` | Configurar PC | data e hora |

As máquinas da equipe só precisam do `Computador` e do `Apelido`: os caminhos das
bibliotecas do SharePoint a macro descobre sozinha em cada máquina.

## Painel "MANUTENÇÃO" (montado pelo auditor em 04/12/2026)

Cada macro acha os seus campos pelo **rótulo do bloco** (`Computador [Mx]`) e, abaixo
dele, na mesma coluna, pelo **rótulo do campo**; o valor é a célula à direita.

| Bloco | Botão | Módulo / Sub | Campos |
|---|---|---|---|
| `Computador [M1]` | Configurar PC | `ConfigurarPC` / `ConfigurarPC` | `Modo` (Padrão grava, Teste só confere) |
| `Computador [M2]` | Reinstalar M3 | `ReinstalarM3` / `ReinstalarM3` | — |
| `Computador [M3]` | Atualizar módulos | `AtualizarModulos` / `AtualizarModulos` | `Fazer upload do excel?` |
| `Computador [M4]` | Importar dados | `ImportacaoDeDados` / `ImportarDados` | `Destacar texto p/ revisão?`, `Gerar backup?` |
| `Computador [M5]` | Diagnóstico | (fora deste projeto por ora - decidido 04/12) | `Modo`, `Aba`, `Módulos`, `Quantidade` |

A célula ao lado de cada `Computador [Mx]` recebe o **apelido** da máquina que rodou
por último (carimbo, só informativo).

Módulo `Utils` (prefixo `U_`): biblioteca comum. `AtualizarModulos` e `ReinstalarM3`
**não** dependem dele (bootstrappers).
