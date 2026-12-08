#!/usr/bin/env python3
"""Auditoria estatica dos modulos VBA deste projeto.

Roda ANTES de entregar qualquer .txt de versao. Cada check aqui existe porque
o erro correspondente ja aconteceu e custou uma rodada:

  nome repetido   - 11/08: UP_EscreverCampoDoBloco foi acrescentado a um modulo
                    que JA a tinha. "Nome repetido encontrado" trava a
                    compilacao do PROJETO INTEIRO, entao nem o AtualizarModulos
                    roda para consertar - o usuario fica sem saida pelo Excel.
  Dim duplicado   - VBA nao aceita a mesma variavel declarada duas vezes no
                    mesmo procedimento.
  '): _'          - continuacao de linha nao pode seguir separador de statements.
  declaracao orfa - variavel de modulo escrita DEPOIS do primeiro Sub/Function
                    deixa de ser de modulo; o erro aponta para outro lugar.
  Sub x End       - desbalanceamento.
  Const continuado - 09/09: o check do Const so' olhava a PRIMEIRA linha
                    fisica. Um Const de 6 continuacoes com Chr(234) na
                    ultima passou batido - e Chr() em Const trava o
                    projeto INTEIRO. Agora a leitura e' da linha LOGICA.
  var indefinida  - 21/09: a v72 do UploadsProdigi tirou o "Dim bSemArvore" e
                    DEIXOU o uso dela 90 linhas abaixo. "Variavel nao
                    definida" e' erro de COMPILACAO e derruba o projeto
                    inteiro. O check "usado ANTES do Dim" nao pegava: ele so'
                    ve variavel que TEM Dim em algum lugar. 🚩 E ele expos
                    TRES cegueiras antigas do proprio auditor, que faziam o
                    check de Dim duplicado perder casos reais: parametro em
                    linha de CONTINUACAO (o "_" virava o nome), segundo "Dim"
                    depois de um ":" na mesma linha, e "Dim x As Y ' texto".
  proc indefinido - 09/09: GerarDiagnostico chamava GD_Norm em duas linhas e
                    GD_Norm nao existia em modulo nenhum. "Sub ou Function nao
                    definida" e' erro de COMPILACAO e derruba o projeto
                    inteiro - inclusive o AtualizarModulos, que e' quem traria
                    o conserto. Este e' o unico check CRUZADO: ele so' pode ser
                    feito com todos os modulos na mao, porque um modulo chama
                    legitimamente o Public do outro (GU_*, sobretudo).

Uso:  python3 _auditar_vba.py [arquivo.txt ...]     (sem argumento: os mais
      recentes de cada modulo)
"""
import collections
import glob
import io
import os
import re
import sys

RE_PROC = re.compile(r'^\s*(?:Public\s+|Private\s+|Friend\s+)?'
                     r'(?:Static\s+)?(Sub|Function|Property\s+(?:Get|Let|Set))\s+(\w+)',
                     re.I)
RE_END = re.compile(r'^\s*End\s+(Sub|Function|Property)\s*$', re.I)
# Declaracao de nivel de MODULO. Tudo isto so' pode aparecer na secao de
# declaracoes, ANTES do primeiro procedimento; depois dele o VBA responde "Only
# comments may appear after End Sub/End Function".
# O "Const" entrou em 21/08: um "Private Const EX_MAX_MSGBOX As Long = 950" foi
# parar no meio do ExecutarSiam e a regex antiga - que exigia "<nome> As" logo
# depois do Private - nao casava, porque ali o que vem e' a palavra "Const".
# Const LOCAL (dentro de Sub/Function) e' legitimo e nao passa por aqui: o
# check so' roda fora de procedimento.
RE_DECL = re.compile(r'^\s*(?:Private|Public|Global|Dim|Static)\s+'
                     r'(?:Const\s+\w+|WithEvents\s+\w+|Type\s+\w+|\w+\s+As\s)'
                     r'|^\s*(?:Private|Public)\s+(?:Declare|Enum)\s', re.I)

# Palavras que o VBA reserva e que NAO podem virar nome de variavel. A lista e'
# curta de proposito: so' as que quebram a compilacao com certeza, para nao
# produzir alarme falso (VBA aceita Name, Date, Len... como identificador).
# Em 14/08 um "Dim iF As Long" (contador de saida) parou o UploadsProdigi
# inteiro: VBA nao distingue maiusculas, entao "iF" E' a palavra-chave "If", e o
# erro que aparece e' so' "Erro de sintaxe" - sem dizer qual linha e por que.
RE_DIM = re.compile(r'\s*(?:Dim|Static)\s+(.*)$', re.I)

RESERVADAS = {
    "if", "then", "else", "elseif", "for", "next", "to", "step", "do", "loop",
    "while", "wend", "until", "end", "sub", "function", "dim", "set", "let",
    "const", "as", "is", "not", "and", "or", "xor", "mod", "new", "me",
    "nothing", "exit", "each", "in", "case", "select", "with", "call", "on",
    "goto", "gosub", "resume", "option", "public", "private", "friend",
    "static", "byval", "byref", "optional", "redim", "preserve", "type",
    "property", "get", "stop", "erase", "declare", "lib", "alias", "enum",
    "true", "false", "null", "empty", "rem",
    # 04/12/2026 (projeto LMU): palavras que o VBA trata como COMANDO no parser
    # (Print #, Open, Line Input...). "Dim sPC" virou "Spc" - a funcao do Print -
    # e o modulo Utils inteiro deixou de compilar ("Erro de sintaxe") so' quando
    # a rotina foi chamada pela 1a vez (compilacao sob demanda).
    "spc", "tab", "print", "open", "close", "input", "line", "write", "put",
    "seek", "lock", "unlock",
}
RE_NOME_DIM = re.compile(r'\b(?:Dim|Const|Static)\s+(\w+)', re.I)
class _Nome:
    def __init__(self, n): self._n = n
    def group(self, i): return self._n


def _nomes_declarados(ln):
    """Todos os nomes de um Dim/Const/Static (separados por virgula), fora de
    literal e de comentario. Devolve objetos com .group(1), como o finditer."""
    out = []
    for m in re.finditer(r'\b(?:Dim|Const|Static)\s+(.*)', ln, re.I):
        resto, em_str, corte = m.group(1), False, None
        for k, ch in enumerate(resto):
            if ch == '"':
                em_str = not em_str
            elif not em_str and ch in "':":
                corte = k
                break
        if corte is not None:
            resto = resto[:corte]
        prof, peca, pecas = 0, "", []
        for ch in resto:
            if ch == "(":
                prof += 1
            elif ch == ")":
                prof -= 1
            if ch == "," and prof == 0:
                pecas.append(peca); peca = ""
            else:
                peca += ch
        pecas.append(peca)
        for p in pecas:
            mn = re.match(r'\s*(\w+)', p)
            if mn:
                out.append(_Nome(mn.group(1)))
    return out


RE_NOME_FOR = re.compile(r'^\s*For\s+(?:Each\s+)?(\w+)\s', re.I)

