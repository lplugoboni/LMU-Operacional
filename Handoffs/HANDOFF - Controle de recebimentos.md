# HANDOFF - Controle de recebimentos (Controle - Financeiro.xlsm)

Montado em 09-10/12/2026 a pedido do auditor (item 1.62). Substitui a aba antiga
`F_Honorários` (149 colunas, uma linha por cliente, vínculos externos quebrados).
Arquivo: `Setor estratégico - Documentos\Controle - Financeiro.xlsm` (só do gestor).

## 🚩 Redesenho em decisão (10/12/2026) — substitui o que está abaixo ao ser montado

- **Regra deste arquivo: nada depende da memória de quem lança.** Nome de aba,
  tabela e coluna diz o que é (ex.: "Recebimentos à vista (Pix/transferência)",
  nunca "fora do Asaas"); nada é deduzido de ausência de informação; a natureza
  mora no **cadastro do contrato**, nunca na Descrição do Asaas.
- Natureza por extenso: **Contratual · Atrasados · Sucumbencial**, escrita em toda linha.
- Abas: `F_Contratos` (uma linha por caso + natureza), `F_Recebimentos` (consulta),
  `F_Repasses` (manual, por parcela). Financeiro fica neste arquivo; o BI lê os dois.
- Nº da parcela em coluna própria (chave do repasse); Observações = Descrição do Asaas.

## As 3 abas

| Aba | Tabela | Quem preenche | Para que serve |
|---|---|---|---|
| `F_Contratos` | `TF_Contratos` | gestor (poucas colunas) | uma linha por contrato; 1ª coluna = **Status** |
| `F_Lançamentos` | `TF_Lancamentos` | gestor | o que NÃO vem do Asaas: atrasados, sucumbenciais, pagamento fora do Asaas, **Repasse** às parceiras |
| `F_Pagamentos` | `QR_Pagamentos` (Power Query) | automática | Asaas + lançamentos, uma linha por pagamento; consulta de um caso na vertical |

`F_Pagamentos` se refaz inteira a cada **Atualizar tudo**: nunca digitar nela.

## Fluxo

### A. Contrato novo (uma vez por contrato)
1. **Controle operacional, formulário Jurídico 1:** preencher os honorários
   (Honorários contratuais, Qtde de parcelas, Honorários de benefícios atrasados,
   Percentual do escritório, Honorários sucumbenciais). É a fonte dos valores.
2. **Financeiro → Dados → Atualizar tudo** (para a Base chegar).
3. **`F_Contratos`, linha nova:** digitar **Cód. do caso**. Vêm sozinhos da Base:
   Cliente, CPF, Serviço, Qtde de parcelas, Valor atrasados, Valor sucumbenciais,
   % Escritório e Total contratado.
4. Digitar: **Forma de pgto**, **% Dra. Marcella**, **% Dra. Miriam**, Observações.
   A coluna **Conferência %** tem de dizer `Ok` (os 3 % somam 100%).
5. Só se a Base ainda não tiver os Honorários contratuais: digitar **Valor da
   entrada** e **Valor da parcela** (entram no Total contratado no lugar deles).
6. **No Asaas:** criar as cobranças como sempre. Se o mesmo CPF tiver **dois
   contratos**, preencher o **Identificador externo** da cobrança com o Cód. do caso.

### B. Todo mês (Asaas)
1. Asaas → **Cobranças** → período do mês → **Exportar** (.xlsx).
2. Salvar em **`Setor estratégico - Documentos\Relatórios - Asaas`**, com qualquer
   nome. **Não apagar os antigos**: cobrança repetida em dois arquivos conta uma
   vez (pelo Identificador do Asaas, vale o arquivo mais novo).
3. Financeiro → **Dados → Atualizar tudo**.
4. **`F_Pagamentos`:** conferir se alguma linha diz **"VERIFICAR: ..."** no Cód. do
   caso (CPF sem contrato na `F_Contratos`, ou CPF com 2+ contratos sem o
   Identificador externo).
5. **`F_Contratos`:** filtrar a coluna **Status** = **Vencido** → quem cobrar.

### C. Pagamento fora do Asaas (atrasados, sucumbenciais, dinheiro, transferência)
1. **`F_Lançamentos`, linha nova:** Cód. do caso, Tipo, Nº da parcela (se houver),
   Vencimento, **Pagamento** (data em que o cliente pagou; em branco = ainda não
   pago), Recebimento (data em que entrou na conta), Valor.
2. **Atualizar tudo.**

### D. Repasse às parceiras
1. **`F_Contratos`:** a coluna **Repasse pendente** mostra quanto falta repassar.
2. Ao repassar: **`F_Lançamentos`**, Tipo **Repasse**, Pagamento (data do
   repasse), Valor, **Parceiro**. **Atualizar tudo**: Repasse feito sobe e
   Repasse pendente cai.

### E. Consultar um caso
- **`F_Pagamentos`:** filtrar o Cód. do caso (ou uma Segmentação de dados:
  Inserir → Segmentação de Dados → Cód. do caso) → todas as parcelas na vertical.
- **`F_Contratos`:** a linha do caso tem os totais e o Status.

## Regras dos cálculos

**Situação (na `F_Pagamentos`):**
- Asaas: Recebida/Confirmada → `Pago`; Vencida → `Vencido`; Aguardando → `Pendente`;
  outras ficam com o texto do Asaas (ex.: `Cobrança estornada`) e não contam.
- Lançamento: Tipo Repasse → `Repasse`; com Pagamento → `Pago`; vencimento passado
  → `Vencido`; senão `Pendente`.

**`F_Contratos`:**
- Total contratado = Honorários contratuais da Base (ou entrada + qtde × parcela) + atrasados + sucumbenciais
- Total recebido = soma do **Valor** (cheio, decisão 09/12) dos pagamentos `Pago`, sem os repasses
- Total em aberto = contratado − recebido
- Próximo vencimento = o menor vencimento `Pendente`
- **Status** (nesta ordem): `Falta valor do contrato` (contratado = 0) · `Quitado`
  (em aberto ≤ 0) · `Vencido` (há pagamento Vencido) · `Sem cobrança` (nenhum
  Pendente) · `Vence em 7 dias` · `Em dia`
- Repasse devido = recebido × (% Dra. Marcella + % Dra. Miriam); feito = soma dos
  Repasses; pendente = devido − feito

## Técnica
- Consulta: `Layouts/Financeiro/Power Query - QR_Pagamentos.txt` (cola-se no Editor
  avançado). Lê a pasta pelo SharePoint (`sites/Setorestrategico`) e as tabelas
  `TF_Contratos`/`TF_Lancamentos` do próprio arquivo. Privacidade: "Ignorar os
  níveis de privacidade" na pasta de trabalho.
- Consultas da Base no financeiro (`QB_Base_de_dados`, `QB_Jurídico`...): refeitas em
  09/12 (apontavam para o site extinto `Setoresgerais`); a do Jurídico carrega em
  `TQB_Jurídico`.
- Estrutura criada pelo Importar dados (ARQUIVO = Financeiro): partes 1, 2, 3 e
  correções de 09-10/12 em `Importação de dados/Processados`.
- Sem formulário (decisão 09/12): reavaliar depois de 1-2 meses de uso.
