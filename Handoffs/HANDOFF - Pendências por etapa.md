# HANDOFF — Pendências do projeto por etapa (espelho do Trello)

**Criado em 03/12/2026; refeito no mesmo dia** a pedido do auditor, para
**substituir os cards antigos**: cobre a especificação original inteira (as
Macros 1 a 12, as 12 etapas da Macro 1, a arquitetura geral e os itens soltos —
`HANDOFF - Checklist e especificação original.md`) mais tudo que foi decidido
depois. A coluna **Origem** diz de onde veio cada item, para o card antigo poder
ser descartado sem perder nada.

Critérios de etapa (auditor, 02/12/2026): velocidade de implementação, impacto
contra erro e falha silenciosa, escala sem complicar o layout. O auditor dá
baixa no Trello; o chat atualiza este arquivo.

## REGRAS FIXAS (não são tarefas — valem para toda macro)

| Palavras-chave | Regra | Origem |
|---|---|---|
| Base única | a `Base de dados` é a única fonte de verdade; os controles só consomem | Arquitetura geral |
| Gravação só por macro | ninguém digita na Base; toda gravação é por macro | Arquitetura geral |
| Power Query só lê | o Controle lê a Base só pelo Power Query; nada de vínculo externo clássico | Arquitetura geral |
| Aba QB_ intocável | nenhuma macro grava em aba importada pelo Power Query | Arquitetura geral |
| Sem refresh ao abrir | o Power Query só atualiza depois de gravar ou por botão | Arquitetura geral · Macro 4 |
| Sem lock · retry · timeout | nada de trava complexa; o que existe é conferência por ID (recibos) | Arquitetura geral |
| Escala 7–10 usuários | o desenho tem de servir a equipe maior sem mudar a lógica | Arquitetura geral |
| Simples de manter | Power Query só por cliques; complexidade fica no código | Diretriz 02/12 |
| Nomes de aba | `B_` Base · `QB_` consulta da Base · `O_` trabalho · `QO_` controles futuros | Diretriz 03/12 |
| Não ordenar as B_ | o caso `C<n>` é a linha n do Comercial e do Jurídico; ordenar desalinha | Medição 03/12 |

## ETAPA 1 — MVP (o essencial para retomar a operação)

### Preparação
| # | Palavras-chave | O que é | Origem |
|---|---|---|---|
| 1.1 | ✅ Repositório · histórico limpo | recriar o repositório para descartar as cópias com dado de cliente — **feito 03/12** | 03/12 |
| 1.2 | Power Query · novo endereço | apontar a consulta da Base para o site Setor de controladoria | 03/12 |
| 1.3 | O_Cadastro · listas quebradas | repontar as 4 listas suspensas com `#REF!` (V19, V21, AC13, AC15) | Medição 03/12 |

### Manutenção (painel do administrador)
| # | Palavras-chave | O que é | Origem |
|---|---|---|---|
| 1.4 | Aba de configuração · máquinas | tabela de máquinas e caminhos que as macros consultam | Herança SF |
| 1.5 | Painel do administrador | aba auxiliar com os botões de manutenção | 03/12 |
| 1.6 | Importar dados · máquinas do SF | trazer as máquinas já cadastradas no projeto SF | 02/12 |
| 1.7 | Configurar PC | cadastrar a máquina e conferir o que ela precisa | Herança SF |
| 1.8 | Atualizar módulos · esqueleto | instalar o código novo e enviar a estrutura da planilha ao chat | Herança SF |
| 1.9 | Reinstalar M3 | consertar o Atualizar módulos se ele quebrar | Herança SF |
| 1.10 | Corrigir botões | consertar botão que o SharePoint faz abrir um 2º Excel | Herança SF |
| 1.11 | Biblioteca comum | funções compartilhadas por todas as macros | Herança SF |