# ── Variavel USADA e nunca DECLARADA ────────────────────────────────────────
#
# 21/09/2026. A v72 do UploadsProdigi tirou a declaracao de "bSemArvore" (o
# gate da arvore saiu) e DEIXOU o uso dela numa condicao, 90 linhas abaixo:
#
#     ElseIf colFase > 0 And (UP_Norm(sStatus) = "ok" Or bSemArvore) Then
#
# "Variavel nao definida" e' erro de COMPILACAO: derruba o PROJETO INTEIRO, e
# com ele o AtualizarModulos, que seria quem traria o conserto. Nenhum check
# pegava - o "usado ANTES do Dim" so' ve variavel que TEM Dim em algum lugar,
# e aqui nao havia Dim nenhum. A classe e' "removi a declaracao e esqueci o
# uso", que e' o que edicao automatizada faz o tempo todo.
#
# ESTREITO de proposito, pela CONVENCAO DE NOME deste projeto:
#   - so' identificadores no padrao humgaro <1-3 minusculas><Maiuscula>...
#     (bSemArvore, sStatus, nLinha, colFase, mAvisoFases). Nome fora disso
#     nao e' variavel deste codigo, e acusa-lo seria alarme falso;
#   - PREFIXOS DE CONSTANTE do VBA/Office ficam de fora (vb, xl, mso, ad, ppt,
#     olp...): "vbTextCompare" casa o padrao e e' constante da linguagem;
#   - o "declarado" e' GENEROSO e vale para o PROJETO todo no nivel de modulo,
#     mais os locais/parametros/For do proprio procedimento - errar para o
#     lado de nao acusar e' o lado barato.
RE_HUNGARO = re.compile(r'^[a-z]{1,3}[A-Z]\w*$')
# Constantes da linguagem e das bibliotecas do Office. Sao os prefixos, nao os
# nomes: a lista de nomes nunca estaria completa.
PREF_CONST = ("vb", "xl", "mso", "ad", "ppt", "wiz", "so")
# Nomes soltos que casam o padrao e nao sao variaveis deste codigo.
NAO_VAR = {"nothing", "istrue", "isfalse"}
# Declaracao de Const, com o lado direito do "=" no grupo 1.
RE_CONST = re.compile(r'^\s*(?:Public\s+|Private\s+|Global\s+)?Const\s+\w+'
                      r'(?:\s+As\s+\w+)?\s*=\s*(.+)$', re.I)


def nomes_de_modulo(caminho, so_publicos=False):
    """Nomes declarados na secao de DECLARACOES (antes do 1o procedimento).

    Sao os visiveis de qualquer procedimento do modulo - e os Public, de
    qualquer modulo do projeto. Inclui campos de Type e membros de Enum, que
    nao custam nada e so' fazem o check acusar menos.

    🚩 `so_publicos=True` devolve SO' o que e' visivel DE FORA: Public/Global
    de nivel de modulo, e nada de dentro de Type/Enum. 08/10/2026: o saco
    cruzado era a uniao de TUDO de TODOS os modulos, e com isso um `Private` -
    ou um CAMPO de Type - de um modulo autorizava o nome em qualquer outro.
    Foi assim que `GC_CodPorSigla(sSigla, sAba)` passou por este auditor e
    travou o projeto em producao: `sAba` e' campo do TGeralCaminhos (GeralUtils)
    e o GerarCotas nao o declara em lugar nenhum.
    """
    achados = set()
    dentro = False
    em_bloco = False          # dentro de Type/Enum: os campos NAO sao globais
    for ln in io.open(caminho, encoding='utf-8', errors='replace').read().split('\n'):
        if ln.lstrip().startswith("'"):
            continue
        if RE_PROC.match(ln):
            dentro = True
        elif RE_END.match(ln):
            dentro = False
        if dentro:
            continue
        if re.match(r'\s*(?:Public\s+|Private\s+)?(?:Type|Enum)\s+\w+', ln, re.I):
            em_bloco = True
            continue
        if re.match(r'\s*End\s+(?:Type|Enum)\b', ln, re.I):
            em_bloco = False
            continue
        if so_publicos:
            if em_bloco:
                continue
            if not re.match(r'\s*(?:Public|Global)\s', ln, re.I):
                continue
        m = re.match(r'\s*(?:Public\s+|Private\s+|Global\s+|Dim\s+|Static\s+)*'
                     r'(?:Const\s+|WithEvents\s+)?([A-Za-z_]\w*)\s*(?:\([^)]*\))?'
                     r'\s*(?:As\s|=)', ln, re.I)
        if m:
            achados.add(m.group(1).lower())
    return achados


