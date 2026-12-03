# HANDOFF — Pendências do projeto por etapa (espelho do Trello)

Criado em 03/12/2026 e refeito no mesmo dia, depois do fluxo de trabalho que o
auditor descreveu. Substitui os cards antigos: cobre a especificação original
inteira (Macros 1 a 12, as 12 etapas da Macro 1, arquitetura e itens soltos) e
tudo o que foi decidido depois. O texto entre parênteses é a origem do item.
O formato em linhas com "-" é proposital: é colado direto no Trello. O auditor
dá baixa lá; o chat marca aqui com "(FEITO dd/mm)".

A avaliação de 03/12 foi aprovada pelo auditor no mesmo dia (resposta "a) de acordo").

```
REGRAS FIXAS (valem para toda macro, não são tarefas)
- Base única: a Base de dados é a única fonte de verdade; controles e fichas só consomem (Arquitetura geral)
- Gravação só por macro: ninguém digita na Base (Arquitetura geral)
- Power Query só lê: o Controle lê a Base só pelo Power Query, sem vínculo externo (Arquitetura geral)
- Aba QB_ intocável: nenhuma macro grava em aba importada (Arquitetura geral)
- Sem atualização ao abrir: o Power Query só atualiza depois de gravar ou por botão (Arquitetura, Macro 4)
- Sem lock, retry ou timeout: só conferência por ID com recibos (Arquitetura geral)
- Escala 7 a 10 usuários: o desenho serve à equipe maior sem mudar a lógica (Arquitetura geral)
- Simples de manter: Power Query só por cliques; a complexidade fica no código (Diretriz 02/12)
- Nomes de aba: B_ Base, QB_ consulta da Base, O_ trabalho, QO_ controles futuros (Diretriz 03/12)
- Não ordenar as abas B_: o caso C<n> é a linha n do Comercial e do Jurídico (Medição 03/12)
- Ficha é cópia de leitura: o que a macro escreve nela vem da Base e pode ser refeito; só o histórico comercial é do usuário (Fluxo 03/12)

ETAPA 1 - MVP

Preparação
- 1.1 Repositório, histórico limpo: recriar o repositório sem as cópias com dado de cliente (FEITO 03/12)
- 1.2 Power Query, novo endereço: consulta da Base apontada para o site Setor de controladoria (FEITO 03/12)
- 1.3 O_Cadastro, listas quebradas: repontar as listas com #REF! do formulário de Tarefas (AC13, AC15); V19 e V21 caem junto com o formulário de Histórico (decidido 03/12)
- 1.4 Modelos no repositório: modelos vazios da ficha e do checklist em Modelos/ (FEITO 03/12)

Manutenção (painel do administrador)
- 1.5 Aba de configuração, máquinas: tabela de máquinas e caminhos que as macros consultam (Herança SF)
- 1.6 Painel do administrador: aba com os botões de manutenção (03/12)
- 1.7 Importar dados, máquinas do SF: trazer as máquinas já cadastradas no SF (02/12)
- 1.8 Importar dados, consultas do Power Query: criar ou corrigir consultas por arquivo, sem editar à mão (03/12)
- 1.9 Configurar PC: cadastrar a máquina e conferir o que ela precisa (Herança SF)
- 1.10 Atualizar módulos, esqueleto: instalar o código novo e enviar a estrutura da planilha ao chat (Herança SF)
- 1.11 Reinstalar M3: consertar o Atualizar módulos se ele quebrar (Herança SF)
- 1.12 Corrigir botões: consertar botão que o SharePoint faz abrir um 2º Excel (Herança SF)
- 1.13 Biblioteca comum: funções compartilhadas por todas as macros (Herança SF)

Motor de lançamento (usado por todo botão Cadastrar/Registrar, Macro 1 etapas 1 a 12)
- 1.14 Preparar e restaurar ambiente: desligar tela, eventos e alertas no início e religar sempre no fim (M1 etapas 1 e 12)
- 1.15 Tratamento de erro: erro não trava o arquivo; registra, restaura e encerra (M1 etapa 12, item On error)
- 1.16 Log das execuções: data, hora, usuário, macro, caso, status e observação, no início e no fim (M1, Macro 11)
- 1.17 Validar formulário: obrigatórios, "Selecione uma opção", datas, números, código, uso 1x por caso, fase (M1 etapa 2)
- 1.18 Confirmar antes de gravar: caixa com cliente, caso, tipo e campos críticos, Sim/Não (M1 etapa 3)
- 1.19 Gravação segura, recibos: todo lançamento vira recibo; antes de gravar, recupera o que ficou para trás (substitui a M1 etapa 4)
- 1.20 Conflito do OneDrive, recuperação: reconhecer a cópia de conflito e puxar as linhas que faltam (03/12)
- 1.21 Backup da Base, 10 últimos: cópia antes de cada gravação, apagando a mais antiga (03/12)
- 1.22 Abrir a Base invisível: abrir, conferir que abriu e fechar sem salvar se algo falhar (M1 etapa 5)
- 1.23 Validar a estrutura da Base: aba, tabela e colunas existem; caso duplicado; conflito de código (M1 etapa 6)
- 1.24 Padronizar os dados: espaços, maiúsculas, datas, números, links com https://, vazios (M1 etapa 7)
- 1.25 Gravar na 1ª linha vazia: preencher a 1ª linha livre da tabela e reler para confirmar (substitui o ListRows.Add)
- 1.26 Alinhamento caso x linha: conferir que o caso está na linha certa do Comercial e do Jurídico (Medição 03/12)
- 1.27 Salvar e fechar a Base: salvar, esperar meio segundo e fechar (M1 etapa 9)
- 1.28 Atualizar só as consultas: tabelas do Power Query, sem recálculo geral nem pivôs (M1 etapa 10)
- 1.29 Limpar o formulário: limpar campos, restaurar listas, mensagem de sucesso (M1 etapa 11)
- 1.30 Gravar na ficha do cliente: escrever na aba certa da ficha o que foi gravado na Base (Fluxo 03/12)

Cadastro comercial (fluxo passo 2)
- 1.31 Cadastro comercial na Base: formulário 1 grava na B_Comercial (Macro 1)
- 1.32 Pasta do cliente: criar em Setor de acolhimento\<área>, nome "C0000000 - Nome [SERVIÇO]" (Fluxo 03/12; regra da área a definir)
- 1.33 Ficha do cliente: criar a ficha a partir do modelo, já preenchida com os dados do cadastro (Fluxo 03/12, substitui a Macro 8)
- 1.34 Abrir a pasta: abrir o Explorer na pasta do cliente ao terminar (Fluxo 03/12)
- 1.35 Checklist de documentação: copiar o modelo para a pasta do cliente, um por cliente (Fluxo 03/12, confirmado)

Jurídico (fluxo passos 3, 4 e 5)
- 1.36 Cadastro jurídico: formulário 2 grava na B_Jurídico e na aba C.Jurídico da ficha (Macro 1, Fluxo 03/12)
- 1.37 Registrar andamentos: botão da O_Jurídico grava na B_Histórico e no histórico jurídico da ficha os casos com data de hoje na última atualização; avisa se não houver; lembrete acima do botão (Macro 9, Fluxo 03/12)
- 1.38 Trânsito em julgado: formulário 3 grava na B_Jurídico e na ficha (Macro 1, Fluxo 03/12)
- 1.45 Modelo da ficha, ajuste: tirar as abas auxiliares antigas B.Jurídico e B.Histórico e criar a aba de histórico jurídico (Fluxo 03/12)
- 1.39 Refazer ficha: botão que reescreve as abas da ficha a partir da Base, se uma escrita falhar (Fluxo 03/12)

Produtividade (fluxo passo 6, pronta agora e usada depois)
- 1.40 Cadastro de tarefas: formulário 4 grava na B_Tarefas (Macro 1, Fluxo 03/12)

Abrir, fechar, atualizar e salvar
- 1.41 Atualizar consultas, painel: escolher quais consultas atualizar, todas marcadas por padrão, inclui as abas dos estagiários (Macro 10 parte 1)
- 1.42 Ao abrir: não atualizar o Power Query; registrar a abertura (Macro 4)
- 1.43 Ao fechar: salvar e registrar o fechamento (Macro 5)
- 1.44 Salvamento por evento: salvar ao lançar, ao fechar e 10 min após atualizar o Power Query (item solto)

ETAPA 2 - OTIMIZAÇÃO (quando sobrar tempo)
- 2.1 Relatórios de produtividade: pontuação mensal, metas e bônus a partir da B_Tarefas (Fluxo 03/12, controle tático)
- 2.2 Ocultar QB_Tarefas: esconder a única aba QB_ visível (Medição 03/12)
- 2.3 Modo view, estagiários: modo de exibição pessoal na aba comercial, por botão (item solto)
- 2.4 Filtros, menu lateral: até 3 filtros por aba; nunca em coluna com fórmula ou formatação condicional (item solto)
- 2.5 Pesquisa por código: busca o caso e preenche o formulário, sem abrir a Base (Macro 7)
- 2.6 Atualizar relatórios: botão separado para tabelas dinâmicas e painéis (Macro 10 parte 2)
- 2.7 Desbloqueio do gestor: senha, desprotege, mostra abas técnicas, registra no log (Macro 2)
- 2.8 Bloqueio manual: protege, oculta abas técnicas, registra no log (Macro 3)
- 2.9 Proteger ao abrir e ao fechar: garantir abas protegidas e técnicas ocultas (Macros 4 e 5)
- 2.10 Acesso à Base, permissão: restringir quem abre a Base pela permissão do SharePoint (item solto)
- 2.11 Registro de versões de macro: formulário que grava na B_Macros (item solto)
- 2.12 Senha gov.br, segurança: decidir se e como guardar senha de cliente (Medição 03/12)
- 2.13 O_Movts, Meu processo: refazer ou eliminar a aba conforme o novo portal (03/12)
- 2.14 Painel de erros: ligar o botão Ligar/Desligar da O_Erros (Medição 03/12)
- 2.15 Desempenho do arquivo: reduzir fórmulas pesadas e as 10.000 linhas pré-criadas (Medição 03/12)
- 2.16 Power Query, arquivo exato: apontar a consulta direto para a Base, para atualizar mais rápido (03/12)
- 2.17 Diagnóstico: conferência de prontidão do arquivo e da máquina (Herança SF)
- 2.19 Pasta do cliente, status: acrescentar [CONCLUÍDO]/[ENCERRADO] ao nome quando o caso termina (Fluxo 03/12)
- 2.18 Barra de atalho do Excel: relembrar o que era e decidir se vale (item solto)

ETAPA 3 - SÓ SE UM DIA FOR NECESSÁRIO
- 3.1 Senha no VBA: esconde o código; impede o Atualizar módulos (Macro 12)
- 3.2 Input universal, versão 3.0: lançamento único, com histórico e correção de lançamentos (Arquitetura, obs. v3.0)
- 3.3 Log de alterações: histórico de cada mudança manual (item solto)
- 3.4 Caso por código, não por linha: desacoplar Jurídico e Comercial da posição da linha (Medição 03/12)
- 3.5 Controles tático, estratégico e B.I.: arquivos que puxam do Operacional, abas QO_ (Estrutura macro)
- 3.6 Python: só se surgir tarefa de site ou PDF que o VBA não faça (02/12)
- 3.7 Consulta de Macros: trazer a B_Macros ao Controle (Medição 03/12)
- 3.8 Histórico comercial na Base: só se um relatório precisar dele; hoje fica só na ficha (decidido 03/12)

SUBSTITUÍDO DA ESPECIFICAÇÃO ORIGINAL (não reaparece)
- M1 etapa 4 "Base em uso por outro usuário": virou 1.19 e 1.20, porque com OneDrive a verificação nunca enxerga o outro usuário
- M1 etapa 8 "ListRows.Add": virou 1.25, porque as tabelas já têm 10.000 linhas criadas
- "Sem arquivo auxiliar": virou recibos e backups (decisão do auditor de 03/12)
- Sistema de lock complexo: continua fora
- Macro 8 "Ficha do cliente no Controle": virou a ficha-arquivo na pasta do cliente, 1.33 (Fluxo 03/12)
- Abas auxiliares antigas da ficha: saem; a macro escreve direto na ficha (Fluxo 03/12)
- Formulário de Histórico do O_Cadastro: sai; comercial vai na ficha, jurídico pela O_Jurídico (decidido 03/12)
```
