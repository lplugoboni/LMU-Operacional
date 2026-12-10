#!/usr/bin/env python3
"""Confere os arquivos pendentes de "Importação de dados/" contra os esqueletos
atuais (Esqueleto - Controle Operacional.txt / Esqueleto - Base de dados.txt).

Uso:  python3 -I _validar_importacao.py [arquivo ...]
Sem argumento, confere todos os pendentes. Sai com 1 se achar problema.

Confere: ACAO conhecida, ARQUIVO Controle/Base, tabela e colunas existentes no
arquivo certo (pelo nome do cabeçalho, sem acento e sem maiúsculas), aba do
endereço existente, e NOVA_LINHA/CONSULTA bem formados. Não confere se a CHAVE
existe na tabela - o esqueleto não leva valores (LGPD); isso a macro diz.
"""
import os
import re
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
PASTA = os.path.join(RAIZ, "Importação de dados")
ACOES = {"TEXTO", "NUMERO", "DATA", "FORMULA", "FORMATO", "LIMPAR", "NOVA_LINHA", "CONSULTA", "CRIAR_TABELA", "RESTAURAR", "NOVA_COLUNA", "NORMALIZAR_CASO", "EXCLUIR_COLUNAS", "NOMES", "VALIDACAO", "AJUDA",
         "RENOMEAR", "EXCLUIR_TABELA", "EXCLUIR_CONSULTA", "CARREGAR_CONSULTA", "COR", "COR_SE", "NOVA_ABA", "SINCRONIZAR_MODELO", "EXCLUIR_MODELO"}


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s).strip().lower()


def ler_esqueleto(nome):
    caminho = os.path.join(AQUI, nome)
    abas, tabelas, consultas = set(), {}, set()
    if not os.path.exists(caminho):
        return None
    atual = None
    for ln in open(caminho, encoding="utf-8-sig"):
        m = re.match(r"### ABA: (.+?) \|", ln)
        if m:
            abas.add(norm(m.group(1)))
            continue
        m = re.match(r"\s+TABELA (\S+) ref=", ln)
        if m:
            atual = norm(m.group(1))
            tabelas[atual] = set()
            # esqueleto de referencia: os cabecalhos vem na propria linha da tabela
            m2 = re.search(r"\d+ linhas: (.*)$", ln)
            if m2:
                tabelas[atual] |= {norm(x) for x in m2.group(1).split(" | ") if x.strip(" |")}
            continue
        m = re.match(r"\s{4}[A-Z]{1,3} (.+?) \| preenchidas", ln)
        if m and atual:
            tabelas[atual].add(norm(m.group(1)))
            continue
        m = re.match(r"\s+CONSULTA (.+)$", ln)
        if m:
            consultas.add(norm(m.group(1)))
    return {"abas": abas, "tabelas": tabelas, "consultas": consultas}


def ler_modelo(rel):
    """abas (e tabelas) de um arquivo da pasta Modelos/ do repositorio"""
    caminho = os.path.join(RAIZ, "Modelos", *rel.replace("\\", "/").split("/"))
    if not os.path.exists(caminho):
        return None
    try:
        import openpyxl
        wb = openpyxl.load_workbook(caminho)
    except Exception:
        return {"abas": set(), "tabelas": {}, "consultas": set(), "_ilegivel": True}
    tabs = {}
    for ws in wb.worksheets:
        for t in ws.tables.values():
            tabs[norm(t.name)] = set()
    return {"abas": {norm(x) for x in wb.sheetnames}, "tabelas": tabs, "consultas": set()}