### Motor de lançamento (o que TODO botão Cadastrar usa — Macro 1, etapas 1 a 12)
| # | Palavras-chave | O que é | Origem |
|---|---|---|---|
| 1.12 | Preparar · restaurar ambiente | desligar tela/eventos/alertas no início e religar sempre no fim, mesmo com erro | M1 etapas 1 e 12 |
| 1.13 | Tratamento de erro | erro não trava o arquivo: registra, restaura e encerra | M1 etapa 12 · item "On error" |
| 1.14 | Log das execuções | data, hora, usuário, macro, código do caso, status e observação — no início e no fim | M1 etapas 1 e 12 · Macro 11 |
| 1.15 | Validar formulário | obrigatórios, "Selecione uma opção", datas, números, formato do código, uso 1x por caso, fase compatível | M1 etapa 2 |
| 1.16 | Confirmar antes de gravar | caixa com cliente, caso, tipo e campos críticos — Sim/Não | M1 etapa 3 |
| 1.17 | Gravação segura · recibos | todo lançamento vira recibo; antes de gravar, recupera o que ficou para trás, em ordem | 03/12 · **substitui a M1 etapa 4** |
| 1.18 | Conflito do OneDrive · recuperação | reconhecer a cópia `Base de dados-<PC>` e puxar as linhas que faltam | 03/12 |
| 1.19 | Backup da Base · 10 últimos | cópia antes de cada gravação, apagando a mais antiga | 03/12 |
| 1.20 | Abrir a Base invisível | abrir, conferir que abriu e fechar sem salvar se algo falhar | M1 etapa 5 |
| 1.21 | Validar a estrutura da Base | aba, tabela e colunas existem; caso duplicado; conflito de código | M1 etapa 6 |
| 1.22 | Padronizar os dados | espaços, maiúsculas, datas, números, links com https://, vazios | M1 etapa 7 |
| 1.23 | Gravar na 1ª linha vazia | preencher a primeira linha livre da tabela (ela já tem 10.000 linhas criadas) e reler para confirmar | M1 etapa 8 · **substitui o ListRows.Add** |
| 1.24 | Alinhamento caso × linha | conferir que o caso está na linha certa do Comercial e do Jurídico antes de gravar | Medição 03/12 |
| 1.25 | Salvar e fechar a Base | salvar, esperar meio segundo e fechar | M1 etapa 9 |
| 1.26 | Atualizar só as consultas | refresh das tabelas do Power Query, sem recálculo geral nem pivôs | M1 etapa 10 |
| 1.27 | Limpar o formulário | limpar campos, restaurar listas e mensagem de sucesso | M1 etapa 11 |

### Botões de lançamento
| # | Palavras-chave | O que é | Origem |
|---|---|---|---|
| 1.28 | Cadastro · Comercial | botão Cadastrar grava na `B_Comercial` | Macro 1 |
| 1.29 | Cadastro · Jurídico 1 e 2 | botões Cadastrar gravam na `B_Jurídico` | Macro 1 |
| 1.30 | Cadastro · Histórico | botão Cadastrar grava na `B_Histórico` | Macro 1 |
| 1.31 | Andamentos do dia · Jurídico | lançar os andamentos com data de hoje na coluna de última atualização; avisar se não houver; lembrete acima do botão | Macro 9 · item solto |

### Abrir, fechar, atualizar e salvar
| # | Palavras-chave | O que é | Origem |
|---|---|---|---|
| 1.32 | Atualizar consultas · painel | escolher quais consultas atualizar, todas marcadas por padrão (inclui o refresh das abas dos estagiários) | Macro 10 parte 1 · item solto · 03/12 |
| 1.33 | Ao abrir | não atualizar o Power Query; registrar a abertura no log | Macro 4 |
| 1.34 | Ao fechar | salvar e registrar o fechamento no log | Macro 5 |
| 1.36 | Importar dados · consultas do Power Query | criar ou corrigir consultas por arquivo de importação, sem editar à mão (as atuais foram corrigidas à mão em 03/12) | 03/12 |
| 1.35 | Salvamento por evento | salvar ao lançar, ao fechar e 10 minutos depois de atualizar o Power Query; nada de salvar de tempo em tempo | item solto |

## ETAPA 2 — Otimização (quando sobrar tempo)

