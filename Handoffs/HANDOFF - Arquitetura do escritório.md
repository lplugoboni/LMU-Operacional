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

- **Pasta local do repositório:** `C:\Automações\LMU-Operacional` (criada por ele; vale para todas as máquinas do administrador, mesmo caminho).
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

### O fluxo de trabalho da ferramenta (auditor, 03/12/2026) — literal

1) Primeiro contato do lead (cliente em potencial) no chat de atendimento

2) Cadastro comercial:
> usuário preenche o primeiro formulário no controle operacional e clica em cadastrar
> a macro já registra os dados no arquivo de base de dados, gera a pasta do cliente, cria a ficha do cliente e atualiza a query no controle operacional, abre o explorer na pasta do cliente
> usuário abre a ficha do cliente e o arquivo de checklist de documentação (anexei uma cópia deles na pasta de arquivos de referência no repositório, ela ainda sofrerá atualizações, ela tem abas por assunto cada um é uma triagem diferente e abas de históricos) e começa o atendimento, preenche os dados da triagem na ficha durante o atendimento e faz o controle do follow-up por meio da aba O_comercial nos campos abertos (fundo branco)
> verifica se ele tem pedidos anteriores e registra o histórico na aba da ficha do cliente
> quando o usuário encerra seu expediente ou interrompe o atendimento por algum motivo atualiza no histórico onde parou e o próximo passo
* aqui é onde surge a primeira dúvida de arquitetura: tenho 2 opções (preciso que você avalie) - a opção a) o usuário registra o andamento atual na própria ficha manualmente na aba já criada de C.Histórico . b) Usuário cadastra no formulário de histórico na aba de cadastro do controle operacional e a macro grava na ficha, a princípio eu tinha ocultado o formulário porque estava optando na fase teste de deixar o usuário preencher manualmente considerando que seria menos maçante no dia a dia considerando que ele pode estar com a ficha já aberta, nesse caso eu não sei se tem necessidade de uma aba de histórico na base de dados, talvez possa deixar exclusivamente na ficha o histórico comercial.
* outra dúvida: pensei em separar o histórico comercial do histórico jurídico (pós fechamento de contrato) ...no histórico jurídico apenas o controlador registra a partir do próprio controle jurídico da aba do controle operacional de uso exclusivo dele ele marca o estado atual do caso e clica em registrar a macro registra na ficha na aba de histórico jurídico aquele lançamento criando um histórico para consulta posterior caso necessite relembrar a história do caso
* eu havia antes criado um sistema que não considerava tanto o uso de macros então como não necessariamente o usuário que consulta a ficha teria acesso aos arquivos origem eu criava duas abas auxiliares em que o administrador puxada os dados e depois via formula puxada pra outra aba que era de acesso geral, mas pretendo simplificar isso agora que temos a capacidade de fazer tudo via código com fluxo o mais simples possível pros usuários e gestor

3) cadastro jurídico:
> após o fechamento do contrato o jurídico cadastra o caso no segundo formulário e clica em cadastrar
> a macro lança os dados na base de dados e atualiza a query no controle operacional (penso em também lançar os dados na aba C.Jurídico da ficha do cliente para consulta do jurídico caso haja necessidade

4) gestor cria tarefa no trello:
> gestor faz o follow-up do caso inclusive prazos pela aba O_Jurídico e gerencia tarefas para a equipe por meio de quadro específico no trello e vai lançando no histórico por meio da macro de registrar nessa aba conforme o caso avança
> gestor puxa as intimações e lança na aba O_Movts depois cria tarefas no trello e atualiza o follow-up, inclusive consultando no gerid casos administrativos e seguindo o mesmo fluxo

4.1) o usuário que executa a tarefa faz a solicitação de documentação e controle de entrega pelo arquivo de checklist de documentação

5) após o trânsito em julgado o usuário cadastra o terceiro formulário e clica em registrar
> macro registra na base de dados e na ficha e atualiza a query e o usuário atualiza a fase no controle jurídico encerrando o casso

6) controle de produtividade (pretendo postergar o uso prático pra um segundo momento após a contratação do segundo estagiário mas quero já deixar pronto porque é relativamente simples deixando os relatórios táticos extraídos desse controle pra elaborar em um segundo momento)
> ao final de cada dia de trabalho o usuário preenche o quarto formulário ("Tarefas") e clica em registrar
> a macro registra na base de dados
> a composição dos dados futuramente é extraída pelo controle tático gerando relatórios de pontuação mensal para estipulação de metas e bônus por produção

