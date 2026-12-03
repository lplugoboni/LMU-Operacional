# HANDOFF — Arquitetura do escritório (contexto de origem do projeto)

**Criado em 02/12/2026**, na retomada do projeto depois de ~8 meses parado. O
texto do auditor vai **literal** na seção 1: é a fonte. As seções seguintes são
a leitura que o chat fez dele, e se divergirem da seção 1, **vale a seção 1**.

---

## 1. O texto do auditor (02/12/2026) — literal

### Onde os arquivos moram

`D:\Onedrive - LMU\LMU Advogados\Setor de controladoria - Documentos` (no G15),
a mesma pasta do `Controle - Auditoria` do projeto SEFAZ-523. Conteúdo medido
pelo print do Explorer em 02/12/2026:

| Arquivo | Tipo | Tamanho | Modificado |
|---|---|---|---|
| `Arquivos antigos` | pasta | — | 01/12/2026 09:11 |
| `Base de dados` | **.xlsx** (sem macro) | 6.858 KB | 26/11/2026 13:16 |
| `Controle - Auditoria` | .xlsm | 39.702 KB | 01/12/2026 14:30 — é o do **projeto SF**, não deste |
| `Controle - Operacional` | **.xlsx** (sem macro) | 9.374 KB | 26/11/2026 17:05 |
| `Controle - Tráfego` | .xlsm | 1.213 KB | 26/10/2025 14:41 |

**Este projeto trabalha com DOIS arquivos: `Controle - Operacional` e
`Base de dados`.**

### Estrutura macro

```
1. Operacional (execução)
1.1 Contratação (RH)
1.2 Onboarding  (RH)
1.3 Marketing
1.4 Acolhimento (comercial)
1.5 Provas (documentação)
1.6 Jurídico
1.7 Controle (execução)
1.8 Pós-vendas  (comercial)
1.9 Financeiro
1.10 T.I.
1.11 Auditoria fiscal (temporário)
2. Tático  (qualidade e compliance)
2.1) Chamados
2.2) Atendimento
2.3) Marketing
2.4) Jurídico/Provas
3. Estratégico (métricas, revisão do nível tático e B.I.)
3.1) Followup do nível tático
3.2) Métricas e projeções (cálculo periódico estático)
3.3) B.I. (dashboards periódicos dinâmicos)
```

### Fluxo lógico

```
Formulários - Controle operacional
↓
Macros - Lançam os dados
↓
Base de dados - Operacional
↓
Power Query
↓
Abas com dados importados - Controle Operacional
↓
Fórmulas procx (referenciando as tabelas das abas)
↓
Abas de controle
↓
Usuário trabalha aqui
```

### Padrão cromático (Excel)

Fundo de planilha:
* Branco - Dados de inserção manual
* Lilás - Dados críticos de inserção manual
* Azul médio - Fórmulas com dados principais para uso de filtro
* Azul claro - Fórmulas com dados de importância média
* Verde água - Botões de macros
* Cinza médio - Fórmulas com dados complementares
* Cinza claro - Dados não editáveis de orientações

Fundo de cabeçalho, ID visual ou barra de pesquisas:
* Azul escuro, marinho ou médio

Fundo de abas:
* Azul escuro - Abas de orientações, fluxo e legendas
* Azul médio - Abas de controle
* Azul claro - Abas utilitárias
* Cinza médio - Abas banco de dados ou Powerquery

### Materiais

**A) Formulários:** Comercial · Jurídico 1 · Jurídico 2 · Tarefas

**B) Banco de dados:** Banco de dados - Operacional

**C.1) Controle Operacional — abas:**
- Formulários (comercial, jurídico, histórico, tarefas, apontamentos)
- Comercial (controle de follow-up) (apenas dados filtrados para follow-up)
- Prazos (controle de prazos jurídicos)
- Produtividade (controle de pontuação e bonificações)
- BD-Comercial
- BD-Jurídico (antiga aba processos)
- BD-Histórico (andamentos e proc./pedidos anteriores)
- BD-Tarefas
- BD-Apontamentos
- BD-Intimações

> Obs.: Versão 3.0: conterá também o histórico de todos os lançamentos
> realizados com data, responsável inclusive de lançamentos corrigidos - os
> dados não serão lançados mais manualmente mas por meio de sistema ou planilha
> de imput de dados universal que distribuirá os lançamentos às planilhas
> correspondentes com filtragem de identificação de erro de preenchimento e
> sistema de correção de lançamentos anteriores

**C.2) Controle tático (auditoria interna) (excel):** abas do comercial · aba do
marketing · aba de pontuação (registros). *Só o auditor opera, até haver ao
menos 4 estagiários.*

**C.3) Controle estratégico (excel):** abas resumidas do resultado do controle
tático · abas com métricas financeiras, marketing e de auditoria interna no
setor tático. *Só o auditor opera.*

**D) B.I.(s) (Excel/Power BI):** abas com dashboards das métricas do controle
estratégico. *Só o auditor opera, com delegação à T.I.*

### Equipe e máquinas

- **Hoje uma pessoa grava**; em breve **2 a 3**, conforme atendem no chat. A
  estrutura tem de comportar uso simultâneo, e o método de uso em equipe tem de
  ser definido.
