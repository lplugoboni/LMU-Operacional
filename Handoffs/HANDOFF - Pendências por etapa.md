# HANDOFF — Pendências do projeto por etapa (espelho do Trello)

**Criado em 03/12/2026**, a pedido do auditor. Critérios de classificação
(dele, 02/12/2026): velocidade de implementação, impacto contra erro e falha
silenciosa, e escala sem complicar o layout. Quem dá baixa é o auditor no
Trello; o chat atualiza este arquivo quando um item muda de etapa ou é concluído.

## ETAPA 1 — MVP (o essencial para retomar a operação)

| # | Palavras-chave | O que é |
|---|---|---|
| 1.1 | Repositório · histórico limpo | apagar e recriar o `LMU-Operacional` no GitHub para descartar as cópias com dado de cliente |
| 1.2 | Power Query · novo endereço | apontar a consulta `QB_Base_de_dados` para o site **Setor de controladoria** (era `Setoresgerais`) |
| 1.3 | O_Cadastro · listas quebradas | repontar as 4 listas suspensas com origem `#REF!` (V19, V21, AC13, AC15) |
| 1.4 | Aba de configuração · TB_COMPUTADOR | tabela de máquinas e caminhos que todas as macros consultam |
| 1.5 | Painel do administrador | aba auxiliar com os botões de manutenção |
| 1.6 | Importar dados · máquinas do SF | trazer as máquinas já cadastradas no projeto SF |
| 1.7 | Configurar PC | cadastrar a máquina e conferir o que ela precisa (git, caminhos) |
| 1.8 | Atualizar módulos · esqueleto | instalar no Excel o código novo e enviar a estrutura da planilha ao chat |
| 1.9 | Reinstalar M3 | consertar o Atualizar módulos se ele quebrar |
| 1.10 | Corrigir botões | consertar botão que o SharePoint faz abrir um 2º Excel |
| 1.11 | Biblioteca comum (GeralUtils) | funções compartilhadas por todas as macros (achar tabela, coluna, salvar) |
| 1.12 | Log das macros | registrar data, hora, usuário, macro, caso e status de cada execução |
| 1.13 | Gravação segura na Base · recibos | todo lançamento vira recibo; antes de gravar, recupera o que ficou para trás |
| 1.14 | Backup da Base · 10 últimos | cópia da Base antes de cada gravação, apagando a mais antiga |
| 1.15 | Conflito do OneDrive · recuperação automática | reconhecer a cópia `Base de dados-<PC>` e puxar as linhas que faltam |
| 1.16 | Cadastro · Comercial | botão Cadastrar do formulário comercial grava na `B_Comercial` |
| 1.17 | Cadastro · Jurídico 1 e 2 | botões Cadastrar dos formulários jurídicos gravam na `B_Jurídico` |
| 1.18 | Cadastro · Histórico | botão Cadastrar do formulário de histórico grava na `B_Histórico` |
| 1.19 | Alinhamento caso × linha | a macro confere que o caso `C<n>` está na linha certa do Comercial e do Jurídico |
| 1.20 | Andamentos do dia · Jurídico | lançar os andamentos marcados com data de hoje, com aviso quando não houver |
| 1.21 | Atualizar consultas · painel | escolher quais consultas atualizar, todas marcadas por padrão |
| 1.22 | Ao abrir · ao fechar | nunca atualizar o Power Query ao abrir; salvar ao fechar |
| 1.23 | Salvamento por evento · erro | salvar após lançar; erro não trava o arquivo |

## ETAPA 2 — Otimização (quando sobrar tempo)

| # | Palavras-chave | O que é |
|---|---|---|
| 2.1 | Cadastro · Tarefas · produtividade | formulário de tarefas e pontuação dos funcionários (vai com o controle tático) |
| 2.2 | Ocultar QB_Tarefas | esconder a única aba `QB_` que ficou visível |
| 2.3 | Modo view · estagiários | modo de exibição pessoal na aba comercial, ativado por botão |
| 2.4 | Filtros · slicers · menu lateral | até 3 filtros prontos por aba para quem tem pouca familiaridade com Excel |
| 2.5 | Pesquisa por código | buscar o caso na tabela importada e preencher o formulário |
| 2.6 | Ficha do cliente | tela só de leitura com tudo do cliente reunido |
| 2.7 | Atualizar relatórios | botão separado para tabelas dinâmicas e painéis |
| 2.8 | Desempenho do arquivo | reduzir fórmulas pesadas e as 10.000 linhas pré-criadas |
| 2.9 | Bloqueio · desbloqueio do gestor | proteger e liberar abas com senha |
| 2.10 | Acesso à Base · permissão | restringir quem abre a Base pela permissão da pasta no SharePoint |
| 2.11 | Senha gov.br · segurança | decidir se e como guardar senha de cliente na planilha |
| 2.12 | O_Movts · Meu processo | refazer ou eliminar a aba de movimentações conforme o novo portal |
| 2.13 | Painel de erros (O_Erros) | ligar o botão Ligar/Desligar ao código |
| 2.14 | Diagnóstico | conferência de prontidão do arquivo e da máquina |
| 2.15 | Barra de atalho do Excel | relembrar o que era e decidir se vale |

## ETAPA 3 — Só se um dia for necessário

| # | Palavras-chave | O que é |
|---|---|---|
| 3.1 | Senha no VBA | esconder o código; bloqueia o Atualizar módulos |
| 3.2 | Input universal · versão 3.0 | planilha única de lançamento com correção de lançamentos anteriores |
| 3.3 | Caso por código, não por linha | desacoplar Jurídico × Comercial da posição da linha |
| 3.4 | Log de alterações célula a célula | histórico de cada mudança manual |
| 3.5 | Controles tático · estratégico · B.I. | novos arquivos que puxam do Operacional (`QO_`) |
| 3.6 | Python | só se surgir tarefa de site ou PDF que o VBA não faça |
| 3.7 | Consulta de B_Histórico · B_Macros | trazer ao Controle tabelas que hoje não têm consulta |