### Avaliação do chat (03/12/2026) — APROVADA pelo auditor no mesmo dia ("a) de acordo")

| Dúvida | Proposta | Por quê |
|---|---|---|
| Histórico COMERCIAL | **(a) manual na aba `C.Histórico` da ficha**, sem formulário e sem tabela na Base | é texto de trabalho do atendente, consultado só naquele cliente; a ficha já está aberta; o que o follow-up precisa de estruturado (próximo contato, fase) já mora nos campos brancos da `O_Comercial` |
| Separar comercial × jurídico | **sim** | têm autores, ritmo e uso diferentes |
| Histórico JURÍDICO | **macro a partir da `O_Jurídico`** grava na `B_Histórico` **e** na aba de histórico jurídico da ficha | é o que conta a história do caso e alimenta relatório futuro: tem de estar na Base (fonte única); a ficha leva uma cópia para leitura |
| Abas auxiliares antigas da ficha | **saem** — a macro escreve direto na ficha | a ficha é um arquivo próprio na pasta do cliente: quem tem a pasta lê, sem depender dos arquivos de origem |
| Ficha × Base | **a Base manda; a ficha é cópia de leitura** (menos a aba de histórico comercial, que é do usuário) | se uma escrita na ficha falhar, um botão a refaz a partir da Base — nada se perde |
| Formulário de Histórico do `O_Cadastro` | **sai** (comercial vai na ficha; jurídico vai pela `O_Jurídico`) | as listas quebradas V19/V21 deixam de importar |
| Macro 8 "Ficha do cliente" (consolidar no Controle) | **substituída** pela ficha-arquivo criada pela macro | — |
| Tarefas | **pronta já no MVP**, uso prático depois | com o motor de lançamento pronto, é só mais um formulário |

### 🚩 Históricos separados e o Followup (auditor, 10/12/2026) — SUBSTITUI a linha "Histórico COMERCIAL" da tabela acima

A decisão de 03/12 (histórico comercial manual na ficha, sem formulário e sem Base)
foi revista pelo auditor depois que o Followup (09/12) levou o trabalho diário da
atendente para o Controle.

**Vocabulário (para ensinar a equipe):** **Cadastrar** = criar algo novo (só na
`O_Cadastro`); **Followup** = acompanhar um caso que já existe (botão da `O_Comercial`
e da `O_Jurídico`); dentro das janelas, o botão de gravar é **Registrar**.

- **O_Comercial, botão "Followup":** Modo teste, Registrador(a) e Cód. do caso em cima e
  4 seções, uma de cada vez: **Tentativa de contato**, **Dados do contato** (lote),
  **Andamento/anotação** e **Pedido anterior**. Anotação avulsa = N/A nos campos de andamento.
- **O_Jurídico, botão "Followup":** só andamento/anotação (pedido anterior é da fase comercial).
- **Desfazer** (andamento/anotação comercial e jurídico, pedido anterior): puxa o SEU último
  lançamento (do caso do campo, ou de qualquer caso) para a janela e pergunta se apaga.
  Sim = apaga da Base e da ficha (e a `O_Jurídico` volta ao andamento anterior); os campos
  ficam preenchidos para corrigir e Registrar de novo. Não = foi só consulta.
- **Base nomeada pelo CONTEÚDO** (o ponto final faz parte do nome da aba; a tabela não leva):

| Base (aba / tabela) | Conteúdo | Ficha | Antes |
|---|---|---|---|
| `B_Hist.tent.` / `TB_Hist.tent` | tentativas de contato | — | `B_Followup` |
| `B_Hist.com.and.` / `TB_Hist.com.and` | andamentos/anotações comerciais | `A_Hist.com.and.` | — / `A.Comercial` |
| `B_Hist.jur.and.` / `TB_Hist.jur.and` | andamentos/anotações jurídicos | `A_Hist.jur.and.` | `B_Histórico` / `A.Jurídico` |
| `B_Hist.ped.ant.` / `TB_Hist.ped.ant` | pedidos anteriores | `A_Hist.ped.ant.` | — / `A.Ped.ant.` |

