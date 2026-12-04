# HANDOFF — Gravação na Base com várias pessoas (o desenho)

**Criado em 03/12/2026**, a partir da ideia do auditor: *"que a macro consiga
resolver sozinha por código qualquer conflito […] antes de rodar sempre confere
se houve algum dado puxado anteriormente que não sincronizou e puxa […] na ordem
correta antes de rodar a rotina atual"*. **Status: desenho aprovado em princípio;
não construído.** Detalhes finos dependem da estrutura real da `Base de dados`.

---

## O problema, em uma frase

A pasta é sincronizada pelo OneDrive: **cada máquina grava na SUA cópia** da
`Base de dados`, e o OneDrive junta depois. Duas gravações próximas viram uma
**cópia de conflito** (`Base de dados-<PC>.xlsx`) — e os lançamentos dela ficam
fora da Base, calados. A verificação "a Base está aberta por outro?" não enxerga
o outro usuário, porque a trava de arquivo do Windows é local.

## A saída: todo lançamento existe em DOIS lugares até ser confirmado

```
Setor de controladoria - Documentos\
├── Base de dados.xlsx                 ← a fonte única de verdade (Power Query lê só ela)
└── Base de dados - Sistema\           ← pasta técnica, ninguém mexe
    ├── Lançamentos\                   ← UM arquivo pequeno por lançamento (o "recibo")
    │   └── 20261203-091530-Luiz-<ID>.txt
    └── Backups\                       ← cópias da Base antes de gravar (as 10 mais recentes)
```

**O recibo** é um arquivo de texto com o lançamento inteiro (aba de destino, ID,
usuário, data, campos). Nome único, escrito por uma pessoa só, nunca editado — o
OneDrive **não tem como** gerar conflito nele.

## O que toda macro de lançamento faz, nesta ordem

| # | Passo | Por quê |
|---|---|---|
| 1 | grava o **recibo** do lançamento novo | a partir daqui o lançamento não se perde, aconteça o que acontecer |
| 2 | abre a Base e lê o conjunto de **IDs que ela já tem** | é a medida de "o que já está gravado" |
| 3 | **recupera**: todo recibo dos últimos N dias cujo ID **não está** na Base é gravado, **em ordem de data/hora** — inclusive os de outras pessoas e de rodadas que falharam | é a ideia do auditor: antes da rotina atual, puxa o que ficou para trás |
| 4 | **recupera das cópias de conflito**: se existir `Base de dados-<PC>.xlsx`, as linhas cujo ID não está na Base entram; a cópia vai para `Backups` | o OneDrive já gerou o "backup automático" — a macro o reconhece pelo nome e não pede confirmação |
| 5 | faz o **backup** da Base (mantém as 10 mais recentes, apaga a mais antiga) | o plano B de tudo |
| 6 | grava o lançamento novo (se o passo 3 já não o gravou), salva e fecha | — |
| 7 | relê os IDs e diz na mensagem final: *"lancei 1; recuperei 2 de outras rodadas"* | recuperação calada esconderia o sintoma |

- **Rodar de novo não refaz:** o ID decide. Recibo cujo ID já está na Base é
  pulado — então repetir, ou duas pessoas recuperarem ao mesmo tempo, nunca
  duplica (doutrina herdada do SF).
- **Nada de lock, retry ou timeout** — o que a especificação original proibia
  continua proibido. O que existe é **conferência por ID** em toda rodada.
- **O Power Query não muda:** continua lendo só a `Base de dados.xlsx`, por
  cliques. A pasta técnica é invisível para ele e para o usuário.
- **Correção de lançamento** (versão 3.0) entra pelo mesmo caminho: recibo novo
  com o mesmo ID e data posterior.

## Em aberto (decidir ao ver a Base real)
- quantos dias de recibos conferir (proposta: 30) e quando arquivá-los;
- se existe ID único hoje nas tabelas `B_` ou se ele nasce agora;
- como tratar as linhas já existentes sem ID (proposta: ID gerado uma vez, na primeira rodada).


## Modo teste (04/12/2026, decisões do auditor)

- Campo **`Modo teste?*`** no bloco **Modo teste** da aba `O_Cadastro`. Vazio → a macro pede para preencher. Ao fim de TODA execução volta para **`Sim`** (padrão enquanto os testes não estabilizam; depois o padrão passa a `Não` — constante `LC_TESTE_PADRAO`).
- Em `Sim`, o caminho é o mesmo inteiro, mas tudo vai para `Setor de controladoria\Arquivos de automações\Teste\`:
  - `Teste\Base de dados - TESTE.xlsx` — cópia da Base, **comum a todas as macros** (um caso de teste criado no Comercial precisa ser achado pelo Jurídico/Corrigir). Nasce da Base real na 1ª vez; para recomeçar, apagar a pasta `Teste`.
  - **Uma subpasta por módulo** (pedido do auditor): `Teste\Lancamento\` com `Recibos`, `Logs` e `Pastas` (mesma estrutura do Setor jurídico). Macro nova com modo teste ganha `Teste\<Módulo>\`.
  - Controle não é alterado nem atualizado; backup não é feito.
- A cópia de teste **não vai para o repositório** (tem dados de clientes).
