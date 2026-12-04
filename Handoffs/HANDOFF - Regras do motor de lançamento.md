# HANDOFF — Regras do motor de lançamento e do cadastro comercial

Respostas do auditor em 04/12/2026 às perguntas P1–P9 (itens 1.14 a 1.35 do
`Pendências.txt`). Decisão dele **não se desfaz sem perguntar** (regra herdada do SF).

| # | Tema | Decisão do auditor (04/12/2026) |
|---|---|---|
| P1 | Log das execuções | **(a)** um arquivo de texto por execução em `Arquivos de automações\Logs\` (sem conflito no OneDrive); o Atualizar módulos copia os novos para o repositório - *"conforme fazíamos com o projeto de SF"* (04/12) |
| P1' | Onde cada cadastro grava | form. 1 (Comercial) → `B_Comercial`; form. 2 e 3 (Jurídico 1 e 2) → `B_Jurídico`; form. 4 (Tarefas) → `B_Tarefas` |
| P2 | Formulário → coluna da Base | *"os rótulos são iguais mas precisa revisar"* → **(a)**: casa pelo nome e o que divergir vai numa tabela de correspondência na `O_Admin.`, gerada pelo Importar dados; a `O_Admin.` é de uso exclusivo do chat |
| P3 | Serviço/parceria na `B_Comercial` | **não** se cria coluna na Base. Na fase comercial o serviço mora na coluna manual **`Serviço`** da `O_Comercial` (col. AB, fundo branco, atualizável no atendimento); o cadastro jurídico o leva para a `B_Jurídico` depois. Parceria/parceiro do formulário comercial só decidem a PASTA |
| P4 | Obrigatório | todo campo cujo rótulo tem `*` |
| P5 | Caixa de confirmação | **(a)** todos os campos preenchidos, resumidos |
| P6 | Pasta técnica | `Setor de controladoria - Documentos\Arquivos de automações\` |
| P7 | Duplicidade no comercial | *"não tem problema o cliente ser repetido desde que o serviço seja diferente […] se o serviço e o nome coincidirem aí sim temos problema de duplicidade a ser verificado com um aviso diferente de cuidado, agora se não coincidir pode apenas ser um aviso de confirmação […] o ideal é o telefone porque o cpf não temos ainda"* |
| P8 | Fase compatível | **adiado**: *"deixar a responsabilidade por manter atualizada a fase ao usuário mesmo manualmente por ora em função do risco silencioso de ocorrer exceções à regra"* |
| P9 | Depois de cadastrar | limpa tudo menos **Registrador(a)**; listas voltam para `Selecione uma opção ▼`; datas com `=HOJE()` continuam fórmula |

## Como a duplicidade (P7) é conferida — esclarecido pelo auditor em 04/12/2026

> *"o que a ferramenta deveria fazer seria conferir na aba B_jurídico ou B_comercial se há um nome ou telefone igual + serviço"*

Sem abrir a Base, pelas tabelas importadas do Controle (`TQB_Comercial`, `TO_Comercial`, `TQB_Jurídico`):

| Encontrado | Aviso |
|---|---|
| mesmo **nome + serviço** ou mesmo **telefone + serviço** | **CUIDADO: possível duplicidade** (Sim/Não) |
| mesmo nome ou telefone com **outro** serviço | confirmação simples: *"já existe caso C… deste cliente, deseja continuar?"* |

O serviço de cada caso existente vem da `B_Jurídico` quando houver; senão, da coluna `Serviço` da `O_Comercial` (mesma linha do caso).

## O que o cadastro comercial grava e onde (proposta de 04/12/2026)

| Campo do formulário | Destino |
|---|---|
| Data do registro, Registrador(a), Atendente inicial, Nome do(a) cliente, Nome do(a) representante, Telefone, Data/Horário do 1º contato, Data/Horário da 1ª resposta humana, Sigla de origem, Cód. de origem | `B_Comercial` (Base), 1ª linha vazia |
| Serviço | `O_Comercial` (Controle), coluna `Serviço`, na linha do caso novo |
| O caso será realizado em parceria?, Nome do(a) parceiro(a) | só a PASTA (não se grava) |
| — | `Já possui caso anterior?` da `B_Comercial`: a macro preenche `Sim`/`Não` pela conferência de duplicidade |

## Padronização dos dados (pedido do auditor, 04/12/2026)

> *"a filosofia é reduzir ao máximo erros humanos silenciosos"* — a macro padroniza
> sozinha e só pede ajuda quando não dá para decidir.

Regras pelo **rótulo do campo**, alinhadas ao que a Base já tem (medido em 04/12):

| Campo | Padrão gravado | Recusa quando |
|---|---|---|
| Telefone | `55` + DDD + número, só dígitos (12 ou 13) | sem DDD (8–9 dígitos) ou tamanho estranho |
| CPF | 11 dígitos | dígito verificador não confere |
| Nº do processo | 20 dígitos → `NNNNNNN-DD.AAAA.J.TR.OOOO`; protocolo administrativo fica só com dígitos | — |
| Nº do benefício (NB) | só dígitos | sem dígito nenhum |
| Nomes | iniciais maiúsculas; `da/de/do/das/dos/e` minúsculas | — |
| E-mail | minúsculo | sem `@` ou sem domínio |
| Link | com `https://` | — |
| Valores (R$) | número | não numérico |
| Data / Horário | data / hora reais | ilegível |

- **`N/A` conta como respondido** (auditor, 04/12).
- **Parceria = Sim exige o nome do parceiro** (que não pode ser N/A).
