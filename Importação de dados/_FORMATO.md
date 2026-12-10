# Importação de dados — formato dos arquivos (v1, 04/12/2026)

Arquivos que o chat gera para a macro **Importar dados** (painel `O_Painel`, bloco
`Computador [M4]`, módulo `ImportacaoDeDados`). Cada item "Importação" da tabela de
pendências do chat vira um arquivo aqui. A macro faz `git pull`, executa, anexa o
resultado de cada linha ao fim do próprio arquivo e o move para `Processados/`.

- Só roda `*.txt` que **não** comece com `_`.
- Ordem de execução = ordem do nome; o nome começa por `aaaa.mm.dd - hh.mm.ss`.
- UTF-8, uma instrução por linha, campos separados por **TAB**, `#` = comentário.
- Antes de entregar, o chat confere o arquivo com `Layouts/Excel/_validar_importacao.py`
  contra os esqueletos atuais (`Esqueleto - Controle Operacional.txt` e `Esqueleto - Base de dados.txt`).

## Colunas

```
ACAO	ARQUIVO	ALVO	VALOR	ESPERADO	NOTA
```

| Coluna | O que é |
|---|---|
| `ACAO` | `TEXTO`, `NUMERO`, `DATA`, `FORMULA`, `FORMATO`, `LIMPAR`, `NOVA_LINHA`, `CONSULTA`, `CRIAR_TABELA`, `RESTAURAR`, `NOVA_COLUNA`, `NORMALIZAR_CASO`, `EXCLUIR_COLUNAS`, `NOMES`, `VALIDACAO`, `AJUDA`, `RENOMEAR`, `EXCLUIR_TABELA`, `EXCLUIR_CONSULTA`, `CARREGAR_CONSULTA`, `COR`, `COR_SE`, `NOVA_ABA`, `SINCRONIZAR_MODELO`, `EXCLUIR_MODELO` |
| `ARQUIVO` | `Controle` (o Controle - Operacional), `Base` (a Base de dados), `Financeiro` (o Controle - Financeiro.xlsm do Setor estratégico) ou `Modelo:<caminho dentro de Modelos/>` (ex.: `Modelo:Pasta modelo - completo/Ficha de atendimento.xlsx`) |
| `ALVO` | ver abaixo |
| `VALOR` | o que escrever |
| `ESPERADO` | pré-condição: não conferindo, a linha é **pulada** e nomeada |
| `NOTA` | texto livre |

## ALVO

| Forma | Exemplo | Quando |
|---|---|---|
| **tabela + chave + coluna** (preferido) | `TB_Legenda[Cód. de legenda=PA4].Siglas/Cor` | a célula da linha cuja chave casa |
| coluna inteira da tabela | `TO_Comercial[*].Status Followup` | fórmula ou formato da coluna toda |
| endereço | `O_Painel!C14` | aba sem tabela |
| `NOVA_LINHA` | `TB_Legenda[Cód. de legenda=PA4]` | escreve a chave na 1ª linha vazia da tabela; chave que já existe é pulada |
| `CRIAR_TABELA` | ALVO `O_Admin.!J5`, VALOR `TB_X|Cab1|Cab2` | cria a tabela com os cabeçalhos e 1 linha vazia; área tem de estar vazia; tabela que já existe é pulada |
| `RESTAURAR` | ALVO `TB_Comercial[Cód. do caso=C0000569]` (só Base), VALOR `dd/mm/aaaa hh:mm` ou vazio, ESPERADO `Coluna=valor` | devolve a linha ao estado do backup da Base (`Setor de controladoria\Arquivos de automações\Backups`) mais recente ANTERIOR ao VALOR: todas as colunas não calculadas; coluna que o backup não tem (ex.: `ID do lançamento`) é limpa. ESPERADO = como a linha tem de estar AGORA (senão pula); backup que já tem esse valor é recusado. Log só com nomes de coluna, nunca valores |
| `NOVA_COLUNA` | ALVO `TB_Filtros`, VALOR `Regra` | acrescenta a coluna no fim da tabela; coluna que já existe é pulada |
| `NOMES` | ALVO `TB_Comercial[*].Registrador(a)`, VALOR `Luiz=Luiz Lugoboni;Thalia=Thalia Lopes` | troca o nome curto (ou o completo com outra grafia) pelo completo numa coluna inteira; fórmula não é tocada; o log diz quantos trocou e os nomes fora do mapa |
| `VALIDACAO` | ALVO `O_Cadastro!F10` ou `TO_Comercial[*].Atendente atual`, VALOR `a;b;c` ou `NENHUMA` | troca a lista da validação de dados (NENHUMA = tira) |
| `AJUDA` | ALVO como o VALIDACAO, VALOR `Título\|Texto` | mensagem que aparece ao clicar na célula (mantém a lista da validação, se houver) |
| `NORMALIZAR_CASO` | ALVO `TB_Histórico[*].Código do caso` | troca código de caso antigo (`CS11`, `C11`) pelo atual (`C0000011`); só texto nesse formato; log só com contagens |
| `EXCLUIR_COLUNAS` | ALVO `O_Cadastro!S:Y`, ESPERADO `S6=Histórico` | apaga as colunas (e os botões inteiros dentro delas); sem o ESPERADO conferindo, nada é apagado |
| `RENOMEAR` | ALVO `ABA:F_Pagamentos`, `TABELA:TF_X` ou `COLUNA:TB_X[Observações]`, VALOR = nome novo | já renomeado (o velho não existe e o novo existe) é pulo; coluna: só o cabeçalho muda |
| `NOVA_ABA` | ALVO = nome da aba | aba nova no fim do arquivo; já existe = pulo |
| `SINCRONIZAR_MODELO` | ARQUIVO `Modelo:<origem>`, ALVO `<destino dentro de Modelos/>` | copia o arquivo inteiro por cima do destino; destino que não existe é criado (a ficha e o checklist são os mesmos nas duas pastas modelo; a referência é a pasta completa - decisão 10/12) |
| `EXCLUIR_MODELO` | ARQUIVO `Modelo:<caminho>`, ALVO `-` | apaga o arquivo da pasta Modelos (não existe = pulo; o git guarda a versão anterior) |
| `EXCLUIR_TABELA` | ALVO `TF_Contratos`, ESPERADO **obrigatório** `<=5` | apaga a tabela inteira; com mais linhas preenchidas que N, nada é apagado |
| `EXCLUIR_CONSULTA` | ALVO `QR_Pagamentos` | apaga a consulta, a tabela onde ela estava carregada e a conexão |
| `CARREGAR_CONSULTA` | ALVO `F_Recebimentos!A5`, VALOR `QR_Recebimentos` | o "Carregar para > Tabela" dos cliques: tabela com o nome da consulta, atualizada na hora |
| `COR` | ALVO como o VALIDACAO, VALOR `fundo=214,220,228` e/ou `fonte=128,0,32` (separados por `;`) | cor fixa |
| `COR_SE` | VALOR `Vencido;Pendente\|fonte=128,0,32` (contém o texto) ou `>0\|fonte=128,0,32` | formatação condicional; a anterior do intervalo é apagada |
| `CONSULTA` | `QB_Comercial` (ARQUIVO = Controle) | troca a fórmula M; consulta inexistente é criada só como conexão. No VALOR, `\n` = quebra de linha |

