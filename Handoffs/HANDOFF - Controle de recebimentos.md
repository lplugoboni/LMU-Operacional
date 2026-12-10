# HANDOFF - Controle de recebimentos (Controle - Financeiro.xlsm)

Montado em 09-10/12/2026 a pedido do auditor (item 1.62). Substitui a aba antiga
`F_Honorários` (149 colunas, uma linha por cliente, vínculos externos quebrados).
Arquivo: `Setor estratégico - Documentos\Controle - Financeiro.xlsm` (só do gestor).

## 🚩 Regra deste arquivo: NADA depende da memória de quem lança (auditor, 10/12/2026)

- Nome de aba, tabela e coluna diz o que é: "Recebimento à vista (Pix/transferência)",
  nunca "fora do Asaas".
- Nada é deduzido da ausência de informação: a Natureza é escrita em toda linha,
  inclusive "Contratual"; o que a consulta não liga sai como "VERIFICAR: <motivo>".
- A Natureza mora **só no cadastro do contrato**; nada depende da Descrição do Asaas.
- Natureza por extenso: **Contratual · Atrasados · Sucumbencial**.

## As 3 abas (redesenho de 10/12/2026 - importação "Recebimentos - redesenho")

| Aba | Tabela | Quem preenche | Para que serve |
|---|---|---|---|
| `F_Contratos` | `TF_Contratos` | gestor (colunas brancas) | uma linha por **caso + natureza**; à esquerda o relatório (cinza-azulado, A:Q), à direita o cadastro em bloco contínuo (branco, R:AB, começando por Cód. do caso e Natureza) |
| `F_Recebimentos` | `QR_Recebimentos` (Power Query) + 5 colunas de fórmula | automática | uma linha por recebimento (Asaas + à vista da F_Contratos), com o repasse **por parcela**; começa por Status, Cliente, Cód. do caso, Natureza, Origem |
| `F_Repasses` | `TF_Repasses` | gestor | um repasse por parcela e parceira; à esquerda Status, Cliente, Serviço, Vencimento da parcela, Valor devido (fórmula); totais no topo (feitos, pendentes, vencidos) |

`F_Recebimentos` se refaz a cada **Dados → Atualizar tudo**: nunca digitar nela.
Cores: branco = você digita; cinza-azulado = fórmula; azul claro = consulta; texto
vinho = pendência ou vencimento.

## Fluxo

### A. Contrato novo (uma linha por natureza, quando a cobrança é criada)
1. **`F_Contratos`, linha nova:** Cód. do caso, **Natureza**, Tipo de cobrança,
   Forma de pgto, **Qtde de parcelas**, **Valor da parcela** (o mesmo da cobrança do
   Asaas; à vista = 1 parcela), % Dra. Marcella, % Dra. Miriam.
2. Cliente, Serviço, CPF e o Valor previsto (Jurídico 1) vêm sozinhos da Base.
3. **À vista por Pix ou transferência** (não vem no relatório do Asaas): preencher
   na mesma linha **Recebimento à vista (Pix/transferência) - data** e **- valor**.
   A consulta o leva para a `F_Recebimentos`.

### B. Fechamento do mês (Asaas)
1. Asaas → Cobranças → exportar em Excel (um relatório do período todo, ou vários).
2. Salvar em **`Setor estratégico - Documentos\Relatórios - Asaas`**, com qualquer nome.
   **Não apagar os antigos**: cobrança repetida conta uma vez (pelo Identificador
   do Asaas; vale o arquivo mais novo).
3. **Dados → Atualizar tudo**.
4. **`F_Recebimentos`:** filtrar a coluna Natureza por VERIFICAR (texto vinho; o
   motivo está nela), corrigir o cadastro e atualizar de novo. (O aviso no topo da
   `F_Contratos` saiu em 10/12, a pedido do auditor: menos informação na tela.)
5. **`F_Contratos`, Status:** Vencido / Sem cobrança / Falta cadastro = o que fazer.

### C. Repasse às parceiras
1. **`F_Recebimentos`:** Status do repasse = Pendente ou Vencido, por parcela.
2. Ao repassar: **`F_Repasses`**, linha nova: Cód. do caso, Natureza, **Nº da
   parcela** (o vencimento aparece ao lado para conferir), Data do repasse, Valor
   repassado, Parceira. Não precisa atualizar: as fórmulas recalculam sozinhas.

