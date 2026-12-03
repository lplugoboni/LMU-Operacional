# HANDOFF — Checklist e especificação original das macros (literal)

**Recebida em 02/12/2026.** Anotada pelo auditor **antes da pausa de ~8 meses**;
ele mesmo avisou que *"sofrerá alterações e iremos fazer aos poucos, é apenas
para uma noção que possa auxiliar na tomada de decisões"*, e que o foco é o
**MVP**. O texto abaixo é **literal** — decisões tomadas depois entram como
nota datada no fim, nunca editando o texto.

---

* configurar barra de atalho do excel (preciso verificar o que quis dizer com isso não anotei detalhes na época)
* macro de apagar caixa de entrada no bd intimações
* macro do controle jurídico lança todos os andamentos marcados na coluna de ultima atualização com data de hoje se não houver data de hoje exibe aviso que não houve movimentação com data de hoje (assim podemos atualizar a data pra lançar se precisar) (deixar um aviso acima para clicar antes de mexer para o usuário lembrar de clicar)
* macro do botão filtros que abre ou minimiza filtros ou na parte de cima ou em menu lateral esquerdo (ver o que fica melhor) - regras: apenas 3 slicers por aba; não usar em colunas com formulas; não usar em colunas com formatação condicional (multiplica muito os cálculos)
* Botão para atualização do powerquery específico pras abas de estagiários para não sobrecarregar
* logo de alterações se possível e não muito complexo
* Não usar salvamento automatico de tempo em tempo mas por eventos críticos, deixar pra salvar 10 minutos após atualizar o powerquery e ao fechar o arquivo ou rodar macro de lançar dados na base de dados
* Deixar função "On error" se travar não trava todo o arquivo, prossegue do jeito que está ou faz outra coisa
* colocar no card de  macros a macro pra lançar log de macros e criar formulário para lançar direto na base via macro (mantendo a mesma lógica das outras)
* ver como deixar invisível ou bloquear acesso da base de dados sem quebrar as macros

* ✅ ARQUITETURA GERAL (ATUALIZADA PARA POWER QUERY)

Base_Dados.xlsx é a única fonte de verdade.
Nenhum Controle grava diretamente fora da Base.
Controles apenas consomem dados.
Todas gravações ocorrem exclusivamente via macro.
Controle.xlsm consome dados exclusivamente via Power Query (tabelas importadas internas), não utiliza mais vínculos externos clássicos.
Nenhuma macro grava ou altera dados dentro das abas importadas pelo Power Query (_BASE_IMPORTADA ou equivalentes).
Power Query não executa automaticamente ao abrir o arquivo. Atualizações ocorrem apenas:

* Após gravação via macro
* Ou por botão manual específico

Arquitetura modular e escalável para até 7–10 usuários.
Sem lock complexo.
Sem retry automático.
Sem timeout.
Sem controle por máquina.

✅ MACRO 1 — BOTÕES DE CADASTRO (modCadastro)
Cada botão executa o mesmo fluxo com parâmetros distintos.

🔄 ORDEM COMPLETA DE EXECUÇÃO (VERSÃO FINAL COMPATÍVEL COM POWER QUERY)

ETAPA 1 — Preparação automática
Desativar:
```
Application.ScreenUpdating = False
Application.EnableEvents = False
Application.DisplayAlerts = False
```
Registrar no Log.macros:
* Data
* Hora
* Usuário
* Macro executada
* Código do caso
* Status = "Iniciado"

Objetivo:
Evitar disparo de eventos paralelos, evitar recálculo involuntário e impedir interferência visual durante execução.

ETAPA 2 — Validações locais do formulário
Validar:
* Campos obrigatórios não vazios
* Combobox não permaneceu como "Selecione uma opção"
* Datas válidas
* Campos numéricos convertíveis
* Código do caso no formato esperado
* Regras de negócio específicas (ex.: formulário só pode ser usado 1x por caso)
* Fase compatível com tipo de lançamento

Se erro:
* Exibir mensagem clara e objetiva
* Registrar erro no log
* Restaurar ambiente
* Encerrar macro

ETAPA 3 — Confirmação inteligente
Exibir caixa de confirmação contendo:
* Nome do cliente
* Código do caso
* Tipo de lançamento
* Resumo de campos críticos (valor, fase, data, etc.)

Mensagem padrão:
"Confirme os dados acima antes de prosseguir. Deseja lançar o cadastro?"
Botões:
Sim / Não
Se "Não" → encerrar macro sem gravar.

ETAPA 4 — Verificação simples de acesso à Base
Verificar se Base_Dados.xlsx já está aberta por outro usuário.
Se estiver:
Mensagem: "Base em uso por outro usuário. Tente novamente em instantes."
Registrar tentativa no log.
Encerrar macro.
Sem:
* Retry automático
* Loop
* Timeout
* Lock físico
* Arquivo auxiliar

ETAPA 5 — Abertura da Base
Abrir Base_Dados.xlsx invisível:
```
Set wbBase = Workbooks.Open(caminhoBase, ReadOnly:=False)
wbBase.Windows(1).Visible = False
```
Confirmar abertura com sucesso.
Se erro:
* Registrar no log
* Restaurar ambiente
* Encerrar

Não validar estrutura nesta etapa.

ETAPA 6 — Validação estrutural e lógica diretamente na Base
Validar dentro da Base:
* Existência da aba destino
* Existência da tabela estruturada esperada
* Existência das colunas críticas
* Duplicidade real de código
* Existência prévia do caso
* Conflito de ID

