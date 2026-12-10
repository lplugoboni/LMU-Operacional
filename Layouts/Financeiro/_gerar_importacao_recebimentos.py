#!/usr/bin/env python3
"""Gera o arquivo de importação que (re)monta o controle de recebimentos no
Controle - Financeiro.xlsm: F_Contratos (TF_Contratos), F_Recebimentos
(QR_Recebimentos + colunas de repasse) e F_Repasses (TF_Repasses).

A ORDEM das colunas mora nas listas abaixo: mudar a ordem = mudar a lista e
rodar de novo. O arquivo gerado APAGA e recria as três tabelas (só se tiverem
no máximo MAX_LINHAS linhas preenchidas) - por isso serve enquanto o cadastro
ainda está vazio.

Uso:  python3 -I _gerar_importacao_recebimentos.py "<nome do arquivo de saída>"
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
MAX_LINHAS = 3

# ---- ordem das colunas -------------------------------------------------------
# F_Contratos: relatório (fórmula) à esquerda, cadastro (você digita) à direita,
# em bloco contínuo (auditor, 10/12/2026)
TC_FORMULA = ["Status", "Cliente", "Serviço", "CPF", "Parcelas pagas", "Parcelas pendentes", "Parcelas vencidas",
              "Próximo vencimento", "Valor previsto (Jurídico 1)", "Valor contratado", "Diferença", "Valor recebido",
              "Valor em aberto", "Repasse devido", "Repasse feito", "Repasse pendente", "Repasse vencido"]
TC_CADASTRO = ["Cód. do caso", "Natureza", "Tipo de cobrança", "Forma de pgto", "Qtde de parcelas", "Valor da parcela",
               "% Dra. Marcella", "% Dra. Miriam", "Recebimento à vista (Pix/transferência) - data",
               "Recebimento à vista (Pix/transferência) - valor", "Observações"]
# F_Repasses: o que é puxado/calculado primeiro, depois o que você digita
TR_FORMULA = ["Status", "Cliente", "Serviço", "Vencimento da parcela", "Valor devido"]
TR_CADASTRO = ["Cód. do caso", "Natureza", "Nº da parcela", "Parceira", "Data do repasse", "Valor repassado", "Observações"]
# F_Recebimentos: a ordem da consulta está no próprio M (Table.ReorderColumns); estas são as fórmulas ao lado
QR = ["Status", "Cliente", "Cód. do caso", "Natureza", "Origem", "Serviço", "Nº da parcela", "Vencimento", "Pagamento",
      "Recebimento", "Valor", "Valor líquido", "Forma", "Observações", "Identificador Asaas"]
QRF = ["Repasse devido", "Vencimento do repasse", "Repasse feito", "Repasse pendente", "Status do repasse"]

C = "[@[Cód. do caso]]"
N = "[@Natureza]"
GB, LB, WH, VI = "fundo=214,220,228", "fundo=221,235,247", "fundo=255,255,255", "128,0,32"
MOEDA = "[$R$-416] #,##0.00"


def letra(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def gerar(saida):
    M = open(os.path.join(AQUI, "Power Query - QR_Recebimentos.txt"), encoding="utf-8").read()
    assert "\t" not in M and "\\n" not in M
    tc = TC_FORMULA + TC_CADASTRO
    tr = TR_FORMULA + TR_CADASTRO
    L = []

    def a(acao, alvo, valor="", esp="", nota=""):
        L.append("\t".join([acao, "Financeiro", alvo, valor, esp, nota]))

    def com(t):
        L.append("# " + t)

    com("Controle de recebimentos - reordenação (auditor, 10/12/2026, 2a versão): F_Contratos com o cadastro em bloco")
    com("contínuo à direita (Cód. do caso e Natureza no começo dele); F_Repasses com Status, Cliente, Serviço e Valor devido;")
    com("F_Recebimentos com Status (era Situação), Cliente, Cód. do caso, Natureza e Origem na frente; sem o aviso no topo da F_Contratos.")
    com(f"As três tabelas são APAGADAS e recriadas (com mais de {MAX_LINHAS} linhas preenchidas, nada é apagado).")
    L.append("ACAO\tARQUIVO\tALVO\tVALOR\tESPERADO\tNOTA")
    com("--- 1. tira a estrutura anterior")
    a("EXCLUIR_CONSULTA", "QR_Recebimentos", "", "", "a consulta, a tabela da F_Recebimentos (com as colunas de repasse) e a conexão")
    a("EXCLUIR_TABELA", "TF_Contratos", "", f"<={MAX_LINHAS}")
    a("EXCLUIR_TABELA", "TF_Repasses", "", f"<={MAX_LINHAS}")
    a("LIMPAR", "F_Contratos!A2", "", "", "o aviso do topo saiu (auditor, 10/12): o vermelho fica na F_Recebimentos")
    com("--- 2. tabelas novas (formato Geral antes: a célula guarda o formato da tabela apagada)")
    a("FORMATO", "F_Contratos!A6:" + letra(len(tc)) + "6", "General")
    a("FORMATO", "F_Repasses!A6:" + letra(len(tr)) + "6", "General")
    a("CRIAR_TABELA", "F_Contratos!A5", "TF_Contratos|" + "|".join(tc), "", "uma linha por caso + natureza")
    a("CRIAR_TABELA", "F_Repasses!A5", "TF_Repasses|" + "|".join(tr), "", "um repasse por parcela e parceira")
    com("--- 3. cadastro: listas e formatos")
    a("VALIDACAO", "TF_Contratos[*].Natureza", "Contratual;Atrasados;Sucumbencial")
    a("VALIDACAO", "TF_Contratos[*].Tipo de cobrança", "Boleto;Cartão;Pix;Transferência")
    a("VALIDACAO", "TF_Contratos[*].Forma de pgto", "Parcelado;À vista")
    a("VALIDACAO", "TF_Repasses[*].Natureza", "Contratual;Atrasados;Sucumbencial")
    a("VALIDACAO", "TF_Repasses[*].Parceira", "Dra. Marcella;Dra. Miriam")
    for c in ["Valor previsto (Jurídico 1)", "Valor contratado", "Diferença", "Valor recebido", "Valor em aberto",
              "Repasse devido", "Repasse feito", "Repasse pendente", "Repasse vencido", "Valor da parcela",
              "Recebimento à vista (Pix/transferência) - valor"]:
        a("FORMATO", f"TF_Contratos[*].{c}", MOEDA)
    for c in ["Próximo vencimento", "Recebimento à vista (Pix/transferência) - data"]:
        a("FORMATO", f"TF_Contratos[*].{c}", "dd/mm/yyyy")
    for c in ["% Dra. Marcella", "% Dra. Miriam"]:
        a("FORMATO", f"TF_Contratos[*].{c}", "0%")
    for c in ["Parcelas pagas", "Parcelas pendentes", "Parcelas vencidas", "Qtde de parcelas"]:
        a("FORMATO", f"TF_Contratos[*].{c}", "0")
    for c in ["Vencimento da parcela", "Data do repasse"]:
        a("FORMATO", f"TF_Repasses[*].{c}", "dd/mm/yyyy")
    for c in ["Valor devido", "Valor repassado"]:
        a("FORMATO", f"TF_Repasses[*].{c}", MOEDA)
    a("FORMATO", "TF_Repasses[*].Nº da parcela", "0")
    com("--- 4. dados do caso vêm da Base (TQB_Jurídico) pelo Cód. do caso")
    base = lambda col, nf='""': f'=SE({C}="";"";PROCX({C};TQB_Jurídico[Cód. do caso];TQB_Jurídico[{col}];{nf}))'
    a("FORMULA", "TF_Contratos[*].Cliente", base("Cliente", '"(caso não está na Base)"'))
    a("FORMULA", "TF_Contratos[*].Serviço", base("Serviço"))
    a("FORMULA", "TF_Contratos[*].CPF", base("CPF do(a) requerente normalizado"), "", "liga a cobrança do Asaas ao caso")
    a("FORMULA", "TF_Repasses[*].Cliente", base("Cliente", '"(caso não está na Base)"'))
    a("FORMULA", "TF_Repasses[*].Serviço", base("Serviço"))
    a("FORMULA", "TF_Contratos[*].Valor previsto (Jurídico 1)",
      f'=SE({C}="";"";LET(p;N(PROCX({C};TQB_Jurídico[Cód. do caso];SE({N}="Contratual";TQB_Jurídico[Honorários contratuais (R$)];'
      f'SE({N}="Atrasados";TQB_Jurídico[Honorários de benefícios atrasados (R$)];TQB_Jurídico[Honorários sucumbenciais]));0));'
      f'SE(OU(p=0;{N}="");"";p)))', "", "previsão do Jurídico 1, conforme a Natureza")
    a("FORMULA", "TF_Contratos[*].Valor contratado", f'=SE({C}="";"";N([@[Qtde de parcelas]])*N([@[Valor da parcela]]))')
    a("FORMULA", "TF_Contratos[*].Diferença",
      f'=SE(OU({C}="";[@[Valor previsto (Jurídico 1)]]="");"";N([@[Valor contratado]])-[@[Valor previsto (Jurídico 1)]])',
      "", "contratado menos previsto")
    com("--- 5. consulta (Power Query): Layouts/Financeiro/Power Query - QR_Recebimentos.txt")
    a("CONSULTA", "QR_Recebimentos", M.rstrip("\n").replace("\n", "\\n"))
    a("CARREGAR_CONSULTA", "F_Recebimentos!A5", "QR_Recebimentos", "", "é o 'Carregar para > Tabela' dos cliques")
    for c in QRF:
        a("NOVA_COLUNA", "QR_Recebimentos", c, "", "fórmula ao lado da consulta (repasse por parcela)")
    for c in ["Vencimento", "Pagamento", "Recebimento", "Vencimento do repasse"]:
        a("FORMATO", f"QR_Recebimentos[*].{c}", "dd/mm/yyyy")
    for c in ["Valor", "Valor líquido", "Repasse devido", "Repasse feito", "Repasse pendente"]:
        a("FORMATO", f"QR_Recebimentos[*].{c}", MOEDA)
    pct = lambda p: f'SOMASES(TF_Contratos[{p}];TF_Contratos[Cód. do caso];{C};TF_Contratos[Natureza];{N})'
    a("FORMULA", "QR_Recebimentos[*].Repasse devido",
      f'=SE([@Status]<>"Pago";"";[@Valor]*({pct("% Dra. Marcella")}+{pct("% Dra. Miriam")}))', "", "só de parcela paga, sobre o valor cheio")
    a("FORMULA", "QR_Recebimentos[*].Vencimento do repasse",
      '=SE(OU(N([@[Repasse devido]])=0;[@Recebimento]="");"";[@Recebimento]+2)', "", "2 dias depois de o dinheiro entrar na conta")
    a("FORMULA", "QR_Recebimentos[*].Repasse feito",
      f'=SE([@[Repasse devido]]="";"";SOMASES(TF_Repasses[Valor repassado];TF_Repasses[Cód. do caso];{C};TF_Repasses[Natureza];{N};'
      'TF_Repasses[Nº da parcela];[@[Nº da parcela]]))')
    a("FORMULA", "QR_Recebimentos[*].Repasse pendente", '=SE([@[Repasse devido]]="";"";MÁXIMO(0;[@[Repasse devido]]-[@[Repasse feito]]))')
    a("FORMULA", "QR_Recebimentos[*].Status do repasse",
      '=SE([@[Repasse devido]]="";"";SE([@[Repasse devido]]=0;"Sem repasse";SE([@[Repasse pendente]]<=0,005;"Feito";'
      'SE(E([@[Vencimento do repasse]]<>"";[@[Vencimento do repasse]]<HOJE());"Vencido";"Pendente"))))')
    com("--- 6. relatório do contrato (lê a F_Recebimentos e a F_Repasses)")
    q = lambda extra="": f'QR_Recebimentos[Cód. do caso];{C};QR_Recebimentos[Natureza];{N}{extra}'
    st = lambda v: f';QR_Recebimentos[Status];"{v}"'
    a("FORMULA", "TF_Contratos[*].Parcelas pagas", f'=SE({C}="";"";CONT.SES({q(st("Pago"))}))')
    a("FORMULA", "TF_Contratos[*].Parcelas pendentes", f'=SE({C}="";"";MÁXIMO(0;N([@[Qtde de parcelas]])-N([@[Parcelas pagas]])))')
    a("FORMULA", "TF_Contratos[*].Parcelas vencidas", f'=SE({C}="";"";CONT.SES({q(st("Vencido"))}))')
    a("FORMULA", "TF_Contratos[*].Próximo vencimento",
      f'=SE({C}="";"";SEERRO(1/(1/MÍNIMOSES(QR_Recebimentos[Vencimento];{q(st("Pendente"))}));""))')
    a("FORMULA", "TF_Contratos[*].Valor recebido", f'=SE({C}="";"";SOMASES(QR_Recebimentos[Valor];{q(st("Pago"))}))')
    a("FORMULA", "TF_Contratos[*].Valor em aberto", f'=SE({C}="";"";MÁXIMO(0;N([@[Valor contratado]])-N([@[Valor recebido]])))')
    a("FORMULA", "TF_Contratos[*].Repasse devido", f'=SE({C}="";"";SOMASES(QR_Recebimentos[Repasse devido];{q()}))')
    a("FORMULA", "TF_Contratos[*].Repasse feito",
      f'=SE({C}="";"";SOMASES(TF_Repasses[Valor repassado];TF_Repasses[Cód. do caso];{C};TF_Repasses[Natureza];{N}))')
    a("FORMULA", "TF_Contratos[*].Repasse pendente", f'=SE({C}="";"";MÁXIMO(0;N([@[Repasse devido]])-N([@[Repasse feito]])))')
    a("FORMULA", "TF_Contratos[*].Repasse vencido",
      f'=SE({C}="";"";SOMASES(QR_Recebimentos[Repasse pendente];{q(";QR_Recebimentos[Status do repasse];" + chr(34) + "Vencido" + chr(34))}))')
    a("FORMULA", "TF_Contratos[*].Status",
      f'=SE({C}="";"";SE(OU({N}="";N([@[Qtde de parcelas]])=0;N([@[Valor da parcela]])=0);"Falta cadastro";'
      'SE(N([@[Valor em aberto]])<=0,005;"Quitado";SE(N([@[Parcelas vencidas]])>0;"Vencido";'
      'SE([@[Próximo vencimento]]="";"Sem cobrança";SE([@[Próximo vencimento]]-HOJE()<=7;"Vence em 7 dias";"Em dia"))))))')
    com("--- 7. repasse lançado: vencimento e valor devido da parcela, e o Status da linha")
    pq = f'QR_Recebimentos[Cód. do caso];{C};QR_Recebimentos[Natureza];{N};QR_Recebimentos[Nº da parcela];[@[Nº da parcela]]'
    a("FORMULA", "TF_Repasses[*].Vencimento da parcela",
      f'=SE({C}="";"";SEERRO(1/(1/MÍNIMOSES(QR_Recebimentos[Vencimento];{pq}));"parcela não encontrada"))')
    a("FORMULA", "TF_Repasses[*].Valor devido",
      f'=SE(OU({C}="";[@Parceira]="");"";SOMASES(QR_Recebimentos[Valor];{pq};QR_Recebimentos[Status];"Pago")*'
      f'SOMASES(SE([@Parceira]="Dra. Marcella";TF_Contratos[% Dra. Marcella];TF_Contratos[% Dra. Miriam]);'
      f'TF_Contratos[Cód. do caso];{C};TF_Contratos[Natureza];{N}))', "", "parte DESTA parceira na parcela paga")
    a("FORMULA", "TF_Repasses[*].Status",
      f'=SE({C}="";"";SE([@[Vencimento da parcela]]="parcela não encontrada";"Parcela não encontrada";'
      'SE([@[Data do repasse]]="";SE(E(N(SOMASES(QR_Recebimentos[Vencimento do repasse];' + pq +
      '))>0;SOMASES(QR_Recebimentos[Vencimento do repasse];' + pq + ')<HOJE());"Vencido";"Pendente");'
      'SE(N([@[Valor repassado]])+0,005<N([@[Valor devido]]);"Parcial";"Feito"))))', "",
      "Feito / Parcial / Pendente / Vencido (linha sem data) / Parcela não encontrada")
    com("--- 8. topo das abas")
    a("TEXTO", "F_Recebimentos!A2", "Tabela automática (cobranças do Asaas + recebimentos à vista da F_Contratos): não digite aqui. "
      "Para atualizar: Dados > Atualizar tudo.", "", "já escrito na 1a versão; reescrever não muda nada")
    a("FORMULA", "F_Repasses!B1", "=SOMA(TF_Repasses[Valor repassado])")
    a("FORMULA", "F_Repasses!B2", "=SOMA(QR_Recebimentos[Repasse pendente])")
    a("FORMULA", "F_Repasses!B3", '=SOMASES(QR_Recebimentos[Repasse pendente];QR_Recebimentos[Status do repasse];"Vencido")')
    a("FORMATO", "F_Repasses!B1:B3", MOEDA)
    com("--- 9. cores: fórmula = cinza-azulado; você digita = branco; consulta = azul claro; pendência = texto vinho")
    for c in tc:
        a("COR", f"TF_Contratos[*].{c}", GB if c in TC_FORMULA else WH)
    for c in tr:
        a("COR", f"TF_Repasses[*].{c}", GB if c in TR_FORMULA else WH)
    for c in QR:
        a("COR", f"QR_Recebimentos[*].{c}", LB)
    for c in QRF:
        a("COR", f"QR_Recebimentos[*].{c}", GB)
    a("COR_SE", "TF_Contratos[*].Status", "Vencido;Sem cobrança;Falta cadastro|fonte=" + VI)
    for c in ["Parcelas vencidas", "Repasse pendente", "Repasse vencido"]:
        a("COR_SE", f"TF_Contratos[*].{c}", ">0|fonte=" + VI)
    a("COR_SE", "QR_Recebimentos[*].Natureza", "VERIFICAR|fonte=" + VI)
    a("COR_SE", "QR_Recebimentos[*].Status", "Vencido;VERIFICAR|fonte=" + VI)
    a("COR_SE", "QR_Recebimentos[*].Status do repasse", "Vencido;Pendente|fonte=" + VI)
    a("COR_SE", "TF_Repasses[*].Status", "Vencido;Pendente;Parcial;não encontrada|fonte=" + VI)
    com("--- 10. ajuda ao clicar na célula")
    H = {
        ("TF_Contratos", "Status"): "Calculado: Falta cadastro, Quitado, Vencido, Sem cobrança (falta criar a cobrança), Vence em 7 dias ou Em dia.",
        ("TF_Contratos", "Cód. do caso"): "Código do caso no Controle (C0000000). Um caso pode ter até 3 linhas: uma por Natureza.",
        ("TF_Contratos", "Natureza"): "Contratual, Atrasados ou Sucumbencial. Uma linha por natureza; é por ela que cada recebimento acha o seu contrato.",
        ("TF_Contratos", "Tipo de cobrança"): "Boleto, Cartão, Pix ou Transferência.",
        ("TF_Contratos", "Forma de pgto"): "Parcelado ou À vista.",
        ("TF_Contratos", "Qtde de parcelas"): "Quantas parcelas foram cobradas (À vista = 1). Com o Valor da parcela, liga a cobrança do Asaas a este contrato quando o caso tem mais de um.",
        ("TF_Contratos", "Valor da parcela"): "O valor de cada parcela, igual ao da cobrança no Asaas.",
        ("TF_Contratos", "% Dra. Marcella"): "Parte da parceira neste contrato (vira repasse de cada parcela paga).",
        ("TF_Contratos", "% Dra. Miriam"): "Parte da parceira neste contrato (vira repasse de cada parcela paga).",
        ("TF_Contratos", "Recebimento à vista (Pix/transferência) - data"): "Só para pagamento à vista por Pix ou transferência (não vem no relatório do Asaas). Vai sozinho para a F_Recebimentos.",
        ("TF_Contratos", "Recebimento à vista (Pix/transferência) - valor"): "Só para pagamento à vista por Pix ou transferência. Vai sozinho para a F_Recebimentos.",
        ("TF_Contratos", "Valor previsto (Jurídico 1)"): "Vem da Base: honorários do Jurídico 1 conforme a Natureza (os contratuais são exatos; atrasados e sucumbenciais, estimativa).",
        ("TF_Contratos", "Diferença"): "Valor contratado menos o previsto no Jurídico 1.",
        ("TF_Contratos", "Repasse vencido"): "Repasse de parcela paga há mais de 2 dias e ainda não lançado na F_Repasses.",
        ("TF_Repasses", "Status"): "Feito, Parcial (repassado menos que o devido), Pendente ou Vencido (linha sem data) ou Parcela não encontrada. A lista de TODOS os repasses a fazer está na F_Recebimentos, coluna Status do repasse.",
        ("TF_Repasses", "Valor devido"): "A parte desta parceira na parcela paga (valor da parcela x % do contrato).",
        ("TF_Repasses", "Cód. do caso"): "Código do caso (C0000000).",
        ("TF_Repasses", "Natureza"): "Contratual, Atrasados ou Sucumbencial: a do contrato da parcela.",
        ("TF_Repasses", "Nº da parcela"): "O nº da parcela na F_Recebimentos. O vencimento aparece à esquerda para conferir.",
        ("TF_Repasses", "Parceira"): "Dra. Marcella ou Dra. Miriam (uma linha para cada).",
        ("TF_Repasses", "Data do repasse"): "Data em que o valor foi repassado à parceira.",
        ("TF_Repasses", "Valor repassado"): "Valor repassado a esta parceira.",
    }
    for (t, c), txt in H.items():
        a("AJUDA", f"{t}[*].{c}", f"{c}|{txt}")
    open(saida, "w", encoding="utf-8-sig", newline="").write("\r\n".join(L) + "\r\n")
    return len(L)


if __name__ == "__main__":
    nome = sys.argv[1] if len(sys.argv) > 1 else "Recebimentos - estrutura.txt"
    print(gerar(os.path.join(RAIZ, "Importação de dados", nome)))