A coluna e a chave são achadas pelo **nome do cabeçalho** (sem acento e sem
maiúsculas), nunca pela letra — mover coluna não quebra o arquivo.

## ACAO

| Ação | Faz |
|---|---|
| `TEXTO` | escreve texto; o que o Excel converteria sozinho (número, data, código com zero) vai com apóstrofo; relê e confere |
| `NUMERO` | `2054,10` (vírgula decimal) |
| `DATA` | `dd/mm/aaaa` ou `dd/mm/aaaa hh:mm` |
| `FORMULA` | `FormulaLocal` em português, na 1ª célula; numa faixa as referências relativas se ajustam; fórmula que devolve erro é falha nomeada |
| `FORMATO` | só o formato de exibição (código em inglês: `dd/mm/yyyy`) |
| `LIMPAR` | apaga o conteúdo |

🚩 **Coluna calculada recebe FÓRMULA, nunca o valor.**

## ESPERADO

| Valor | Exige |
|---|---|
| (em branco) | nada |
| `(vazio)` | a célula está vazia |
| `=...` | a fórmula atual é esta |
| outro texto | o valor atual é este (sem acento e sem maiúsculas) |

## Modelos (ARQUIVO = Modelo:...)

Altera os arquivos-modelo do repositório (ficha de atendimento, checklist...): um aberto
por vez (dois modelos podem ter o mesmo nome de arquivo), salvo e fechado; no fim a pasta
`Modelos` é commitada (`[modelos]`) e a **equipe recebe no próximo Atualizar módulos**, que
copia os modelos para a pasta da equipe. Arquivo com o mesmo nome aberto no Excel = o
modelo não abre e o arquivo de importação **fica pendente**. O validador confere as abas
contra o próprio arquivo do repositório. O rollback é o histórico do git.

## Um arquivo nunca roda duas vezes

O nome entra em `_importados - <COMPUTERNAME>.txt` (um por máquina) e o arquivo vai
para `Processados/`. Arquivo repetido não roda e é nomeado. **Exceção:** se a Base
não abriu (aberta por outra pessoa, biblioteca não sincronizada), o arquivo que tem
linhas da Base **fica pendente** e roda de novo na próxima vez.

## Campos do bloco M4

| Campo | Efeito |
|---|---|
| `Destacar texto p/ revisão?` | `Sim` pinta de laranja a fonte do que foi escrito; volta para `Não` no fim |
| `Gerar backup?` | `Sim` copia o Controle e a Base para `<repositório>\Backups` antes (ficam os 10 mais novos; fora do git). Backup que falha **aborta** |

Depois de mexer na Base, a macro salva, fecha e **atualiza as consultas do Power Query**.