def auditar(caminho, globais=None):
    globais = globais or set()
    linhas = io.open(caminho, encoding='utf-8', errors='replace').read().split('\n')
    erros = []
    procs = collections.Counter()
    dentro = None
    dims = collections.Counter()
    abre = fecha = 0
    primeiro = None
    # Por procedimento: numeros de arquivo ja abertos (Open ... As #n) e os
    # Print/Write feitos ANTES da abertura.
    abertos = set()
    prints_cedo = []
    dims_pos = {}
    usos = {}
    usos_cap = {}
    locais = set()
    params = set()

    # ── Continuacoes de linha: o VBA aceita no maximo 25 " _" por statement ──
    # Passando disso o modulo nao compila: "erro VBA 40192 - Numero excessivo de
    # continuacoes de linhas". Em 24/08 o UploadsProdigi estourou (27) ao ganhar
    # os campos da ciencia no JSON, e o AtualizarModulos simplesmente NAO o
    # instalou - a rodada seguinte correu com a versao antiga e a unica pista
    # era a linha ERROS: do log, com a MsgBox dizendo OK para os outros 14.
    MAX_CONT = 24            # 24 continuacoes = 25 linhas fisicas
    ncont = 0
    ini_cont = 0
    for i, ln in enumerate(linhas, 1):
        if ln.rstrip().endswith(" _") and not ln.lstrip().startswith("'"):
            if ncont == 0:
                ini_cont = i
            ncont += 1
        else:
            if ncont > MAX_CONT:
                erros.append("L%d: %d continuacoes de linha num statement so' "
                             "(maximo do VBA: %d) - o modulo NAO compila "
                             "(erro 40192). Quebre em varios statements."
                             % (ini_cont, ncont, MAX_CONT))
            ncont = 0
    if ncont > MAX_CONT:
        erros.append("L%d: %d continuacoes de linha num statement so' (maximo do "
                     "VBA: %d) - o modulo NAO compila (erro 40192)."
                     % (ini_cont, ncont, MAX_CONT))

    # ── STRING LITERAL ABERTA no fim da linha ───────────────────────────────
    # 🚩 24/10/2026, defeito MEU, achado minutos depois de ele existir: ao
    # reescrever a pendencia a(91) do AtualizarModulos por script, um
    # `rstrip('"')` comeu a aspa de FECHAMENTO da linha
    #     a(91) = "Dados Prodigi|...|clica Atribuir no Prodigi
    # Literal aberto e' "Erro de compilacao - Esperada: expressao" e derruba o
    # PROJETO INTEIRO, inclusive o AtualizarModulos, que e' quem traria o
    # conserto: a saida e' editar a linha a mao no VBE.
    #
    # 🚩 E O AUDITOR ERA CEGO A ISSO - a familia inteira de "erro de sintaxe
    # que o VBE nao explica" ja tinha check (a barra invertida solta, 27/08; o
    # comentario sem apostrofo, 07/09; duas assinaturas na mesma linha, 03/09;
    # o comentario entre continuacoes, 30/09) e justamente a aspa, que e' o que
    # edicao automatizada mais quebra, nao tinha. O instrumento que existe para
    # pegar esta classe nao a pegava.
    #
    # O MODELO E' O DA LINGUAGEM, nao heuristica de contagem: em VBA (1) um
    # literal NUNCA atravessa a quebra de linha - nem a continuacao " _", que
    # forma UMA linha logica mas DOIS literais -, e (2) o apostrofo FORA de
    # literal abre comentario ate' o fim da linha, enquanto DENTRO dele e'
    # texto. Por isso a varredura e' por linha fisica, com o estado zerado em
    # cada uma, e `""` conta como escape. E' a mesma semantica do AM_NormVBA
    # (22/10), de onde o modelo saiu.
    #
    # Medido nos 18 modulos atuais: ZERO ocorrencias - o check nasce sem alarme
    # falso, e acusa o arquivo defeituoso que o produziu.
    for i, ln in enumerate(linhas, 1):
        texto = ln.rstrip('\r\n')
        j, m, dentro = 0, len(texto), False
        while j < m:
            c = texto[j]
            if dentro:
                if c == '"':
                    if j + 1 < m and texto[j + 1] == '"':
                        j += 2
                        continue
                    dentro = False
            else:
                if c == '"':
                    dentro = True
                elif c == "'":
                    break        # comentario: o resto da linha nao e' codigo
            j += 1
        if dentro:
            erros.append("L%d: string literal ABERTA no fim da linha (falta a "
                         "aspa de fechamento) - o modulo NAO compila e derruba "
                         "o projeto inteiro: %s" % (i, texto.strip()[:70]))

    # ── BLOCOS DESBALANCEADOS (If/For/Do/While/With/Select) ─────────────────
    # 🚩 26/10/2026, defeito MEU, medido em producao: o auditor abriu o VBE e
    # o DadosSiam nao compilava - "End If sem bloco If" na Ln 2103. Os `End If`
    # orfaos eram residuo da remocao da regra da concessao (22/10): o bloco
    # saiu e o `End If` dele ficou.
    #
    # 🚩 E EM 27/10 O MESMO ERRO VOLTOU, com o check JA ESCRITO e dando 0 em 18
    # modulos. A causa: ele so' modelava `If`/`End If`, e o VBE nao conta - ele
    # exige ANINHAMENTO. No `GT_LerResultados` o estado era:
    #
    #     L5768  If colExercPP > 0 ... Then     <- A
    #     L5771    For rPP = ...                <- B, dentro de A
    #     ...
    #     L5811    End If                       fecha o If de dentro do For  OK
    #     L5812    End If                       tenta fechar A - mas B esta aberto
    #     L5813    Next rPP
    #
    # A CONTAGEM FECHAVA (dois `If`, dois `End If`) e o codigo NAO COMPILAVA.
    # Contar nao e' o mesmo que aninhar: `End If` que atravessa um `For` aberto
    # e' exatamente o "End If sem bloco If" do VBE.
    #
    # Agora a pilha e' UNICA e guarda o TIPO de cada bloco; o fechamento tem de
    # casar com o topo. Isso pega tambem `Next` fora de ordem, `Loop` sem `Do`,
    # `End With` perdido - a mesma classe, que derruba o projeto do mesmo jeito.
    #
    # 🚩 E A LINHA LOGICA E' PARTIDA PELOS ':' FORA DE LITERAL. Em VBA um bloco
    # inteiro cabe numa linha (`Do While ...: ... : Loop`, `For i = ...: ...:
    # Next i`), e sem partir a regua acusava 12 dos 18 modulos - o alarme falso
    # que ensina a ignorar o alarme. Medido em 27/10: com a partida, 1 de 18, e
    # e' o defeito de verdade.
    #
    # O resto do modelo continua o de 26/10:
    #   (1) `If ... Then` so' ABRE quando o `Then` fecha a linha logica;
    #       `If x Then y = 1` e' one-liner e nao abre;
    #   (2) literal nao atravessa a quebra de linha e apostrofo FORA de literal
    #       abre comentario;
    #   (3) a pilha e' POR PROCEDIMENTO: `End Sub` com pilha cheia e' bloco sem
    #       fechamento, o erro espelho;
    #   (4) `#If`/`#End If` (compilacao condicional) ficam de fora.
    _AB = [("if",     re.compile(r"^(?:\d+:\s*)?If\b", re.I)),
           ("select", re.compile(r"^Select\s+Case\b", re.I)),
           ("for",    re.compile(r"^For\b", re.I)),
           ("do",     re.compile(r"^Do\b", re.I)),
           ("while",  re.compile(r"^While\b", re.I)),
           ("with",   re.compile(r"^With\b", re.I))]
    _FE = [("if",     re.compile(r"^End\s+If$", re.I)),
           ("select", re.compile(r"^End\s+Select$", re.I)),
           ("for",    re.compile(r"^Next\b", re.I)),
           ("do",     re.compile(r"^Loop\b", re.I)),
           ("while",  re.compile(r"^Wend$", re.I)),
           ("with",   re.compile(r"^End\s+With$", re.I))]
    _FIM = {"if": "End If", "select": "End Select", "for": "Next",
            "do": "Loop", "while": "Wend", "with": "End With"}
    RX_THEN_B = re.compile(r"\bThen$", re.I)
    RX_ELSEIF = re.compile(r"^ElseIf\b.*\bThen$", re.I)
    RX_PROC_B = re.compile(r"^(?:Public\s+|Private\s+|Friend\s+)?(?:Static\s+)?"
                           r"(?:Sub|Function|Property\s+\w+)\b\s*(\w+)?", re.I)
    RX_EPROC_B = re.compile(r"^End\s+(?:Sub|Function|Property)$", re.I)

    def _stmts(c):
        """Parte pelos ':' fora de literal - um bloco inteiro cabe numa linha."""
        out, buf, i, n, lit = [], [], 0, len(c), False
        while i < n:
            ch = c[i]
            if lit:
                buf.append(ch)
                if ch == '"':
                    if i + 1 < n and c[i + 1] == '"':
                        buf.append('"'); i += 2; continue
                    lit = False
                i += 1; continue
            if ch == '"':
                buf.append(ch); lit = True; i += 1; continue
            if ch == ":":
                out.append("".join(buf).strip()); buf = []; i += 1; continue
            buf.append(ch); i += 1
        out.append("".join(buf).strip())
        return [s for s in out if s]

    _proc_b, _ini_b, _pilha_b = None, 0, []
    _buf_b, _n0_b = "", 0
    for i, ln in enumerate(linhas, 1):
        d = _sem_texto(ln).rstrip()
        if not _buf_b:
            _n0_b = i
        if d.endswith(" _"):
            _buf_b += d[:-1]
            continue
        st_all, n = (_buf_b + d).strip(), _n0_b
        _buf_b = ""
        if not st_all or st_all.startswith("#"):
            continue
        for st in _stmts(st_all):
            if RX_EPROC_B.match(st):
                if _pilha_b:
                    k0, l0 = _pilha_b[0]
                    erros.append("L%d: %s termina com %d bloco(s) ABERTO(S) - falta "
                                 "'%s' do bloco de L%d - o modulo NAO compila e "
                                 "derruba o projeto inteiro"
                                 % (_ini_b, _proc_b or "(proc)", len(_pilha_b),
                                    _FIM[k0], l0))
                _proc_b, _pilha_b = None, []
                continue
            m = RX_PROC_B.match(st)
            if m and re.match(r"^(?:Public\s+|Private\s+|Friend\s+)?(?:Static\s+)?"
                              r"(?:Sub|Function|Property)\b", st, re.I):
                _proc_b, _ini_b, _pilha_b = (m.group(1) or "(proc)"), n, []
                continue
            if _proc_b is None:
                continue
            _fechou = False
            for k, rx in _FE:
                if rx.match(st):
                    _fechou = True
                    if not _pilha_b:
                        erros.append("L%d: '%s' SEM bloco aberto em %s - o modulo "
                                     "NAO compila e derruba o projeto inteiro (o "
                                     "VBE para no PRIMEIRO: varra o arquivo todo)"
                                     % (n, st[:30], _proc_b))
                    elif _pilha_b[-1][0] != k:
                        erros.append("L%d: '%s' fecha FORA DE ORDEM em %s - o bloco "
                                     "aberto e' '%s' da L%d. O VBE diz 'End If sem "
                                     "bloco If' e o projeto nao compila"
                                     % (n, st[:30], _proc_b,
                                        _pilha_b[-1][0].upper(), _pilha_b[-1][1]))
                        _pilha_b.pop()
                    else:
                        _pilha_b.pop()
                    break
            if _fechou:
                continue
            if RX_ELSEIF.match(st):
                if not _pilha_b or _pilha_b[-1][0] != "if":
                    erros.append("L%d: 'ElseIf' SEM bloco If em %s - o modulo NAO "
                                 "compila" % (n, _proc_b))
                continue
            for k, rx in _AB:
                if rx.match(st):
                    if k == "if" and not RX_THEN_B.search(st):
                        break
                    _pilha_b.append((k, n))
                    break

    # ── COMENTARIO no meio de um statement CONTINUADO ───────────────────────
    # 🚩 30/09/2026, e custou o PROJETO INTEIRO sem compilar. Em VBA a
    # continuacao de linha (" _") forma UMA linha logica; um comentario entre
    # duas continuacoes a PARTE, e o VBE devolve apenas "Erro de sintaxe" - sem
    # dizer o motivo nem a causa. Com o projeto sem compilar NENHUMA macro roda,
    # inclusive o AtualizarModulos, que e' quem traria o conserto: a saida e'
    # apagar as linhas a mao no VBE.
    #
    # E' a mesma familia da barra invertida solta (27/08) e do comentario que
    # perdeu o apostrofo (07/09): a linha PARECE legitima, o auditor passava
    # batido, e o erro do VBE nao ajuda. Um erro por statement, nao por linha.
    dentro_cont = False
    for i, ln in enumerate(linhas, 1):
        nu = ln.strip()
        if dentro_cont and (nu.startswith("'") or nu.upper().startswith("REM ")):
            erros.append("L%d: COMENTARIO no meio de um statement continuado por "
                         "\" _\" - em VBA a continuacao forma UMA linha logica e o "
                         "comentario a PARTE: o VBE devolve so' 'Erro de sintaxe' e "
                         "o PROJETO INTEIRO para de compilar. Ponha o comentario "
                         "ANTES do statement." % i)
            dentro_cont = False
            continue
        if nu.startswith("'"):
            continue
        dentro_cont = ln.rstrip().endswith(" _")

    # ── Left(x, Len(x) - N) DENTRO de IIf ────────────────────────────────────
    # O IIf do VBA NAO e' curto-circuito: e' funcao, e todo argumento e'
    # avaliado antes da chamada - os DOIS bracos, sempre. Com x vazio,
    # Len(x) - 1 da -1 e o Left levanta ERRO 5 ("Argumento ou chamada de
    # procedimento invalida") EM TEMPO DE EXECUCAO, esteja aquele braco
    # escolhido ou nao. Nada acusa na compilacao.
    #
    # Derrubou a fase 3 do M5 em 07/09 - dentro do proprio check que dizia
    # estar tudo certo, e so' na rodada em que passou a estar: enquanto a
    # variavel de erro vinha CHEIA o Left recebia numero positivo e funcionava.
    # 🚩 O braco que so' roda quando tudo da certo nunca e' exercitado.
    #
    # ESTREITO de proposito: so' a MESMA variavel em Left e Len, que estoura
    # sempre que ela esta vazia e nao tem como estar guardada (o IIf nao
    # guarda nada). "Left(s, p - 1)" com p de InStr fica de fora - ali a
    # guarda mora no If de cima, e acusar isso seria o alarme falso de sempre.
    RE_IIF_LEFT = re.compile(
        r'\b(Left|Right|Mid)\s*\(\s*(\w+)\s*,\s*Len\s*\(\s*\2\s*\)\s*-\s*\d', re.I)
    buf = ""
    ini_st = 0
    for i, ln in enumerate(linhas, 1):
        s = ln.rstrip()
        if buf == "":
            ini_st = i
        if s.lstrip().startswith("'") and buf == "":
            continue
        if s.endswith(" _"):
            buf += s[:-1] + " "
            continue
        buf += s
        if "IIf(" in buf:
            for m in RE_IIF_LEFT.finditer(buf[buf.index("IIf("):]):
                erros.append("L%d: %s dentro de IIf - o IIf avalia os DOIS "
                             "bracos, entao com '%s' vazio isto vira "
                             "%s(x, -1) e levanta erro 5 em tempo de execucao. "
                             "Monte a string antes, ou use um helper que trate "
                             "a lista vazia."
                             % (ini_st, m.group(0), m.group(2), m.group(1)))
        _guarda_e_uso(buf, ini_st, erros)
        buf = ""

    # ── Linha ORFA fora de procedimento ──────────────────────────────────────
    # Texto livre onde o VBA espera declaracao: e' o comentario que PERDEU o
    # apostrofo. O VBE devolve so' "Erro de sintaxe", sem dizer o motivo, e o
    # VBA compila o PROJETO ao rodar qualquer macro - entao nem o
    # AtualizarModulos sobe o conserto: a saida e' o VBE a mao ou o
    # ReinstalarM3.
    #
    # Em 07/09 estavam em TRES modulos ao mesmo tempo (GerarComunicado,
    # GerarPDFs, UploadsProdigi), todos da leva de 01/09 (pasta de teste): o
    # apostrofo da PRIMEIRA linha do bloco caiu nos tres. O check de 28/08 so'
    # pegava a barra invertida ("\'====="); aqui nao ha barra nenhuma - a
    # linha simplesmente comeca com um espaco e o texto do comentario.
    #
    # Campo de Type/Enum ("sNome As String") NAO e' orfao: o bloco e'
    # rastreado para nao produzir o alarme falso, que aqui seria em 5 modulos.
    RE_ORFA_OK = re.compile(
        r'^\s*(?:Option|Attribute|Dim|Private|Public|Global|Const|Static|'
        r'Type|Enum|Declare|Implements|WithEvents|ReDim|End\s+Type|End\s+Enum|#)',
        re.I)
    RE_TIPO_INI = re.compile(
        r'^\s*(?:Public\s+|Private\s+)?(Type|Enum)\s+\w+', re.I)
    RE_TIPO_FIM = re.compile(r'^\s*End\s+(Type|Enum)\b', re.I)
    dentro_p = False
    dentro_t = False
    cont_o = False
    for i, ln in enumerate(linhas, 1):
        s = ln.rstrip()
        eh_rem = s.lstrip().startswith("'") or re.match(r'^\s*REM\b', s, re.I)
        if cont_o:
            cont_o = s.endswith('_')
            continue
        cont_o = s.endswith('_') and not eh_rem
        if RE_TIPO_FIM.match(s):
            dentro_t = False
            continue
        if dentro_t:
            continue
        if RE_TIPO_INI.match(s):
            dentro_t = True
            continue
        if RE_PROC.match(s):
            dentro_p = True
            continue
        if RE_END.match(s):
            dentro_p = False
            continue
        if dentro_p or not s.strip() or eh_rem:
            continue
        if RE_ORFA_OK.match(s):
            continue
        erros.append("L%d: linha ORFA fora de procedimento - o modulo NAO "
                     "compila (\"Erro de sintaxe\", sem dizer o motivo). "
                     "Quase sempre e' um comentario sem o apostrofo: %s"
                     % (i, s.strip()[:70]))

    # LINHA LOGICA: a declaracao continuada com "_" e' UMA linha para o VBA, e
    # o check do Const so' olhava a PRIMEIRA fisica. Em 09/09 um
    # "Private Const GD_ROTEIRO As String = _" com Chr(234) na 6a continuacao
    # passou batido - e Chr() em Const e' "Expressao constante obrigatoria",
    # que trava o PROJETO INTEIRO. Meia leitura de uma declaracao de varias
    # linhas nao confere nada.
    logicas = {}
    k = 0
    while k < len(linhas):
        ini, acc = k + 1, linhas[k]
        while acc.rstrip().endswith('_') and k + 1 < len(linhas):
            k += 1
            acc = acc.rstrip()[:-1] + linhas[k]
        if ini != k + 1:
            logicas[ini] = acc
        k += 1

    for i, ln in enumerate(linhas, 1):
        if ln.lstrip().startswith("'"):
            continue
        m = RE_PROC.match(ln)
        if m:
            nome = m.group(2)
            procs[nome] += 1
            if procs[nome] == 2:
                erros.append("L%d: NOME REPETIDO '%s' - trava a compilacao do "
                             "projeto inteiro" % (i, nome))
            dentro, dims = nome, collections.Counter()
            abertos, prints_cedo = set(), []
            dims_pos, usos = {}, {}
            usos_cap = {}
            locais = set()
            # Nomes dos PARAMETROS: um Dim com o mesmo nome e' "Declaracao
            # duplicada no escopo atual". A assinatura pode continuar em varias
            # linhas ( _ ), entao junta-se ate' fechar o parentese.
            # 🚩 O "_" DA CONTINUACAO SAI NA JUNCAO, e isto era um defeito de
            # anos: mantendo-o, a parte depois da virgula fica " _ ByVal sFase
            # As String" e o extrator de nome casa o PROPRIO "_" (ele e' \w),
            # nao o "sFase". Resultado: todo parametro que morasse numa linha
            # de continuacao ficava FORA do conjunto de parametros - e com ele
            # o check "Dim com o mesmo nome de um PARAMETRO" nunca o via.
            # Achado em 21/09 pelo check novo de "usada e nunca declarada", que
            # acusou 440 parametros saudaveis por causa disto.
            assin, k2 = ln, i - 1
            while assin.rstrip().endswith(" _") and k2 + 1 < len(linhas):
                assin = assin.rstrip()[:-1] + " " + linhas[k2 + 1]
                k2 += 1
            mp2 = re.search(r'\((.*)\)', assin, re.S)
            params = set()
            if mp2:
                for parte in re.sub(r'\([^)]*\)', '', mp2.group(1)).split(','):
                    mv2 = re.match(r'\s*(?:ByVal\s+|ByRef\s+|Optional\s+)*(\w+)',
                                   parte, re.I)
                    if mv2:
                        params.add(mv2.group(1).lower())
            abre += 1
            if primeiro is None:
                primeiro = i
            continue
        if RE_END.match(ln):
            for k, v in dims.items():
                if v > 1:
                    erros.append("Dim duplicado '%s' em %s" % (k, dentro))
            # So' e' erro quando o PROPRIO procedimento abre aquele numero de
            # arquivo mais abaixo. Procedimento que RECEBE o nLog por parametro
            # (ou usa variavel de modulo) escreve nele legitimamente - quem
            # abriu foi o chamador.
            for nl, var, txt in prints_cedo:
                if var in abertos:
                    erros.append("L%d: Print/Write em #%s ANTES do 'Open ... As "
                                 "#%s' em %s: %s" % (nl, var, var, dentro, txt))
            for var, ldim in dims_pos.items():
                luso = usos.get(var)
                if luso is not None and luso < ldim:
                    erros.append("L%d: '%s' usado ANTES do 'Dim' (L%d) em %s - "
                                 "'Variable not defined' trava a compilacao"
                                 % (luso, var, ldim, dentro))
            # Usada e nunca declarada - ver RE_HUNGARO. O "declarado" ja' esta'
            # todo na mao aqui: locais + parametros do procedimento, mais os
            # nomes de nivel de modulo do projeto inteiro.
            for var, luso in sorted(usos.items(), key=lambda kv: kv[1]):
                if var in locais or var in params or var in globais:
                    continue
                if var in RESERVADAS or var in NAO_VAR:
                    continue
                if var.startswith(PREF_CONST):
                    continue
                orig = usos_cap.get(var, var)
                if not RE_HUNGARO.match(orig):
                    continue
                erros.append("L%d: '%s' USADA e nunca DECLARADA em %s - "
                             "'Variavel nao definida' trava a compilacao do "
                             "PROJETO INTEIRO (inclusive o AtualizarModulos)"
                             % (luso, orig, dentro))
            dentro, dims = None, collections.Counter()
            abertos, prints_cedo = set(), []
            fecha += 1
            continue
        if dentro:
            # ── TODOS os nomes do Dim, nao so' o primeiro ──────────────────
            # O regex antigo era r'\bDim\s+(\w+)': num "Dim a As String, b As
            # Long, c As Long" ele via APENAS o 'a'. Foi assim que passou um
            # "Dim ..., k As Long" numa Function que ja' tinha "Dim k As
            # Variant" - "Declaracao duplicada no escopo atual", que e' ERRO DE
            # COMPILACAO e derruba o PROJETO INTEIRO (inclusive o
            # AtualizarModulos, que traria o conserto: so' se sai disso
            # editando a mao no VBE ou pelo ReinstalarM3).
            #
            # Os parenteses saem antes do split para o "Dim a(1 To 4, 1 To 2)"
            # nao virar duas variaveis.
            # 🚩 A LINHA E' QUEBRADA EM STATEMENTS, e CADA UM pode ser um Dim.
            # O parser antigo fazia "group(1).split(':')[0]" - so' o PRIMEIRO
            # statement -, e com isso dois casos reais deste projeto ficavam de
            # fora do check de Dim duplicado, calados desde que ele existe:
            #   "Dim sBest As String: sBest = "": Dim dBest As Date"  (2o Dim)
            #   "Dim bCommit As Boolean   ' comentario"              (o '\s*$'
            #        do extrator nao casa com o comentario no fim)
            # Achados em 21/09 pelo check de "usada e nunca declarada", que os
            # acusou como variaveis sem declaracao em GerarPDFs (2),
            # ConfigurarAssunto (1) e UploadsProdigi (1).
            #
            # A ordem importa: literal PRIMEIRO, comentario depois. Invertendo,
            # o apostrofo DENTRO de uma string corta a linha ali.
            _lim = re.sub(r'"[^"]*"', '""', ln).split("'")[0]
            for _stmt in _lim.split(':'):
                mdim = RE_DIM.match(_stmt)
                if not mdim:
                    continue
                resto = re.sub(r'\([^)]*\)', '', mdim.group(1))
                for parte in resto.split(','):
                    # So' conta o que E' um declarador: <nome> [()] [As <tipo>].
                    # Qualquer outra coisa e' resto de expressao.
                    mv = re.match(r'\s*(\w+)\s*(?:As\s+(?:New\s+)?[\w.]+)?\s*$',
                                  parte, re.I)
                    if not mv:
                        continue
                    d = mv.group(1)
                    if d.lower() in ('as',):
                        continue
                    # 🚩 CHAVE EM MINUSCULAS (05/11/2026): VBA nao distingue
                    # maiusculas - "Dim af As AutoFilter" e "Dim aF() As Variant"
                    # sao a MESMA variavel, e o check contava as duas como
                    # nomes diferentes. Passou no GeralUtils e travou o projeto.
                    dims[d.lower()] += 1
                    dims_pos.setdefault(d.lower(), i)
                    locais.add(d.lower())
                    # Dim com o mesmo nome de um PARAMETRO e' o mesmo erro de
                    # compilacao, por outro caminho.
                    if d.lower() in params:
                        erros.append("L%d: 'Dim %s' com o mesmo nome de um "
                                     "PARAMETRO de %s - 'Declaracao duplicada "
                                     "no escopo atual' trava a compilacao"
                                     % (i, d, dentro))
            # Escrever num numero de arquivo que ainda nao foi aberto nao e'
            # detectado pelo compilador em todos os casos e quebra a macro na
            # primeira linha que executa. Aconteceu em 14/08 no GerarPDFs: um
            # "Print #nLog" foi parar 57 linhas ACIMA do "Open ... As #nLog" e a
            # macro nao rodava mais.
            # As outras formas de DECLARAR dentro do procedimento: Const local,
            # ReDim (que sob Option Explicit tambem declara) e a variavel do
            # For/For Each. Sem elas o check de "usada e nunca declarada"
            # acusaria codigo saudavel - e alarme falso ensina a ignorar o
            # aviso.
            for mloc in re.finditer(r'\b(?:Const|ReDim(?:\s+Preserve)?)\s+([A-Za-z_]\w*)',
                                    ln, re.I):
                locais.add(mloc.group(1).lower())
            mfor = RE_NOME_FOR.match(ln)
            if mfor:
                locais.add(mfor.group(1).lower())
            mo = re.search(r'\bOpen\b.*\bAs\s+#(\w+)', ln, re.I)
            if mo:
                abertos.add(mo.group(1))
            for mp in re.finditer(r'\b(?:Print|Write)\s+#(\w+)', ln, re.I):
                var = mp.group(1)
                if var not in abertos and not var.isdigit():
                    prints_cedo.append((i, var, ln.strip()[:56]))
        elif primeiro is not None and RE_DECL.match(ln):
            erros.append("L%d: declaracao orfa (fora de procedimento, depois do "
                         "1o Sub/Function): %s" % (i, ln.strip()[:56]))
        # 04/12/2026: TODOS os nomes do Dim, nao so' o primeiro. "Dim lo As
        # ListObject, cPC As Long, i As Long, sPC As String" escondia o sPC
        # (= Spc, palavra reservada) na 4a posicao, e o check so' via o "lo".
        for mr in _nomes_declarados(ln):
            if mr.group(1).lower() in RESERVADAS:
                erros.append("L%d: '%s' e' palavra reservada do VBA - nao pode ser "
                             "nome de variavel: %s"
                             % (i, mr.group(1), ln.strip()[:56]))
        mrf = RE_NOME_FOR.match(ln)
        if mrf and mrf.group(1).lower() in RESERVADAS:
            erros.append("L%d: contador de laco '%s' e' palavra reservada do VBA: %s"
                         % (i, mrf.group(1), ln.strip()[:56]))
        if re.search(r':\s*_\s*$', ln):
            erros.append("L%d: '): _' - continuacao apos separador" % i)
        # "Private" / "Public" / "Sub" soltos, seguidos so' de comentario ou de
        # nada. Foi o que uma insercao malfeita produziu em 14/08: o
        # "Private Sub GC_ColapsarEspacos" virou "Private ' Remove a linha..."
        # ao trocar apenas o "Sub ..." por um bloco de comentario. O modulo
        # inteiro parou de compilar, e o auditor passou batido porque so'
        # olhava declaracao ORFA, nao palavra-chave orfa.
        if re.match(r"^\s*(Private|Public|Friend|Static|Sub|Function)\s*('.*)?$", ln):
            erros.append("L%d: palavra-chave solta (nao compila): %s"
                         % (i, ln.strip()[:56]))
        # BARRA INVERTIDA no inicio da linha. Nao existe em VBA (o escape de
        # aspas e' "", nunca \") e derruba a compilacao do modulo INTEIRO com
        # "Erro de sintaxe", sem dizer o motivo. Aconteceu em 27/08 no
        # ExecutarSiam e no ImportarAssunto - um "\" que sobrou de uma edicao
        # ficou colado num separador de comentario ("\'====="), e o auditor
        # passou batido: a linha PARECE comentario. Os dois modulos ficaram
        # sem compilar por uma rodada inteira, e com eles o projeto todo.
        if re.match(r"^\s*\\", ln):
            erros.append("L%d: linha comeca com '\\' - nao existe em VBA e trava "
                         "a compilacao do modulo: %s" % (i, ln.strip()[:56]))
        # DUAS ASSINATURAS NA MESMA LINHA. Nao e' erro de quem escreve a mao:
        # e' erro de EDICAO AUTOMATIZADA - um replace(ancora, novo + ancora) em
        # que o "novo" ja' terminava com a propria ancora cola as duas.
        # Aconteceu em 03/09 no IA_Tag e no IA_PastaTeste, e o modulo INTEIRO
        # parou de compilar ("'Sub' ou 'Function' nao definida"), levando o
        # projeto todo com ele. O auditor passou batido porque a linha comeca
        # certa e ele so' olhava o comeco.
        if re.search(r"(?:As\s+\w+|\))\s*(?:Private|Public|Friend|Static)\s+(?:Function|Sub)\s+\w+", ln):
            erros.append("L%d: DUAS assinaturas na mesma linha - o modulo nao "
                         "compila: %s" % (i, ln.strip()[:70]))

        # Chr() com codigo > 255. O Chr do VBA cobre a faixa de UM BYTE; acima
        # dela ele levanta erro 5 ("Argumento ou chamada de procedimento
        # invalida") EM TEMPO DE EXECUCAO - nao na compilacao, entao nada
        # acusa antes de rodar. Custou o "Manual de importacao" da rodada de
        # 03/09: Chr(8212) (o travessao) derrubou o gerador na PRIMEIRA linha
        # de texto, e o Word nao saiu. Para caractere fora de um byte o certo
        # e' ChrW(), que e' a versao Unicode.
        for mc in re.finditer(r"(?<![A-Za-z])Chr\s*\(\s*(\d+)\s*\)", ln):
            if int(mc.group(1)) > 255:
                erros.append("L%d: Chr(%s) - o Chr do VBA vai so' ate' 255 e "
                             "acima disso levanta erro 5 em tempo de execucao; "
                             "use ChrW(%s): %s"
                             % (i, mc.group(1), mc.group(1), ln.strip()[:56]))
        # Const so' aceita EXPRESSAO CONSTANTE: literal, outra Const, operador.
        # Chamada de funcao - Chr(), String(), Len() - da "Expressao constante
        # obrigatoria" e trava o projeto inteiro. Aconteceu em 21/08 no
        # ExecutarSiam, escrevendo "Agd. autoriza" & Chr(231) & Chr(227) & "o"
        # para nao depender do encoding do arquivo. O jeito certo e' o mesmo que
        # o resto do projeto ja usa: o caractere ACENTUADO literal, com o .txt
        # em UTF-8 (Const GT_ABA_EXECUCOES As String = "Execucoes" com cedilha).
        # Dentro de Sub/Function o Chr() e' legitimo - la' e' atribuicao.
        mc = RE_CONST.match(logicas.get(i, ln))
        if mc:
            corpo = mc.group(1).split("'")[0]
            corpo = re.sub(r'"[^"]*"', '""', corpo)
            mf = re.search(r'\b([A-Za-z_]\w*)\s*\(', corpo)
            if mf:
                erros.append("L%d: Const com chamada de funcao '%s(' - VBA exige "
                             "expressao constante ('Expressao constante "
                             "obrigatoria'): %s" % (i, mf.group(1), ln.strip()[:56]))
        # Uso ANTES do Dim, dentro do mesmo procedimento. Em 17/08 um argumento
        # "bBloq" foi usado num ramo do CP_GitForaDoOneDrive que corre ANTES da
        # linha que o declara, mais abaixo na mesma funcao: "Variable not
        # defined" - erro de COMPILACAO, que trava o projeto inteiro e impede
        # ate' o AtualizarModulos de rodar para consertar. Registrar o uso aqui;
        # a conferencia sai no End Sub/Function, quando ja se sabe onde cada Dim
        # ficou.
        if dentro:
            sem_str = re.sub(r'"[^"]*"', '""', ln)
            sem_str = sem_str.split("'")[0]          # comentario no fim da linha
            # ARGUMENTO NOMEADO nao e' uso de variavel: em
            # "CB_Executar bMostrarMsg:=False" o bMostrarMsg e' o PARAMETRO de
            # quem se chama, nao uma variavel daqui. Sem isto o check novo
            # acusava o CorrigirBotoes em duas linhas saudaveis.
            sem_str = re.sub(r'\b\w+\s*:=', ' ', sem_str)
            # "(?<![.\w])" descarta acesso a campo: em "tc.bAchou" o que existe
            # e' o campo bAchou do tipo, nao a variavel bAchou do procedimento.
            for w in re.findall(r'(?<![.\w])[A-Za-z_]\w*', sem_str):
                usos.setdefault(w.lower(), i)
                # A GRAFIA ORIGINAL, que o check humgaro precisa: "usos" e'
                # todo minusculo (VBA nao distingue maiusculas) e nenhum nome
                # casaria "<minusculas><Maiuscula>" depois do lower().
                usos_cap.setdefault(w.lower(), w)

    if abre != fecha:
        erros.append("desbalanceado: %d Sub/Function x %d End" % (abre, fecha))

    # ── A Const de VERSAO tem de bater com a data+hora do NOME do arquivo ────
    #
    # 26/10/2026, defeito MEU, achado ao diagnosticar outro. As tres versoes do
    # GerarCotas daquele dia (15.14.44, 15.38.51, 15.49.32) sairam com
    # GC_VERSAO = "23.10.2026 - 13.50.35" - eu nao atualizei a Const. O log da
    # rodada, cuja PRIMEIRA LINHA existe para responder "o pull pegou?",
    # anunciou tres dias de codigo a menos do que rodou:
    #
    #   MACRO: GerarCotas | ABA: C.Vegetal
    #   Versao: 23.10.2026 - 13.50.35    <- o arquivo era o de 26/10 15.49.32
    #
    # E foi preciso provar por OUTRA evidencia (a linha `lim_renda=[Nao]`, que
    # so' existe no codigo de 26/10) que a versao instalada era a nova. O
    # CLAUDE.md manda "atualizar a Const sempre que o arquivo mudar" desde
    # 14/08, e regra que depende de alguem lembrar nao e' regra.
    #
    # 🚩 ESTREITO: so' acusa o modulo que JA' TEM a Const. Medido nos 18
    #    modulos atuais: 5 a tem (AtualizarModulos, ConfigurarPC,
    #    GerarComunicado, GerarCotas, GerarPDFs) e 13 nao - e exigi-la dos 13
    #    seria o alarme falso que ensina a ignorar o alarme. O nome da Const
    #    varia por modulo (GC_VERSAO, AM_VERSAO, CP_VERSAO...), entao o padrao
    #    e' pelo SUFIXO, nunca por uma lista de nomes (regra de 19/10: lista
    #    chumbada e' leitura por posicao em outra forma).
    #
    # 🚩 E SO' QUANDO A CONST ESTA' NO MESMO FORMATO DO NOME - a primeira
    #    versao deste check cobrava o formato novo de quem usa convencao PROPRIA
    #    e acusou QUATRO modulos saudaveis: IA_VERSAO = "2026-09-03j",
    #    GM_VERSAO = "2026-09-03a", IA_VERSAO = "2026-09-30F" (formato
    #    AAAA-MM-DD<letra>) e GD_VERSAO = "v18" (o "vN", que o CLAUDE.md aceita
    #    como legado). O eixo e' a Const ENVELHECER, nunca "a Const usa outra
    #    convencao" - e a doutrina estava escrita neste proprio arquivo, tres
    #    checks acima: "errar para o lado de nao acusar, que e' o lado barato".
    #
    # So' vale para arquivo cujo NOME segue o padrao data+hora do projeto; o
    # legado "vN" fica de fora, por nao haver com o que comparar.
    RE_DTHORA = re.compile(r'^\d{2}\.\d{2}\.\d{4} - \d{2}\.\d{2}\.\d{2}$')
    m_nome = re.match(r'^.+ - (\d{2}\.\d{2}\.\d{4} - \d{2}\.\d{2}\.\d{2})\.txt$',
                      os.path.basename(caminho))
    if m_nome:
        for i, ln in enumerate(linhas, 1):
            m_c = re.match(r'^\s*(?:Private|Public|Global)?\s*Const\s+(\w*VERSAO)'
                           r'\s+As\s+String\s*=\s*"([^"]*)"', ln, re.I)
            if m_c and RE_DTHORA.match(m_c.group(2).strip()) \
                    and m_c.group(2).strip() != m_nome.group(1):
                erros.append(
                    "L%d: a Const %s diz \"%s\" e o NOME do arquivo diz \"%s\" - "
                    "a primeira linha do log existe para responder 'o pull "
                    "pegou?' e com a Const velha ela anuncia outra versao "
                    "(defeito de 26/10/2026, GC_VERSAO)"
                    % (i, m_c.group(1), m_c.group(2).strip(), m_nome.group(1)))
                break

    # ── Nome de modulo (Const/variavel) igual ao de um procedimento ──
    # VBA nao distingue maiusculas: `Private Const MV_TABELA` e `Function
    # MV_Tabela()` no mesmo modulo sao "declaracao duplicada" e o PROJETO
    # inteiro para de compilar (08/12/2026, Movimentacoes - o Atualizar modulos
    # deu erro de depuracao).
    _procs_low = {n.lower() for n in procs}
    for _n in sorted(nomes_de_modulo(caminho) & _procs_low):
        erros.append("nome '%s' declarado no modulo (Const/variavel) E como procedimento - VBA nao distingue maiusculas: nao compila" % _n)
    return erros, abre


