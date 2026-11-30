---
name: acad-citacao
description: Sistemas de citação e referências do trabalho acadêmico em qualquer área (ABNT autor-data, numérico ou em nota de rodapé, APA, Vancouver, Chicago, IEEE), com os pacotes LaTeX de cada um, citação direta, citação em nota com Id., Ibid. e apud, legislação e jurisprudência, referência nova e citação quebrada. Use ao escolher o sistema, ao conferir citações, ao propor uma referência nova e ao investigar citação indefinida.
---

# Citação e referências

Um sistema só por trabalho (CIT-06), definido pela instituição, pela área ou pela revista e registrado no perfil (`citacao`). Confira `harness/NORMAS_INSTITUICAO.md` e o preâmbulo do arquivo principal antes de qualquer coisa.

## Sistemas e pacotes

| Sistema | Onde é comum | Pacote LaTeX | Comandos |
|---|---|---|---|
| ABNT autor-data | maioria dos cursos brasileiros | `abntex2cite` com `[alf]` (bibtex) ou `biblatex-abnt` (biber) | `\cite{c}` "(AUTOR, ano)"; `\citeonline{c}` "Autor (ano)" |
| ABNT autor-data com natbib e lista escrita à mão | modelo `monografia-article` | `natbib` + `thebibliography` | `\citep{c}`, `\citet{c}` |
| ABNT numérico | engenharias, alguns cursos de saúde | `abntex2cite` com `[num]` | `\cite{c}` "[1]" |
| ABNT em nota de rodapé | Direito, História, Filosofia | `biblatex-abnt` com estilo de nota, ou notas manuais com `\footnote` | ver "Citação em nota" |
| APA | Psicologia, Educação, revistas internacionais | `biblatex` com `style=apa` (biber) | `\parencite{c}`, `\textcite{c}` |
| Vancouver | Medicina, Enfermagem, ciências da saúde | `biblatex` com `style=vancouver` (pacote `biblatex-vancouver`) ou bibtex com estilo `vancouver` | `\cite{c}` numérico por ordem de citação |
| Chicago | História, Artes (internacional) | `biblatex-chicago` | notas ou autor-data |
| IEEE | Engenharia elétrica, computação (eventos) | `IEEEtran` ou `biblatex-ieee` | `\cite{c}` "[1]" |

Ao trocar de sistema, mudar o pacote, a sequência de compilação no perfil (`bibtex` ou `biber`) e as fontes de chaves (`fontes_de_chaves`), sempre em DE/PARA.

Exemplos de preâmbulo prontos para trocar de sistema: `harness/exemplos-citacao/` (APA e Vancouver com `biblatex`). A troca é proposta em DE/PARA; o loop escolhe sozinho entre `bibtex` e `biber`.

## Gerenciador de referências

Quem usa Zotero pode manter o `.bib` atualizado sozinho com a extensão Better BibTeX (exportação automática para o arquivo do trabalho, com chaves estáveis). Mendeley e outros exportam `.bib` à mão. Pesquisar: "Better BibTeX Zotero auto export". O `.bib` exportado é a fonte das chaves (`fontes_de_chaves`); referência editada à mão no `.bib` some na próxima exportação.

## Citação direta

Ver skill `acad-estilo` (ESC-13): curta entre aspas com página; longa em bloco com recuo de 4 cm, letra menor, espaço simples, sem aspas.

## Citação em nota de rodapé (CIT-07)

Quando o sistema for em nota, `\footnote` é a forma de citar e a regra ESC-03 fica desligada.

- Primeira citação da obra: referência completa na nota.
- Seguintes, conforme a NBR 10520 e o manual do curso: `Id.` ou `Idem` (mesmo autor), `Ibid.` ou `Ibidem` (mesma obra), `op. cit.` (obra citada), `loc. cit.` (lugar citado), `passim`, `cf.`; em geral só na mesma página ou em páginas que se defrontam.
- `apud` pode aparecer no texto e na nota.
- A lista de referências continua obrigatória no fim.

## Legislação, jurisprudência e documentos

- Legislação: jurisdição, título, numeração, data, ementa e publicação, conforme a NBR 6023.
- Jurisprudência: jurisdição e órgão, tipo e número do processo, partes, relator, data de julgamento, publicação e endereço eletrônico com data de acesso.
- Documento de arquivo: acervo, fundo, série, código e data de consulta.
- Em caso de dúvida sobre a forma, pesquisar "referência <tipo de documento> ABNT NBR 6023" e perguntar.

## Regras

- Só chaves que existem nas fontes de chaves (CIT-01). O hook bloqueia chave inexistente.
- Referência nova só com aprovação do autor, com a entrada completa proposta e onde será citada (CIT-02).
- A referência sustenta só o que diz (CIT-03).
- Fonte revisada por pares ou fonte primária da área; preprint substituído pela versão publicada quando houver (CIT-04).
- Página da web com "Disponível em" e "Acesso em", com a data da consulta (CIT-05).
- Toda referência citada e toda citação referenciada (ABN-07).

## Citação indefinida

1. Verificar se a chave existe nas fontes de chaves, com a mesma grafia.
2. Verificar se a bibliografia está incluída no arquivo principal e se o motor (`bibtex` ou `biber`) é o do pacote usado.
3. Recompilar pelo loop (`acad-diagramacao`), que roda as passadas completas.