| # | Palavras-chave | O que é | Origem |
|---|---|---|---|
| 2.1 | Cadastro · Tarefas · produtividade | formulário de tarefas e pontuação, junto com o controle tático | Macro 1 · 03/12 |
| 2.2 | Ocultar QB_Tarefas | esconder a única aba `QB_` visível | Medição 03/12 |
| 2.3 | Modo view · estagiários | modo de exibição pessoal na aba comercial, por botão | item solto · 03/12 |
| 2.4 | Filtros · menu lateral | até 3 filtros prontos por aba; nunca em coluna com fórmula ou formatação condicional | item solto |
| 2.5 | Pesquisa por código | buscar o caso na tabela importada e preencher o formulário, sem abrir a Base | Macro 7 |
| 2.6 | Ficha do cliente | tela só de leitura com tudo do cliente, sem abrir a Base | Macro 8 |
| 2.7 | Atualizar relatórios | botão separado para tabelas dinâmicas e painéis | Macro 10 parte 2 |
| 2.8 | Desbloqueio do gestor | senha → desprotege abas e estrutura, mostra abas técnicas, registra no log | Macro 2 |
| 2.9 | Bloqueio manual | protege abas e estrutura, oculta abas técnicas, registra no log | Macro 3 |
| 2.10 | Proteger ao abrir e ao fechar | garantir abas protegidas e técnicas ocultas | Macros 4 e 5 (parte da proteção) |
| 2.11 | Acesso à Base · permissão | restringir quem abre a Base pela permissão da pasta no SharePoint | item solto |
| 2.12 | Registro de versões de macro | formulário que grava na `B_Macros` (versão, data, macro, regra) | item solto (card de macros) |
| 2.13 | Senha gov.br · segurança | decidir se e como guardar senha de cliente | Medição 03/12 |
| 2.14 | O_Movts · Meu processo | refazer ou eliminar a aba de movimentações conforme o novo portal | 03/12 |
| 2.15 | Painel de erros | ligar o botão Ligar/Desligar da `O_Erros` | Medição 03/12 |
| 2.16 | Desempenho do arquivo | reduzir fórmulas pesadas e as 10.000 linhas pré-criadas | Medição 03/12 |
| 2.17 | Diagnóstico | conferência de prontidão do arquivo e da máquina | Herança SF |
| 2.19 | Power Query · arquivo exato | a consulta-mãe lista TODOS os arquivos do site antes de filtrar; apontar direto para a Base deixa a atualização mais rápida | 03/12 |
| 2.18 | Barra de atalho do Excel | relembrar o que era e decidir se vale | item solto |

## ETAPA 3 — Só se um dia for necessário

| # | Palavras-chave | O que é | Origem |
|---|---|---|---|
| 3.1 | Senha no VBA | esconder o código; impede o Atualizar módulos | Macro 12 |
| 3.2 | Input universal · versão 3.0 | planilha única de lançamento, com histórico e correção de lançamentos anteriores | Arquitetura (obs. v3.0) |
| 3.3 | Log de alterações | histórico de cada mudança manual | item solto |
| 3.4 | Caso por código, não por linha | desacoplar Jurídico e Comercial da posição da linha | Medição 03/12 |
| 3.5 | Controles tático · estratégico · B.I. | arquivos que puxam do Operacional (`QO_`) | Estrutura macro |
| 3.6 | Python | só se surgir tarefa de site ou PDF que o VBA não faça | 02/12 |
| 3.7 | Consultas de Histórico e Macros | trazer ao Controle as tabelas da Base que hoje não têm consulta | Medição 03/12 |

## O que da especificação original foi SUBSTITUÍDO (para não reaparecer)

| Original | Substituído por | Por quê |
|---|---|---|
| M1 etapa 4 — "verificar se a Base está aberta por outro usuário" | 1.17 recibos + 1.18 recuperação | com OneDrive cada máquina abre a sua cópia; a verificação nunca enxerga o outro |
| M1 etapa 8 — `ListRows.Add` | 1.23 gravar na 1ª linha vazia | as tabelas já têm 10.000 linhas criadas |
| "Sem arquivo auxiliar" | recibos e backups | pedido do auditor de 03/12 (recuperação automática) |
| "Sistema de lock complexo" | — (continua fora) | — |
