# HANDOFF — Regras do motor de lançamento e do cadastro comercial

Respostas do auditor em 04/12/2026 às perguntas P1–P9 (itens 1.14 a 1.35 do
`Pendências.txt`). Decisão dele **não se desfaz sem perguntar** (regra herdada do SF).

| # | Tema | Decisão do auditor (04/12/2026) |
|---|---|---|
| P1 | Log das execuções | *(em aberto — a pergunta foi lida como "onde gravam os cadastros"; reformulada na resposta de 04/12)* |
| P1' | Onde cada cadastro grava | form. 1 (Comercial) → `B_Comercial`; form. 2 e 3 (Jurídico 1 e 2) → `B_Jurídico`; form. 4 (Tarefas) → `B_Tarefas` |
| P2 | Formulário → coluna da Base | *"os rótulos são iguais mas precisa revisar"* → **(a)**: casa pelo nome e o que divergir vai numa tabela de correspondência na `O_Admin.`, gerada pelo Importar dados; a `O_Admin.` é de uso exclusivo do chat |
| P3 | Serviço/parceria na `B_Comercial` | *"não precisa adicionar na tabela comercial, essa informação já é cadastrada no formulário 2"* — ver o conflito com P7 na resposta de 04/12 |
| P4 | Obrigatório | todo campo cujo rótulo tem `*` |
| P5 | Caixa de confirmação | **(a)** todos os campos preenchidos, resumidos |
| P6 | Pasta técnica | `Setor de controladoria - Documentos\Arquivos de automações\` |
| P7 | Duplicidade no comercial | *"não tem problema o cliente ser repetido desde que o serviço seja diferente […] se o serviço e o nome coincidirem aí sim temos problema de duplicidade a ser verificado com um aviso diferente de cuidado, agora se não coincidir pode apenas ser um aviso de confirmação […] o ideal é o telefone porque o cpf não temos ainda"* |
| P8 | Fase compatível | **adiado**: *"deixar a responsabilidade por manter atualizada a fase ao usuário mesmo manualmente por ora em função do risco silencioso de ocorrer exceções à regra"* |
| P9 | Depois de cadastrar | limpa tudo menos **Registrador(a)**; listas voltam para `Selecione uma opção ▼`; datas com `=HOJE()` continuam fórmula |