- Máquinas: **todas as do projeto SF** (G15, SF, Galaxy, PC1/`PC0`, Expert,
  PC2) **+ 1 ou 2 ainda não cadastradas**. Os dados das máquinas existentes vêm
  do SF por uma **macro de importação**.
- Gravação: Excel **desktop** pela pasta sincronizada do SharePoint. Consulta:
  pode ser pelo SharePoint, abrindo a versão desktop, com **visualização
  única**.
- Há uma **checklist longa** de pendências, anotada antes da pausa de 8 meses;
  vai ser enviada para dar noção do todo e será revisada e feita aos poucos.

---

## 2. A leitura do chat — o que já se pode afirmar

| Fato | Consequência |
|---|---|
| `Controle - Operacional` é **.xlsx** | não guarda macro: tem de virar **.xlsm**, e isso **muda o nome do arquivo**. Quem aponta para ele (consultas do Power Query de outros controles, vínculos, atalhos) precisa ser conferido antes |
| `Base de dados` é **.xlsx** e é só **destino** | pode continuar .xlsx: quem grava nele é a macro do `Controle - Operacional` |
| a pasta é a mesma do `Controle - Auditoria` | o repositório **não** fica nela: um clone por máquina, fora do OneDrive (lição do SF de 10/09/2026) |
| os dados chegam às abas `BD-*` pelo **Power Query** | o caminho de origem da consulta tem de valer em **toda** máquina (cada uma tem um caminho local de OneDrive diferente) |
| macro só roda no Excel **desktop** | quem só consulta pode usar o navegador; quem lança, não |

## 3. Perguntas em aberto (respostas entram aqui, com data)

1. O Power Query lê a `Base de dados` pelo **caminho local** ou pela **URL do SharePoint**?
2. Os membros da equipe que lançam terão **git/repositório** na máquina, ou só o arquivo? (decide como o log deles chega ao repositório)
3. A `Base de dados` contém **dado pessoal de cliente** (nome, CPF, processo)? Decide o que pode ir ao repositório (ver o handoff de herança, seção LGPD).
4. Existe **ID único** de registro hoje na `Base de dados`? (sem ele não há correção de lançamento, que é o centro da versão 3.0)

### Respostas do auditor (02/12/2026, 2ª mensagem)

- **Pasta local do repositório:** `C:\Automações\LMU - Operacional` (criada por ele; vale para todas as máquinas do administrador, mesmo caminho).
- **Power Query:** fica no `Controle - Operacional` e puxa da `Base de dados` *"sem tratamentos de dados, apenas puxa de forma simples"*. Caminho local × URL: **a medir no próprio arquivo** (M das consultas).
- **Git só nas máquinas do administrador** (ele). Atendentes usam só o arquivo.
- **Dado pessoal:** há, mas poucos clientes efetivados; *"a maioria é contato comercial"*. Ele autorizou commitar cópia real para análise, com a condição de depois convertê-la no formato essencial ou apagá-la.
- **Uso em equipe:** *"estrutura adequada desde já, desde que seja estável e prático no dia a dia ou seja que não gere muitos erros e manutenções"*.
- **Foco no MVP:** *"tenho tendência de criar algo sofisticado demais e isso demorar demais e prejudicar o início da operação então o que for dispensável pode ir sugerindo no decorrer do projeto simplificar"*.
- A especificação completa das macros (anotada antes da pausa de 8 meses) está em `Handoffs/HANDOFF - Checklist e especificação original.md`, **literal**.

### Decisões e informações de 03/12/2026

- **Repositório:** `lplugoboni/LMU-Operacional` (privado). O `LMU---Operacional`
  (três traços) foi criado por engano e é para apagar.
- **Gravação multiusuário — o auditor quer o mecanismo JÁ, e resolvendo sozinho:**
  *"que a macro consiga resolver sozinha por código qualquer conflito, ou seja,
  antes de rodar sempre confere se houve algum dado puxado anteriormente que não
  sincronizou e puxa desse arquivo gerado pro arquivo certo na ordem correta antes
  de rodar a rotina atual […] uma ideia seria uma pasta só de arquivos backup de
  atualização … limitado a 10 arquivos e apaga o mais antigo"*. Isto **substitui**
  a ETAPA 4 da especificação original (verificação de "Base em uso"). Desenho em
  `Handoffs/HANDOFF - Gravação na Base (multiusuário).md`.
- **Painel de atualização das consultas** (ideia dele): lista as consultas, todas
  marcadas por padrão, e atualiza só as marcadas. Absorve o "botão do Power Query
  das abas de estagiários".
- **Filtros na aba comercial** (estagiários de pouca familiaridade técnica):
  ideia dele — botão "modo view" + menu lateral com os filtros que ele mesmo cria.
  Avaliação na resposta de 03/12: usar o **Modo de exibição de planilha** nativo
  do Excel (filtro pessoal, não afeta os outros) antes de construir menu.
- **`O_Movts`** (substitui o antigo "BD-Intimações"): últimas movimentações,
  colada de relatório de sistema de publicações; **já tem 2 macros** (filtrar os
  casos do escritório; limpar a lista). Pode ser refeita ou eliminada: ele vai
  assinar o "Meu processo" e decidir depois de ver como a lista vem. **Fica fora
  do MVP.**