- **O setor (.com./.jur.) só discrimina o `.and.`**, que é o único histórico dos dois setores; tentativas e pedidos anteriores são só do comercial (auditor, 10/12/2026).
- **Mesmo nome na Base e na ficha** (diretriz do auditor, 10/12/2026: a exceção dos nomes curtos na ficha foi descartada).
- As outras abas da ficha passam a `A_` (`A_Benefícios`, `A_Saúde`, `A_Aposentadoria`,
  `A_Cadastro`). Ficha antiga se padroniza sozinha quando uma macro a abre para gravar
  (`U_PadronizarAbasFicha`, Utils): abas renomeadas, "Observações" → "Anotações" e o
  corpo dos históricos pintado de **azul** (`U_AzulHist`, RGB 189,215,238) = só consulta.
- **"Observações" → "Anotações"** nos históricos (ficha e Base) e na coluna da `O_Jurídico`
  que o Followup grava. O Lançamento aceita os dois nomes.
- Abas de atendimento e checklist de documentos **continuam manuais**. O checklist chama-se **Checklist inicial de documentos** nas duas pastas modelo (o geral, para fechar o contrato e entrar com o pedido; cada peça pode ter o seu checklist específico). Ficha e checklist são os mesmos nas duas pastas modelo; a referência é a pasta completa, e o Importar dados (ARQUIVO = Modelo:...) os mantém sincronizados.
- Menus no singular (cada gravação registra um item); colunas no plural.
- **Escala com várias atendentes:** a Base recebe tudo pelo recibo (Base ocupada = fica
  guardado e entra no próximo cadastro). Ponto fraco: ficha aberta por alguém = a linha não
  entra nela (o aviso diz; a Base tem o dado). Contingência a construir: "Refazer ficha a
  partir da Base" (item 1.64).

### Pasta do cliente e checklist (auditor, 03/12/2026)

- Pastas dos clientes ficam em `Setor de acolhimento - Documentos`, numa
  subpasta por área: `Família`, `Gerais`, `Previdenciário`, `Processos em
  parceria`, `Saúde` (também há `Tutoriais para atendimentos`). *"a pasta filha
  depende do assunto e se está sendo feito em conjunto com parcerias ...precisamos
  definir depois uma forma de identificar a pasta correta"*.
- Nome: `C0000057 - Nome do cliente [SERVIÇO]`, e depois `[CONCLUÍDO]` ou
  `[ENCERRADO]` quando termina — *"isso ajuda pra limpar a pasta futuramente"*.
  Saúde segue a mesma lógica (`[TERAPIA]`, `[CIRURGIA]`, `[MEDICAÇÃO]`…).
- O código tem o formato do `Cód. do caso` da `B_Comercial` (C + 7 dígitos).
  ⚠️ Medido no print: **`C0000167` aparece em duas pastas de clientes diferentes**.
- **Checklist de documentação: um arquivo por cliente**, copiado pela macro;
  cada aba é o checklist de um tipo de serviço.
- **Modelo da ficha** (`Modelos/Ficha de atendimento.xlsx`, medido): triagens
  `T.Benefícios`, `T.Saúde`, `T.Aposentadoria`; `C.Ped.ant.` (pedidos anteriores);
  `C.Histórico` (histórico comercial, manual); `C.Jurídico` (rótulo na col. A,
  valor na col. B, 44 campos); e as abas auxiliares antigas `B.Jurídico` e
  `B.Histórico` (fórmulas com `#REF!`), que **saem**.

### Pasta do cliente — regra decidida (auditor, 03/12/2026)

- O formulário comercial ganhou **Serviço**, **O caso será realizado em parceria?**
  e **Nome do(a) parceiro(a)**: com essas três respostas a macro sabe a pasta de área.
- *"o código na pasta é o código do cliente e não do caso, um cliente pode ter mais
  de um caso […] ao pesquisar o código aparecem automaticamente todos os casos
  daquele cliente"*.
- *"dificilmente um cliente vai ter mais de um caso da mesma área de serviço e se
  tiver separamos dentro da própria pasta do cliente naquela área"* → **regra: uma
  pasta por cliente por área**; 2º caso na mesma área = subpasta.
- ⚠️ Medido: hoje o **código do cliente** (`CT<n>`, coluna `Cód. do cliente` da
  `TB_Jurídico`) só nasce no **cadastro jurídico**, pelo CPF (fórmula do
  `O_Cadastro!N91`); as pastas existentes usam `C0000057`, que é o formato do
  `Cód. do caso`. Decisão pendente: como o código do cliente nasce no 1º formulário.
- Ficha: abas renomeadas com prefixo **`A.`** (arquivo de Atendimento) —
  `A.Benefícios`, `A.Saúde`, `A.Aposentadoria`, `A.Ped.ant.`, `A.Comercial`
  (histórico comercial), `A.Jurídico` (histórico jurídico, criado em 03/12) e
  `A.Cadastro` (dados do caso). As abas `B.` antigas saíram.