### Lançar linha nova (contratos e repasses)
Digitar na **primeira linha vazia logo abaixo da tabela**: ela cresce sozinha e as
fórmulas descem junto. Para chegar lá: clicar numa célula da coluna e **Ctrl + ↓**,
depois uma linha abaixo. A ordem das linhas não importa (dá para classificar e
filtrar à vontade). Repasse a fazer não é linha da `F_Repasses`: a lista de todos os
repasses pendentes/vencidos é a coluna **Status do repasse** da `F_Recebimentos`;
na `F_Repasses` o Status de cada linha diz Feito, Parcial, Pendente/Vencido (linha
sem data) ou Parcela não encontrada.

## Como a consulta liga a cobrança do Asaas ao contrato
1. **Caso:** o Identificador externo, se for um Cód. do caso cadastrado; senão o CPF
   (se o CPF tiver um caso só).
2. **Contrato:** caso com 1 contrato → ele. Com 2+ → o de mesmo **Valor da parcela e
   mesma Qtde de parcelas** (sugestão do auditor, 10/12); só valor, se a qtde não
   desempatar; só qtde, se o valor não casar com nenhum. A qtde vem do "Parcela N de
   M" do Asaas; sem ele, quantas cobranças o caso tem com aquele valor.
3. Não ligou → Natureza = "VERIFICAR: <motivo>" (texto vinho na `F_Recebimentos`).
4. **Data de vencimento como 3º critério: avaliada e NÃO adotada (10/12)** - exigiria
   mais uma coluna de cadastro para um empate que valor + qtde praticamente nunca
   deixam; o empate raro cai no aviso.

## Regras dos cálculos
- **Situação** (Asaas): Recebida/Confirmada → Pago; Vencida → Vencido;
  Aguardando → Pendente; outras ficam com o texto do Asaas e não contam.
- **Nº da parcela:** o "Parcela N de M" do Asaas; sem ele, a ordem do vencimento
  dentro do contrato. À vista = 1.
- **Repasse devido** (por parcela) = Valor cheio × (% Dra. Marcella + % Dra. Miriam),
  só de parcela Paga. **Vencimento do repasse** = Recebimento + 2 dias.
  Status do repasse: Sem repasse · Feito · Vencido · Pendente.
- **`F_Contratos`:** Valor contratado = Qtde × Valor da parcela; Diferença = contratado
  − previsto (Jurídico 1: contratuais exato; atrasados e sucumbenciais estimativa);
  Valor recebido = soma dos Pagos; Valor em aberto = contratado − recebido.
- **Status** (nesta ordem): Falta cadastro · Quitado · Vencido · Sem cobrança (falta
  criar a cobrança) · Vence em 7 dias · Em dia.

## Técnica
- Consulta: `Layouts/Financeiro/Power Query - QR_Recebimentos.txt`, gravada pelo
  Importar dados (ação `CONSULTA`) e carregada por `CARREGAR_CONSULTA`. Lê a pasta
  pelo SharePoint (`sites/Setorestrategico`) e a `TF_Contratos`. Privacidade:
  "Ignorar os níveis de privacidade" na pasta de trabalho.
- O repasse por parcela são colunas de fórmula ao lado da tabela da consulta
  (o Excel as mantém a cada atualização).
- Consultas da Base no financeiro (`QB_Jurídico` → `TQB_Jurídico`...): refeitas em
  09/12 (apontavam para o site extinto `Setoresgerais`).
- Gerador da importação (ordem das colunas nas listas do topo): `Layouts/Financeiro/_gerar_importacao_recebimentos.py`.
- Histórico: partes 1-3 de 09/12 (estrutura antiga, apagada pelo redesenho) em
  `Importação de dados/Processados`.
- BI futuro: lê a Base e o Controle - Financeiro pelo Power Query, cruzando pelo Cód.
  do caso (decisão 10/12: o financeiro não vai para a Base - acesso da equipe).
- Sem formulário (decisão 09/12): reavaliar depois de 1-2 meses de uso.