# ── Check CRUZADO: procedimento chamado e definido em lugar nenhum ──────────
#
# 09/09/2026. GerarDiagnostico chamava GD_Norm nas linhas 683 e 703 e GD_Norm
# nao existe em modulo nenhum do projeto. "Sub ou Function nao definida" e' erro
# de COMPILACAO: derruba o PROJETO INTEIRO, e com ele o AtualizarModulos, que e'
# quem traria a correcao - so' se sai editando a mao no VBE ou pelo ReinstalarM3.
# Nenhum dos checks por arquivo pegava, porque nenhum deles ve os outros modulos.
#
# ESTREITO de proposito, para nao virar alarme falso:
#   - so' identificadores no formato <2-3 MAIUSCULAS>_<resto>, que e' a
#     convencao de prefixo deste projeto (GU_, GD_, GT_, UP_, EX_, IA_, GM_...);
#   - strings sao apagadas ANTES do comentario. Invertendo a ordem, o apostrofo
#     de "ja' foi renumerada" DENTRO de uma string corta a linha ali e o resto
#     dela vira codigo: foi assim que TB_MODULOS, TB_FASES e ID_SISTEMA
#     apareceram como "chamada" numa primeira versao deste check;
#   - TB_* e ID_* ficam de fora: sao nomes de tabela e de coluna, e vivem em
#     texto de mensagem, nao em chamada;
#   - o "definido" e' generoso (procedimentos, Const, Dim, parametros, campos de
#     Type, membros de Enum) e vale para o PROJETO todo - errar para o lado de
#     nao acusar, que e' o lado barato.
RE_ATRIB = re.compile(r'^\s*Attribute\s', re.I)
RE_DEFIN = re.compile(r'\b(?:Dim|Const|Static|Public|Private|Global|Type|Enum|'
                      r'ByVal|ByRef)\s+(\w+)', re.I)
