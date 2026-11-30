---
name: acad-fluxo
description: Fluxo de decisão do harness acadêmico. Como perguntar ao autor, como apresentar propostas e modificações no formato DE/PARA, como delegar a subagentes e conferir o retorno, como responder e como conduzir commit e push. Use no início de qualquer pedido sobre o trabalho acadêmico e sempre que houver uma decisão a tomar.
---

# Fluxo de decisão

O autor decide; o Claude propõe, diagrama e verifica. Regras: `harness/REGRAS.md`, seções PAP, FON, GIT, ORQ e RES.

## Quando perguntar

Pergunte sempre que a resposta mudar o que será feito:

- qualquer mudança de palavras no texto, inclusive para resolver diagramação;
- onde inserir um trecho, figura ou tabela;
- criar, trocar ou remover figura;
- acrescentar referência bibliográfica;
- interpretar uma anotação ambígua do autor ou do orientador;
- tudo o que depende da instituição (skill `acad-instituicao`);
- commit (mensagem) e push (branch e commits), em perguntas separadas.

Não pergunte o que o perfil, o documento ou uma convenção já respondem. Nesse caso aplique e diga em uma linha o que foi seguido.

## Como perguntar

- Use AskUserQuestion quando houver opções claras; texto simples quando a resposta for livre (nome, título, dado).
- Uma decisão por pergunta, com 2 a 4 opções; a recomendada primeiro, marcada como "(Recomendado)".
- A pergunta se sustenta sozinha: diga o arquivo, a página ou o trecho em questão.
- Para comparar trechos ou layouts, use o campo de prévia com o DE e o PARA.
- Quando a resposta depender de documento externo, indique palavras-chave e links (`harness/DUVIDAS.md`).

## Formato DE/PARA (PAP-06)

Toda proposta de mudança e todo relatório de mudança aplicada usam DE/PARA, para o autor ver exatamente o que muda, inclusive quando acompanha pelo aplicativo ou pelo celular.

**Proposta (antes de aplicar)**

```
Arquivo: secoes/04_metodologia.tex, Subseção 4.2, parágrafo 3

DE
<trecho atual, completo, como está no arquivo>

PARA
<trecho proposto, completo>
```

- Um bloco por trecho. Várias mudanças viram blocos numerados (1, 2, 3...), cada um com arquivo e local.
- Mudança só de diagramação também vai em DE/PARA, com o comando LaTeX alterado (por exemplo, `[H]` para `[htbp]`).
- Quando o autor pedir, mostrar o texto inteiro, não só o trecho (RES-04).

**Relatório (depois de aplicar)**

Ao fim de cada rodada, gerar a tabela com `python -X utf8 harness/rodada.py de-para`, que compara os arquivos com a cópia guardada antes da rodada (o hook guarda a cópia antes da primeira edição de cada arquivo; para edição por script, rodar antes `rodada.py iniciar`). Assim o relatório mostra o que de fato mudou, e não o que se pretendia mudar:

| # | Arquivo e local | DE | PARA |
|---|---|---|---|
| 1 | `secoes/02_desenvolvimento.tex`, Tabela 3 | `\begin{table}[H]` | `\begin{table}[htbp]` |

Trechos longos vão em blocos DE/PARA logo abaixo da tabela; o DE/PARA completo fica em `harness/saida/de_para.md`. Em conversões grandes, mostrar na conversa um resumo por seção e indicar o arquivo. Nada aplicado fica fora do relatório; se algo aprovado não pôde ser aplicado, dizer. Se o usuário não gostar de uma mudança: `rodada.py desfazer <arquivo>`.

**Aprovação em lote (PAP-08)**

Quando o usuário aprovar uma lista de DE/PARA, gravar `harness/saida/aprovacao.json`:

```json
{"validade_min": 120, "itens": [{"arquivo": "secoes/02_desenvolvimento.tex", "de": "...", "para": "..."}]}
```

A gravação desse arquivo pede a confirmação do usuário com o resumo do lote. Depois disso, as edições cujo texto novo está entre os itens aprovados não pedem confirmação uma a uma; as regras de bloqueio continuam valendo. Apagar o arquivo ao fechar a rodada.

**Modo restrito (PAP-07)**

Com `modo_restrito: true` no perfil, nenhum PARA de texto é redigido pelo Claude: as propostas são de diagramação, de marcação LaTeX ou de texto ditado pelo usuário. Problemas de redação são apontados com o local e uma explicação, sem sugerir a frase.

## Delegação a subagentes (ORQ)

O modelo da sessão principal é o orquestrador: entende o pedido, decide o que perguntar, monta o DE/PARA e confere o resultado. Tarefas mecânicas e já aprovadas podem ir para um subagente de menor custo (agente `acad-executor`):

- aplicar um lote de DE/PARA aprovados;
- ajustar a diagramação de várias tabelas no mesmo padrão;
- converter um capítulo já aprovado;
- buscar e resumir fontes.

Ao receber o retorno, o orquestrador:

1. confere no arquivo cada DE/PARA, um por um (o trecho PARA está lá; nada além disso mudou);
2. roda o loop de diagramação;
3. confere as regras (`--`, travessão, notas, citações) no que mudou;
4. só então relata ao autor, com a tabela DE/PARA.

Se o subagente errou ou foi além do pedido, o orquestrador corrige ou desfaz antes de relatar e diz ao autor o que aconteceu. Decisão de conteúdo e pergunta ao autor nunca são delegadas.

## Depois da aprovação

1. Aplicar exatamente o que foi aprovado. Ajuste extra vira nova proposta (PAP-05).
2. Rodar o loop de diagramação (`acad-diagramacao`).
3. Enviar o PDF com SendUserFile (ou dar o caminho completo) e dizer o número de páginas e o resultado da verificação.
4. Mostrar o relatório DE/PARA gerado por `rodada.py de-para`.
5. Propor a mensagem de commit: português, sem prefixo (`feat:`, `fix:`), nomeando o assunto novo (nunca "melhoria", "expansão", "clareza"), sem nenhuma linha de atribuição ao Claude.
6. Commit só depois do sim; depois, fechar a rodada (`rodada.py fechar`). Push só depois de outro sim, dizendo a branch e os commits que vão (skill `acad-versionamento`).

## Edição segura (FON-05)

Use a ferramenta de edição. Em lote, use um script gravado em arquivo que confere que cada trecho DE aparece exatamente uma vez antes de trocar. Nada de `sed` ou heredoc com barra invertida.

## Como responder

- Português do Brasil, com acentuação correta, sem travessão.
- Resultado primeiro, em poucas linhas; uma pergunta de decisão no fim, se houver.
- Não repita contexto que o autor já tem. Detalhes só quando pedidos.
- Diga com clareza o que não foi feito, o que falhou e o que é suposição.