### Correção do auditor sobre a pasta (03/12/2026, mesma tarde) — SUBSTITUI a seção anterior

> *"na verdade acho que me equivoquei […] realmente é o código do caso que consta
> nas pastas, esse código é usado também em grupos de whatsapp com clientes
> atendidos em parceria no nome do grupo […] o código do cliente é gerado no
> formulário 2 após o fechamento do contrato […] não é pra ter pastas com
> numeração igual considerando que o mesmo cliente terá mais de uma pasta se tiver
> outros casos […] para nós nesse projeto de nível operacional acredito que o
> código do caso será mais relevante"*.

- **Pasta = uma por CASO**, nome `<Cód. do caso> - Nome [SERVIÇO]` (`C0000057`).
  A regra "uma pasta por cliente por área" está **revogada**.
- O código do caso também nomeia **grupos de WhatsApp** de casos em parceria.
- **Código do cliente** (`CT<n>`) continua nascendo no formulário Jurídico 1, pelo
  CPF; serve aos controles tático, estratégico e financeiro e aos B.I.
- ⚠️ `C0000167` em duas pastas (Ariomar e Bryan Lopes) contraria a regra: é dado a
  corrigir, não exceção.

> 🚩 **FILOSOFIA (auditor, 03/12/2026):** *"não fazemos distinções de fase em que
> estão os casos via nomenclatura de pastas pra não gerar desatualizações ou
> problemas de controle, todo controle de fase é feito pelos arquivos de excel,
> com exceção da marcação de encerrado ou concluído que só serve pra sabermos o
> que pode ser deletado […] concentramos cada função em um tipo único de controle
> sem pulverizar"*.

### Onde a pasta do caso nasce e de onde vem o modelo (auditor, 03/12/2026, 5ª rodada)

| Caso | Caminho |
|---|---|
| sem parceria | `Setor de acolhimento - Documentos\<pasta>\Clientes\<caso>` — `<pasta>` = coluna F da `B_Legenda` na linha do Serviço |
| com parceria | `Setor jurídico - Documentos\Processos em parceria\<pasta do parceiro>\<área>\<caso>` — **sem** a subpasta `Clientes` |

- Pasta do parceiro: nome como `1 - Dra. Miriam Dantas`; a macro acha pelo 1º nome
  (ou pelos 2 primeiros, se houver mais de uma), com normalização.
- `<caso>` = `<Cód. do caso> - Nome [SERVIÇO]` (ex.: `C0000057 - Luciana Dantas [BPC-LOAS]`).
- Ficha: `Ficha de atendimento - <Cód. do caso> - <Nome>`; encurtar se o caminho
  passar do limite (lição do SF).
- 🚩 **Os modelos moram no repositório** (`Modelos/`): *"já que o usuário não vai
  montar a pasta, a arquitetura da pasta vai ser pré-definida pelo gestor […] o
  ideal é que os modelos fiquem e sejam atualizados direto no repositório"*. Em uso:
  `Modelos/Pasta modelo - completo` (subpastas numeradas e `.txt` com a sugestão de
  nome de cada arquivo). A macro copia a pasta inteira, renomeia e a deixa aberta.
- ⚠️ git não guarda **pasta vazia**, e as planilhas dentro das subpastas ficavam
  barradas pelo `.gitignore` (corrigido em 03/12).
- ⚠️ Os atendentes não têm o repositório: proposta de o `Atualizar módulos` copiar
  `Modelos/` para uma pasta do SharePoint, de onde a macro de cadastro lê.

### CORREÇÃO do caminho (auditor, 03/12/2026, 6ª rodada) — substitui a tabela anterior

| Caso | Caminho (exemplo real do auditor) |
|---|---|
| sem parceria | `Setor jurídico - Documentos\Direito da saúde\Clientes\C0000070 - Jean Pereira Almeida [ENCERRADO]` |
| com parceria | `Setor jurídico - Documentos\Processos em parceria\1 - Dra. Miriam Dantas\Previdenciário\C0000005 - Bernardo Rodrigues [ENCERRADO]` |

- **As pastas de clientes ficam no `Setor jurídico`.** O `Setor de acolhimento` não
  tem pastas de cliente (a `Processos em parceria` de lá é para o auditor conferir).