RE_CAMPO = re.compile(r'(\w+)\s+As\s+\w', re.I)
RE_CHAMA = re.compile(r'(?<![.\w])((?!TB_|ID_)[A-Z]{2,3}_[A-Za-z0-9_]+)')


def _sem_texto(ln):
    """Linha sem string literal e sem comentario - nesta ordem."""
    s = re.sub(r'"[^"]*"', '""', ln)
    return s.split("'")[0]


# ── Guarda e uso do MESMO identificador na MESMA condicao ────────────────────
# O "And"/"Or" do VBA NAO sao curto-circuito: os dois lados sao avaliados
# sempre. Entao
#
#     If colX > 0 And ws.Cells(r, colX).Value <> "" Then
#
# com colX = 0 vira ws.Cells(r, 0) e levanta 1004 ("Erro de definicao de
# aplicativo ou de definicao de objeto") - a guarda nao guarda nada. Derrubou
# o GerarPDFs em lote em 15/09, e o defeito foi ACESO por um conserto anterior
# que fez o ramo de cima deixar de ser tomado. E' a familia do IIf logo acima.
#
# O jeito certo e' a guarda no SEU PROPRIO If (e' o que o GM_ConferirNosModelos
# do M5 faz com os dois "Is Nothing").
#
# ESTREITO de proposito: so' quando o MESMO identificador da guarda aparece,
# do outro lado do And/Or, INDEXANDO alguma coisa - Cells(...) ou <algo>(ident).
# "colCh > 0 And colCh <= nID" (comparacao) e "cCls > 0 And CStr(vT(1)) <> """
# (outra variavel) ficam de fora, que e' o que separa este check do alarme
# falso em toda linha com And.
RE_GUARDA = re.compile(
    r'\b([A-Za-z_]\w*)\s*(?:>\s*0|<>\s*0)\s+(And)\b'
    r'|\b([A-Za-z_]\w*)\s*(?:=\s*0|<\s*1)\s+(Or)\b', re.I)