Se qualquer inconsistência:
* Registrar erro no log
* Fechar Base sem salvar
* Restaurar ambiente
* Encerrar

Toda validação estrutural concentrada exclusivamente aqui.

ETAPA 7 — Preparação completa dos dados
Gerar ID único:
Formato:
```
YYYYMMDDHHMMSS + contador incremental da sessão
```
Padronizações aplicadas:
* Trim em todos textos
* Remover espaços duplos
* ProperCase ou UCase conforme padrão
* Conversão explícita de datas para Date
* Conversão explícita de números para Double ou Long
* Forçar texto com CStr
* Padronizar links:
   * Garantir prefixo https://
   * Remover espaços
* Substituir vazios por ""
* Garantir coerência de campos que alimentam relatórios e consultas Power Query

Montar array completo antes de gravar.
Nenhuma dependência de cálculo automático.

ETAPA 8 — Gravação na Base
Inserir nova linha na tabela estruturada:
```
ListRows.Add
```
Aplicar array completo.
Registrar automaticamente:
* Data do lançamento
* Hora
* Usuário responsável

Confirmar que a linha foi criada corretamente.

ETAPA 9 — Salvamento seguro
```
wbBase.Save
DoEvents
Application.Wait Now + TimeValue("00:00:01") * 0.5
wbBase.Close SaveChanges:=True
```
Sem validação redundante de salvamento. Inclusão de delay de 0,5s antes de fechar para garantir salvamento correto.

ETAPA 10 — Atualização controlada do Power Query
Após retorno ao Controle:
Executar:
```
ThisWorkbook.RefreshAll
```
Restrições obrigatórias:
* Não usar CalculateFull
* Não usar Application.CalculateFullRebuild
* Não atualizar pivots automaticamente
* Não atualizar dashboards automaticamente
* Não forçar recalculo global

Objetivo:
Atualizar apenas tabelas importadas pelo Power Query.
Atualização ocorre somente após gravação concluída.

ETAPA 11 — Finalização do formulário
* Limpar todos os campos
* Restaurar validações
* Resetar combobox
* Mensagem de sucesso objetiva

ETAPA 12 — Encerramento seguro
Registrar sucesso no Log.
Restaurar:
```
Application.EnableEvents = True
Application.ScreenUpdating = True
Application.DisplayAlerts = True
```
Bloco de tratamento de erro garantindo restauração do ambiente.

✅ MACRO 2 — DESBLOQUEIO DO GESTOR
* Solicitar senha
* Validar
* Desproteger planilhas
* Desproteger estrutura
* Exibir abas técnicas (inclusive abas Power Query)
* Registrar no log

✅ MACRO 3 — BLOQUEIO MANUAL
* Proteger planilhas
* Proteger estrutura
* Ocultar abas técnicas
* Registrar no log

✅ MACRO 4 — AO ABRIR
Ao abrir o Controle:
* Garantir planilhas protegidas
* Garantir estrutura protegida
* Ocultar abas técnicas
* Registrar abertura no log

Não executar RefreshAll automaticamente.
Não validar usuário agressivamente.

✅ MACRO 5 — AO FECHAR
* Proteger planilhas
* Proteger estrutura
* Salvar
* Registrar fechamento no log

Não executar refresh.

❌ SISTEMA DE LOCK COMPLEXO
Removido completamente.
Substituído por verificação simples de Base em uso.

✅ MACRO 7 — BARRAS DE PESQUISA
Buscar código diretamente na tabela importada pelo Power Query.
Não abrir Base para leitura.
Preencher campos no formulário.
Permitir edição manual.
Não gravar automaticamente.

✅ MACRO 8 — FICHA DO CLIENTE
Consolidar dados exclusivamente da tabela importada pelo Power Query.
Visual somente leitura.
Sem abertura da Base.
Sem gravação.

✅ MACRO 9 — JURÍDICO: LANÇAR ÚLTIMO ANDAMENTO
Fluxo idêntico ao da Macro 1:
* Validar localmente
* Verificar Base em uso
* Abrir Base
* Inserir histórico
* Salvar
* Fechar

Após fechamento:
```
ThisWorkbook.RefreshAll
```
Sem lock transacional.

✅ MACRO 10 — RELATÓRIOS
Botão próprio contendo duas ações separadas:
1️⃣ Atualizar Dados (Power Query → RefreshAll)
2️⃣ Atualizar Relatórios (Pivots + Dashboards)
Nenhuma atualização automática invisível.

✅ MACRO 11 — LOG
Campos:
* Data
* Hora
* Usuário
* Macro
* Código do caso
* Status
* Observações

Registro no início e no encerramento.

✅ MACRO 12 — PROTEÇÃO DO VBA
* Bloquear visualização
* Definir senha
* Validar proteção após salvar

---

## Notas datadas (decisões tomadas depois — nunca editar o texto acima)

- **02/12/2026** — o chat apontou que a ETAPA 4 (*"verificar se a Base já está
  aberta por outro usuário"*) **não enxerga** o outro usuário quando o arquivo
  está em pasta sincronizada do OneDrive/SharePoint: cada máquina abre a **sua**
  cópia local, e a trava de arquivo do Windows é local. Decisão pendente com o
  auditor (resposta de 02/12/2026).

- **03/12/2026** — a especificação inteira foi convertida em checklist por etapa em `Handoffs/HANDOFF - Pendências por etapa.md` (coluna *Origem* liga cada item a esta especificação; a seção *substituído* lista o que mudou). Os cards antigos do Trello podem ser descartados.
