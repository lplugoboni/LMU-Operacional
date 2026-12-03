# Manual resumido — Fluxo de trabalho do Controle Operacional

**Versão de 03/12/2026.** Descreve como a ferramenta FUNCIONARÁ ao fim da
Etapa 1 (MVP). Os passos marcados *(PROPOSTA)* aguardam confirmação. Mudou o
fluxo, muda este manual — o chat o mantém atualizado.

---

## Os arquivos e para que servem

| Arquivo | Onde fica | Quem mexe | Para quê |
|---|---|---|---|
| **Controle - Operacional** | `Setor de controladoria - Documentos` | toda a equipe | formulários, controles do dia a dia e botões |
| **Base de dados** | mesma pasta | **só as macros** | guarda tudo o que foi lançado — é a fonte da verdade |
| **Ficha do cliente** | pasta de cada cliente | atendente e jurídico | resumo do cliente, triagem e históricos |
| **Checklist de documentação** | *(a confirmar: pasta do cliente ou arquivo único)* | quem executa a tarefa | pedir e controlar a entrega de documentos |

**Regra de ouro:** ninguém digita na `Base de dados`. Tudo entra pelos
formulários do `Controle - Operacional` e pelos botões.

## Os nomes das abas

- **`B_`** — tabela da Base de dados.
- **`QB_`** — cópia da Base dentro do Controle (Power Query). **Não mexer.**
- **`O_`** — aba de trabalho: dados da Base + campos de fundo **branco** que o usuário preenche.
- **`QO_`** — reservado para os controles futuros (tático, estratégico, financeiro).

---

## O fluxo, passo a passo

### 1. Primeiro contato
O lead chega pelo chat de atendimento.

### 2. Cadastro comercial — atendente
1. Aba **`O_Cadastro`** → preencher o formulário **Comercial** → **Cadastrar**.
2. A macro, sozinha:
   - grava o cliente na Base;
   - cria a **pasta do cliente** e a **ficha do cliente** já preenchida;
   - atualiza o Controle;
   - abre a pasta do cliente no Explorer.
3. Abrir a **ficha** e o **checklist de documentação** e fazer o atendimento:
   - preencher a **triagem** na ficha;
   - conferir se há pedidos anteriores e registrar na aba **`C.Histórico`** da ficha.
4. Acompanhar o follow-up na aba **`O_Comercial`**, nos campos de fundo branco.
5. **Ao parar o atendimento** (fim do expediente ou interrupção): escrever na
   `C.Histórico` da ficha **onde parou e qual o próximo passo**. *(PROPOSTA:
   direto na ficha, sem formulário.)*

### 3. Cadastro jurídico — após o fechamento do contrato
1. **`O_Cadastro`** → formulário **Jurídico** → **Cadastrar**.
2. A macro grava o caso na Base **e** na aba **`C.Jurídico`** da ficha, e atualiza o Controle.

### 4. Acompanhamento do caso — gestor
1. Follow-up e prazos pela aba **`O_Jurídico`**.
2. Tarefas da equipe no **Trello** (quadro próprio).
3. Ao avançar o caso: marcar o estado na `O_Jurídico` com a **data de hoje** em
   *Última atualização* → botão **Registrar**. A macro grava o andamento na Base
   **e** no histórico jurídico da ficha. Se nenhuma linha tiver a data de hoje,
   ela avisa.
4. Intimações: lançar na **`O_Movts`**, criar as tarefas no Trello e atualizar o
   follow-up. Casos administrativos: consultar no **Gerid** e seguir o mesmo
   caminho. *(A `O_Movts` será revista com o portal "Meu processo".)*

**4.1** — quem executa a tarefa pede e controla os documentos pelo
**checklist de documentação**.

### 5. Trânsito em julgado
1. **`O_Cadastro`** → formulário **Jurídico 2 (pós-trânsito)** → **Registrar**.
2. A macro grava na Base e na ficha e atualiza o Controle.
3. Atualizar a **fase** na `O_Jurídico`, encerrando o caso.

### 6. Produtividade — fim de cada dia *(pronto no MVP, uso depois)*
1. **`O_Cadastro`** → formulário **Tarefas** → **Registrar**.
2. A macro grava na Base. Os relatórios de pontuação, metas e bônus virão com o
   controle tático.

---

## Quando algo der errado

| Situação | O que fazer |
|---|---|
| A macro mostrou um aviso | ler a mensagem até o fim — ela diz o que faltou |
| Um lançamento parece não ter entrado | rodar qualquer lançamento ou o botão de atualizar: a macro **recupera sozinha** o que ficou para trás |
| A ficha ficou incompleta | botão **Refazer ficha** — ela é reescrita a partir da Base |
| Erro que não se resolve | avisar o administrador; o log da macro registra o que aconteceu |

## Para o administrador

- Botões de manutenção ficam no **painel do administrador**.
- Código novo chega pelo **Atualizar módulos**.
- A documentação técnica completa está em `Handoffs/` no repositório;
  `HANDOFF - Mapa dos arquivos.md` diz como cada aba e tabela foi montada.