def _guarda_e_uso(buf, ini_st, erros):
    s = _sem_texto(buf)
    for m in RE_GUARDA.finditer(s):
        ident = m.group(1) or m.group(3)
        conect = (m.group(2) or m.group(4)).upper()
        # 🚩 SO' A CONDICAO, nunca o corpo. Num If de uma linha
        #     If cCls > 0 And CStr(vT(1)) <> "" Then ws.Cells(r, cCls).Value = x
        # o Cells(r, cCls) do CORPO so' roda com a guarda verdadeira - esta'
        # certo. Lendo alem do "Then", o check acusava 10 linhas sadias em 5
        # modulos (medido em 15/09) e viraria o alarme falso de sempre.
        resto = re.split(r'\bThen\b', s[m.end():], 1, flags=re.I)[0]
        usos = re.findall(r'Cells\s*\([^()]*\b%s\b' % re.escape(ident), resto, re.I)
        usos += re.findall(r'\w+\s*\(\s*%s\s*[,)]' % re.escape(ident), resto, re.I)
        if usos:
            erros.append(
                "L%d: '%s' e' guardado e USADO na mesma condicao, ligados por "
                "%s - o %s do VBA nao e' curto-circuito e avalia os dois lados "
                "sempre. Com %s = 0 isto vira %s e levanta 1004 em tempo de "
                "execucao. Ponha a guarda no proprio If."
                % (ini_st, ident, conect, conect, ident, usos[0].strip()))