def conferir(arq, esq):
    erros = []
    for n, ln in enumerate(open(arq, encoding="utf-8-sig"), 1):
        ln = ln.rstrip("\r\n")
        if not ln.strip() or ln.lstrip().startswith("#") or norm(ln[:4]) == "acao":
            continue
        c = (ln.split("\t") + [""] * 6)[:6]
        acao, qual, alvo = c[0].strip().upper(), norm(c[1]), c[2].strip()
        if acao not in ACOES:
            erros.append(f"L{n}: ACAO desconhecida '{c[0]}'")
            continue
        if acao == "EXCLUIR_MODELO":
            if not qual.startswith("modelo:"):
                erros.append(f"L{n}: EXCLUIR_MODELO usa ARQUIVO = Modelo:<caminho>")
            continue
        if qual.startswith("modelo:"):
            # ARQUIVO = Modelo:<caminho dentro de Modelos/> - confere contra o proprio arquivo
            if qual not in esq:
                esq[qual] = ler_modelo(c[1].split(":", 1)[1].strip())
            if esq[qual] is None:
                erros.append(f"L{n}: modelo não encontrado em Modelos/: '{c[1].split(':', 1)[1].strip()}'")
                continue
        elif qual not in ("controle", "base", "financeiro"):
            erros.append(f"L{n}: ARQUIVO deve ser Controle, Base, Financeiro ou Modelo:<caminho> (veio '{c[1]}')")
            continue
        if qual == "financeiro" and esq.get(qual) is None:
            continue   # Controle - Financeiro: ainda sem esqueleto proprio (so' o formato e' conferido)
        e = esq.get(qual)
        if e is None:
            erros.append(f"L{n}: sem esqueleto do arquivo '{qual}' para conferir")
            continue
        # 10/12/2026: estrutura - o validador SIMULA o efeito para as linhas seguintes
        if acao == "RENOMEAR":
            tipo, _, velho = alvo.partition(":")
            tipo = tipo.strip().upper()
            if tipo not in ("ABA", "TABELA", "COLUNA") or not velho.strip() or not c[3].strip():
                erros.append(f"L{n}: RENOMEAR usa ALVO ABA:<nome>, TABELA:<nome> ou COLUNA:<tabela>[<coluna>] e VALOR = nome novo")
            elif tipo == "COLUNA":
                m3 = re.match(r"^(.+?)\[(.+)\]$", velho.strip())
                if not m3:
                    erros.append(f"L{n}: RENOMEAR COLUNA usa COLUNA:Tabela[Coluna]")
                elif norm(m3.group(1)) not in e["tabelas"]:
                    erros.append(f"L{n}: tabela '{m3.group(1)}' não existe no {qual}")
                else:
                    cols = e["tabelas"][norm(m3.group(1))]
                    if norm(m3.group(2)) in cols:
                        cols.discard(norm(m3.group(2)))
                        cols.add(norm(c[3]))
                    elif norm(c[3]) not in cols:
                        erros.append(f"L{n}: coluna '{m3.group(2)}' não existe em {m3.group(1)}")
            elif tipo == "ABA":
                if norm(velho) in e["abas"]:
                    e["abas"].discard(norm(velho))
                    e["abas"].add(norm(c[3]))
                elif norm(c[3]) not in e["abas"]:
                    erros.append(f"L{n}: aba '{velho}' não existe no {qual}")
            else:
                if norm(velho) in e["tabelas"]:
                    e["tabelas"][norm(c[3])] = e["tabelas"].pop(norm(velho))
                elif norm(c[3]) not in e["tabelas"]:
                    erros.append(f"L{n}: tabela '{velho}' não existe no {qual}")
            continue
        if acao == "SINCRONIZAR_MODELO":
            if not qual.startswith("modelo:"):
                erros.append(f"L{n}: SINCRONIZAR_MODELO usa ARQUIVO = Modelo:<origem> e ALVO = <destino>")
            elif not os.path.isdir(os.path.dirname(os.path.join(RAIZ, "Modelos", *alvo.replace("\\", "/").split("/")))):
                erros.append(f"L{n}: a pasta do destino não existe em Modelos/: '{alvo}'")
            else:
                import copy
                esq["modelo:" + norm(alvo)] = copy.deepcopy(e)
            continue
        if acao == "NOVA_ABA":
            e["abas"].add(norm(alvo))
            continue
        if acao == "EXCLUIR_TABELA":
            if not re.match(r"^<=\d+$", c[4].strip()):
                erros.append(f"L{n}: EXCLUIR_TABELA exige ESPERADO <=N (máximo de linhas com dado)")
            e["tabelas"].pop(norm(alvo), None)
            continue
        if acao == "EXCLUIR_CONSULTA":
            e["tabelas"].pop(norm(alvo), None)
            e["consultas"].discard(norm(alvo))
            continue
        if acao == "CARREGAR_CONSULTA":
            nome = norm(c[3])
            if "!" not in alvo:
                erros.append(f"L{n}: CARREGAR_CONSULTA usa ALVO Aba!Celula e VALOR = consulta")
            elif norm(alvo.split("!")[0].strip("'")) not in e["abas"]:
                erros.append(f"L{n}: aba '{alvo.split('!')[0]}' não existe no {qual}")
            elif nome not in e["consultas"]:
                erros.append(f"L{n}: a consulta '{c[3]}' não foi criada antes (CONSULTA)")
            else:
                e["tabelas"][nome] = set(e.get("colunas_consulta", {}).get(nome, set()))
            continue
        if acao == "CRIAR_TABELA":
            partes = c[3].split("|")
            if "!" not in alvo or len(partes) < 2:
                erros.append(f"L{n}: CRIAR_TABELA precisa de ALVO Aba!Celula e VALOR Nome|Cab1|Cab2...")
            elif norm(alvo.split("!")[0].strip("'")) not in e["abas"]:
                erros.append(f"L{n}: aba '{alvo.split('!')[0]}' não existe no {qual}")
            else:
                e["tabelas"][norm(partes[0])] = {norm(x) for x in partes[1:]}
            continue
        if acao == "EXCLUIR_COLUNAS":
            if "!" not in alvo or "=" not in c[4]:
                erros.append(f"L{n}: EXCLUIR_COLUNAS usa ALVO Aba!S:Y e ESPERADO Celula=texto")
            elif norm(alvo.split("!")[0].strip("'")) not in e["abas"]:
                erros.append(f"L{n}: aba '{alvo.split('!')[0]}' não existe no {qual}")
            continue
        if acao == "NOMES":
            if "[*]." not in alvo or "=" not in c[3]:
                erros.append(f"L{n}: NOMES usa ALVO Tabela[*].Coluna e VALOR Curto=Completo;...")
            continue
        if acao == "NORMALIZAR_CASO":
            if "[*]." not in alvo:
                erros.append(f"L{n}: NORMALIZAR_CASO usa Tabela[*].Coluna")
            continue
        if acao == "NOVA_COLUNA":
            if not c[3].strip():
                erros.append(f"L{n}: NOVA_COLUNA precisa do cabeçalho no VALOR")
            elif norm(alvo) in e["tabelas"]:
                e["tabelas"][norm(alvo)].add(norm(c[3]))
            continue
        if acao == "CONSULTA":
            # as colunas de saida: a lista do ULTIMO Table.ReorderColumns da formula M
            e["consultas"].add(norm(alvo))
            m_ = c[3].replace("\\n", " ")
            k_ = m_.rfind("Table.ReorderColumns(")
            if k_ >= 0:
                listas = re.findall(r"\{([^{}]*)\}", m_[k_:])
                if listas:
                    melhor = max(listas, key=lambda x: x.count('"'))
                    e.setdefault("colunas_consulta", {})[norm(alvo)] = {norm(x) for x in re.findall(r'"([^"]+)"', melhor)}
            continue
        m = re.match(r"^(.+?)\[(.+?)\](?:\.(.+))?$", alvo)
        if not m:
            if "!" not in alvo:
                erros.append(f"L{n}: ALVO ilegível '{alvo}'")
            elif norm(alvo.split("!")[0].strip("'")) not in e["abas"]:
                erros.append(f"L{n}: aba '{alvo.split('!')[0]}' não existe no {qual}")
            continue
        tab, dentro, col = norm(m.group(1)), m.group(2), m.group(3)
        if tab not in e["tabelas"]:
            erros.append(f"L{n}: tabela '{m.group(1)}' não existe no {qual}")
            continue
        cols = e["tabelas"][tab]
        if dentro.strip() != "*":
            if "=" not in dentro:
                erros.append(f"L{n}: chave sem '=' em '{alvo}'")
            elif norm(dentro.split("=")[0]) not in cols:
                erros.append(f"L{n}: coluna-chave '{dentro.split('=')[0]}' não existe em {m.group(1)}")
        if acao in ("NOVA_LINHA", "RESTAURAR"):
            if col:
                erros.append(f"L{n}: {acao} não leva .Coluna")
            if acao == "RESTAURAR":
                if qual != "base":
                    erros.append(f"L{n}: RESTAURAR só na Base")
                esp = c[4].strip()
                if esp and ("=" not in esp or norm(esp.split("=")[0]) not in cols):
                    erros.append(f"L{n}: ESPERADO do RESTAURAR é Coluna=valor, com coluna da tabela")
        else:
            if not col:
                erros.append(f"L{n}: falta .Coluna no ALVO")
            elif norm(col) not in cols:
                erros.append(f"L{n}: coluna '{col}' não existe em {m.group(1)}")
    return erros


def main():
    esq = {"controle": ler_esqueleto("Esqueleto - Controle Operacional.txt"),
           "base": ler_esqueleto("Esqueleto - Base de dados.txt"),
           "financeiro": ler_esqueleto("Esqueleto - Controle Financeiro.txt")}
    arqs = sys.argv[1:] or sorted(
        os.path.join(PASTA, f) for f in os.listdir(PASTA)
        if f.endswith(".txt") and not f.startswith("_"))
    total = 0
    for a in arqs:
        erros = conferir(a, esq)
        total += len(erros)
        print(("OK   " if not erros else "RUIM ") + os.path.basename(a))
        for e in erros:
            print("     " + e)
    print(f"\n{total} problema(s) em {len(arqs)} arquivo(s)")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