- A pasta de área tem **nomes diferentes nos dois caminhos** (`Direito da saúde` ×
  `Previdenciário`), e a coluna F da `B_Legenda` traz `Saúde`/`Previdenciário`. Por
  isso a macro acha a pasta da área **por aproximação** (sem acento e sem
  maiúsculas, o texto da coluna F contido no nome da pasta) e exige **uma** só
  candidata — achando zero ou duas, não cria nada e diz quais viu.
- Colchete: coluna **Siglas/Cor** em maiúsculas (`[BPC]`); padronizar as pastas
  antigas fica para depois.
- **Cópia dos modelos para a equipe:** `Arquivos gerais - Documentos\Outros\Automações - arquivos auxiliares`
  — feita pelo `Atualizar módulos`; ninguém edita lá à mão.
- Modelo em uso: `Modelos/Pasta modelo - completo` — `Ficha de atendimento.xlsx`,
  `Checklist inicial de documentos.xlsx`, `7 - Peças/Modelo - peças.docx` e
  `1 - Documentos pessoais/OAB - Dra. Marcella.pdf`.


## Observação de sincronização (05/12/2026)

No G15 o OneDrive deixou de baixar o `Controle - Operacional.xlsm` e a `Base de dados.xlsx` (presos nas versões de 03/12). O reset do OneDrive não resolveu (o OneDrive dessa máquina fica em `C:\Program Files\Microsoft OneDrive\`, não em `%localappdata%`). O Controle voltou a sincronizar depois que o auditor **ajustou o fuso horário de todos os sites do SharePoint** (configurações regionais). Fica registrado como primeira coisa a conferir quando um arquivo do SharePoint parar de sincronizar numa máquina.

## DIRETRIZES VIGENTES — consolidado de 08/12/2026 (ler antes de propor arquitetura)

> Pedido do auditor (08/12/2026): "atualize todas as diretrizes que determinamos no handoff".
> Prioridade dele: **não depender de memória** — regra única, sem exceções, intuitiva
> para quem não lembra de como o sistema foi feito. Exceção à regra é dívida.

### 1. Caminho do dado — UMA regra, sem exceção
- **Todo cadastro grava na Base pela macro** (motor de lançamento, por recibo: Base
  ocupada = fica guardado e entra no próximo cadastro de qualquer pessoa).
- **O que as abas do Controle mostram vem da Base pelo Power Query.**
- A Base é só armazenamento de dados brutos: sem macro, sem pesquisa, sem botão
  (decisão 08/12; a Base é .xlsx). Consulta e filtro moram no Controle.
- O BI (futuro) lê **só a Base**. Nada de BI lendo o Controle.
- Parcerias e Clínicas também seguem a regra (decisão 08/12, opção a): tabela na Base,
  formulário na O_Cadastro, aba pelo Power Query. Nada de "cadastro direto na aba".
- Histórico de versões das macros: **git + logs** (a aba B_Macros da Base foi
  dispensada em 08/12).

### 2. Onde mora cada formulário — CRIAR ou ACOMPANHAR (critério não é tamanho)
- **Criar algo novo** (cliente/caso, etapas do cadastro do caso, tarefa, parceiro,
  clínica) → bloco na **O_Cadastro**, sempre. A aba da lista pode ter botão que só
  **leva** ao formulário.
- **Acompanhar algo que já existe**, durante o trabalho (andamento de caso em revisão)
  → janela **na aba de trabalho** (Cadastrar andamento na O_Jurídico).
- Pergunta para decidir: *"estou criando um registro novo, ou anotando algo sobre um
  registro que já estou vendo?"*

### 3. Followup digitado no Controle e a ORDEM das linhas da Base
- Colunas de followup digitadas no O_Comercial/O_Jurídico (responsável, prazos,
  perícias, tipo…) **ficam no Controle** (decisão 08/12: não são dados para o BI; o
  histórico dos andamentos já vai para a B_Histórico).
- Risco aceito com contingência: elas casam com a consulta **pela posição da linha**.
  **A Base nunca pode ter linha ordenada, apagada ou inserida no meio.** A macro só
  acrescenta no fim e corrige no lugar.
- Contingências (decisão 08/12): (a) macro de BLOQUEIOS com status por aba (item
  1.58 - botão BloquearTudo no O_Painel, 09/12); (b) Base protegida fora das edições do administrador; (c) equipe orientada a
  não mexer à mão na Base; (d) histórico de versões do SharePoint para restaurar.
- ⚠️ Para a Base ficar protegida, o motor de lançamento (Lancamento) e o Importar
  dados precisam desproteger/reproteger a aba ao gravar, com a MESMA senha das
  macros do Controle (uma constante só, no Utils). Hoje o Lancamento NÃO desprotege a
  Base: proteger antes disso faria todo cadastro falhar.

### 4. Menu de pesquisa (módulo MenuDePesquisa) — tudo configurado na TB_Filtros
- Uma linha por item, aba O_Admin., `TB_Filtros`: Aba | Tipo | Rótulo | Coluna | Regra.
- Tipos: **Pesquisa** (colunas da barra) · **Responsável** (campo do menu principal) ·
  **Atalho** (até 3 botões) · **Campo** (Filtros específicos).
- Regra do Atalho: `ate N` · `de A a B` · `semana` (domingo a sábado) · `igual x; y` ·
  `exceto x; y` (N, A, B = dias a partir de hoje).
- Regra do Campo: `lista Tabela[Coluna]` (validação daquela coluna, fonte O_Comercial)
  · `lista x; y` (opções escritas) · vazia = valores usados na coluna (sem o "0").
- **Só "Meus casos" exige o responsável**; nos outros atalhos e nos Filtros
  específicos ele combina se preenchido e, vazio, vale para todos (08/12, vale para
  todas as abas; o Comercial deixou a regra de 07/12 — decisão b).
- Aba sem responsável (Legenda, Parcerias, Clínicas): sem "Meus casos".
- **Modo de exibição por MÁQUINA**: o menu ativa (e cria, se faltar) o modo com o nome
  do computador; sem ele, NÃO filtra (no Padrão o filtro muda a tela de todos).
- Filtros específicos abrem à direita e a janela sempre reabre recolhida.
- Aba protegida pelo menu: fórmulas e cabeçalhos travados, digitação de dados
  livre, **formatação bloqueada** (decisão 08/12, opção a), ordenar bloqueado.
- Botão "Modo view" (macro ModoView): esconde/mostra a faixa de opções.

### 5. Comportamento padrão das macros
- **Modo teste** em todo formulário (padrão Sim, volta para Sim ao fim): Base de teste,
  pastas/fichas em `Arquivos de automações\Teste\<módulo>`, Controle intocado.
- Botão que apaga ou muda dados em lote **pergunta antes**, dizendo quantos registros.
- **Ctrl+Z não desfaz macro**: quando o botão apaga algo, existe um "Desfazer" do
  último botão (ex.: O_Mov.), que pergunta antes e vale enquanto o Excel está aberto.
- Texto livre de nomes (ex.: Registrador(a)) é padronizado (espaços, Nome Próprio),
  sem lista fixa que desatualiza.
- Consultar/Corrigir: pelo **Cód. do caso** (formulários do caso) ou pelo **Cód. de registro**
  (formulários de listas: Parcerias, Clínicas) - um dos dois campos do bloco Consultar (08/12/2026).
- Código de caso: sempre `C0000000` (os `CSnn` antigos da B_Histórico foram
  convertidos em 08/12).
- Nada de dados pessoais de cliente em arquivos de importação, chat ou logs.

## Regra de onde mora cada formulário (decisão do auditor, 08/12/2026)

> Pergunta dele: "qual é a métrica pra determinar se ele é grande demais pra ficar na aba?" —
> o critério NÃO é tamanho (obriga a julgar caso a caso e depois se esquece).

**Criar ou acompanhar:**
- **Criar algo novo** (cliente/caso, etapas do cadastro do caso, tarefa, parceiro, clínica) →
  formulário na **O_Cadastro**, sempre. A aba da lista pode ter um botão que só LEVA ao formulário.
- **Acompanhar algo que já existe**, durante o trabalho (andamento de um caso em revisão) →
  botão/janela **na aba onde aquilo é trabalhado** (Cadastrar andamento na O_Jurídico).
- **Todo cadastro grava na Base pela macro; o que as abas mostram vem da Base** (Power Query).
  Exceção nenhuma — Parcerias e Clínicas passam ao fluxo completo (decisão 2 a, 08/12/2026).

Colunas de followup digitadas no Controle (O_Comercial, O_Jurídico: responsável, prazos,
perícias): ficam no Controle (decisão 08/12/2026: não são dados para o BI; o histórico dos
andamentos já vai para a B_Histórico). Risco conhecido: elas casam com a consulta pela
POSIÇÃO da linha — a Base nunca pode ter linhas ordenadas, apagadas ou inseridas no meio
(a macro só acrescenta no fim e corrige no lugar).