def cruzado(alvos):
    definidos = set()
    corpos = {}
    for f in alvos:
        t = io.open(f, encoding='utf-8', errors='replace').read()
        corpos[f] = t
        for ln in t.split('\n'):
            for m in RE_PROC.finditer(ln):
                definidos.add(m.group(2).lower())
            for m in RE_DEFIN.finditer(ln):
                definidos.add(m.group(1).lower())
            for m in RE_CAMPO.finditer(ln):
                definidos.add(m.group(1).lower())
    achados = []
    for f in alvos:
        for i, ln in enumerate(corpos[f].split('\n'), 1):
            if RE_ATRIB.match(ln):
                continue
            for m in RE_CHAMA.finditer(_sem_texto(ln)):
                if m.group(1).lower() not in definidos:
                    achados.append((os.path.basename(f), i, m.group(1)))
    return achados


def main():
    alvos = sys.argv[1:]
    if not alvos:
        # Recencia pela DATA DO NOME, nunca pelo mtime. Qualquer git checkout /
        # git pull reescreve o mtime de arquivo antigo e o auditor passava a
        # conferir a versao VELHA, dando "0 problemas" sem nunca ter lido o
        # arquivo novo. E o mesmo criterio do AtualizarModulos, que tambem
        # escolhe pelo nome.
        # 🚩 A varredura e' do DIRETORIO DO PROPRIO SCRIPT, nunca do cwd.
        # Rodado da raiz do repo (que e' de onde se roda tudo), o glob "*.txt"
        # nao achava nada e a saida era "TOTAL DE PROBLEMAS: 0 em 0 arquivo(s)"
        # - indistinguivel de "auditei tudo e esta' limpo". Check que nao roda
        # e cala tem a mesma cara de check que passou.
        pasta = os.path.dirname(os.path.abspath(__file__))
        recentes = {}
        for f in glob.glob(os.path.join(pasta, "*.txt")):
            nome = os.path.basename(f)
            m = re.search(r' - (\d{2})\.(\d{2})\.(\d{4}) - (\d{2})\.(\d{2})\.(\d{2})',
                          nome)
            base = re.split(r' - \d{2}\.\d{2}\.\d{4}', nome)[0]
            if base == nome:
                continue
            if m:
                d, mth, a, h, mi, s = m.groups()
                chave = (a, mth, d, h, mi, s)
            else:
                chave = ("0000", "00", "00", "00", "00", "00")
            if base not in recentes or chave > recentes[base][0]:
                recentes[base] = (chave, f)
        alvos = sorted(v[1] for v in recentes.values())

    # Pre-passe: os nomes de nivel de MODULO de todos os arquivos auditados.
    # O check "usada e nunca declarada" precisa deles, porque um modulo usa
    # legitimamente o Public do outro. Auditando UM arquivo so', a base sai
    # so' dele - e o check erra para o lado de nao acusar, que e' o barato.
    # 🚩 SO' O QUE E' VISIVEL DE FORA. Ate 08/10/2026 isto era a uniao de TUDO
    # de TODOS - inclusive Private e campo de Type -, e um nome declarado em
    # qualquer modulo autorizava o mesmo nome em todos os outros. O auditor
    # passou um `sAba` que travou o projeto em producao.
    globais = set()
    for f in alvos:
        globais |= nomes_de_modulo(f, so_publicos=True)

    total = 0
    for f in alvos:
        # O proprio modulo entra INTEIRO (Private de casa e' visivel em casa,
        # e campo de Type tambem - ali ele e' do arquivo).
        erros, n = auditar(f, globais | nomes_de_modulo(f))
        total += len(erros)
        marca = "OK  " if not erros else "RUIM"
        print("%s %-52s %3d procedimento(s)" % (marca, os.path.basename(f)[:52], n))
        for e in erros:
            print("       %s" % e)

    # O check cruzado so' vale com o conjunto todo na mao: rodado sobre UM
    # arquivo, ele acusaria toda chamada a Public de outro modulo. Auditar um
    # arquivo so' e' legitimo (e' o uso rapido), entao ali ele nao roda - e diz
    # que nao rodou, senao "nada acusado" se confunde com "conferido".
    if len(alvos) < 5:
        print()
        print("(check cruzado de procedimento indefinido NAO rodou - ele exige "
              "todos os modulos; rode sem argumento)")
    else:
        for nome, lin, proc in cruzado(alvos):
            total += 1
            print("RUIM %-52s L%d: chama %s e ele nao esta definido em modulo "
                  "nenhum - o projeto INTEIRO nao compila"
                  % (nome[:52], lin, proc))

    print()
    print("TOTAL DE PROBLEMAS: %d em %d arquivo(s)" % (total, len(alvos)))
    # Zero arquivo NAO e' "esta' tudo certo" - e' "nao conferi nada".
    if not alvos:
        print("ERRO: nenhum arquivo auditado - nada foi conferido.")
        return 2
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
