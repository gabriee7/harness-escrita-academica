---
name: acad-abnt
description: Estrutura do trabalho acadêmico e elementos pré-textuais, textuais e pós-textuais no padrão ABNT ou da instituição (capa, folha de rosto, folha de aprovação, agradecimentos, resumo, listas, sumário, apêndices, anexos, declaração de uso de IA, metadados do PDF). Use ao montar ou revisar a estrutura, ao preencher identificação e comissão, e ao escrever a declaração de uso de inteligência artificial.
---

# Estrutura e normas

Regras: `harness/REGRAS.md`, seções ABN e ESC-11. Perguntas: `harness/DUVIDAS.md`, seções 1, 2, 3 e 7. O modelo da instituição prevalece sobre tudo isto (ABN-01).

## Ordem dos elementos (trabalho acadêmico)

| Parte | Elementos | Observação |
|---|---|---|
| Pré-textuais | capa; folha de rosto; ficha catalográfica (se exigida); errata (se houver); folha de aprovação; dedicatória; agradecimentos; epígrafe; resumo; abstract; listas de ilustrações, tabelas, quadros, algoritmos, siglas e símbolos; sumário | Opcionais só com o usuário querendo |
| Textuais | introdução; desenvolvimento (revisão, metodologia, resultados, discussão); conclusão | Nomes e divisão conforme o curso |
| Pós-textuais | referências; glossário; apêndices; anexos; índice | Apêndice é do autor; anexo é de terceiros |

Artigo: título, autores e filiação, resumo e palavras-chave, abstract e keywords, texto, referências (NBR 6022 ou modelo da revista).

## Estrutura textual por tipo de trabalho (ABN-11)

Perguntar qual o curso adota e confirmar com o regulamento. O perfil de área (`harness/areas/`) sugere a mais comum.

| Tipo | Partes textuais |
|---|---|
| Monografia clássica | introdução; revisão de literatura ou referencial teórico; metodologia; desenvolvimento ou resultados; discussão; conclusão |
| IMRaD (saúde, biológicas, artigos científicos) | introdução; métodos; resultados; discussão; conclusão (às vezes dentro da discussão) |
| Ensaio ou análise teórica (humanas, filosofia, direito) | introdução; capítulos temáticos com argumentação; considerações finais; sem separação entre resultados e discussão |
| TCC em formato de artigo | segue o periódico-alvo; pré-textuais da instituição antes, quando exigidos |
| Relatório de estágio | caracterização da organização; atividades desenvolvidas; análise crítica; considerações finais |
| Memorial | trajetória ou processo; reflexão; produto, quando houver |
| Produto técnico ou tecnológico | contexto e demanda; descrição do produto; aplicação ou validação; impacto |
| Projeto de arquitetura ou design | memorial descritivo; referências projetuais; diagnóstico; proposta; pranchas anexas |

## Tabelas e quadros (ABN-12)

- Tabela: dados numéricos tratados estatisticamente; bordas laterais abertas; título acima; fonte abaixo; normas de apresentação tabular do IBGE.
- Quadro: informação textual; fechado com linhas; lista e numeração próprias.
- No abnTeX2, quadro usa o ambiente `quadro` e `\listofquadros`; na classe `article`, o ambiente declarado no preâmbulo do modelo.

## Identificação

- O título, o curso, a instituição e o nome do autor são idênticos na capa, na folha de rosto, na folha de aprovação e em `\hypersetup{pdftitle, pdfauthor, pdfsubject, pdfkeywords}` (ABN-03).
- Natureza do trabalho na folha de rosto ("Trabalho de Conclusão de Curso apresentado ao ... como requisito parcial para obtenção do grau de ...") com a redação da instituição.

## Folha de aprovação

- Orientador primeiro, com titulação, instituição e a palavra "Orientador" (ou "Orientadora").
- Cada membro com titulação e instituição, como o usuário informar (ABN-04).
- O rótulo ("BANCA EXAMINADORA" ou "COMISSÃO EXAMINADORA") segue a instituição: perguntar.
- "Aprovado em" com linhas em branco para preencher à mão, salvo pedido contrário.

## Agradecimentos, dedicatória, epígrafe

Texto do autor (ABN-05). O Claude pode propor uma redação a partir do que o usuário contar, sempre como rascunho completo para ser refinado. Nomes completos e titulações (Prof. Dr., Profa. Dra., Dra.) conforme o usuário. Mostrar o texto inteiro a cada rodada quando o usuário pedir. Entra numa página própria, depois da folha de aprovação e antes do resumo.

## Resumo e abstract

- Um parágrafo, com objetivo, método, resultados e conclusão; palavras-chave separadas por ponto e vírgula.
- Reflete os resultados finais; o abstract corresponde ao resumo (ESC-10).
- A lacuna é situada no tempo (o que existia antes do trabalho), sem afirmar algo que deixou de ser verdade.

## Siglas e símbolos

Definidas no primeiro uso no texto e listadas nas listas correspondentes (ESC-11). Conferir na revisão se toda sigla usada está na lista e vice-versa.

## Declaração de uso de inteligência artificial

É opcional e decidida pelo usuário (ABN-08). Seguir a skill `acad-instituicao`, seção 2: perguntar se haverá declaração e se a instituição tem documento sobre uso de IA; ler o PDF ou o link fornecido e propor o texto conforme ele; sem documento e sem interesse do usuário, não fazer nada.

Quando houver declaração, o formato mais comum é uma tabela (ferramenta e versão; modelos; finalidade; forma de contribuição; parte do trabalho) seguida de interações, motivações, métodos de uso, materiais submetidos (remetendo à metodologia), proteção de dados e modalidade de acesso, e a responsabilidade do autor. Cada frase é confirmada pelo usuário.

## Especificação da instituição

Antes de montar capa, folha de rosto, aprovação, margens ou citação, conferir `harness/NORMAS_INSTITUICAO.md`. Se estiver vazio e o usuário ainda não respondeu se há documento próprio, seguir a skill `acad-instituicao`, seção 1 (ABN-09).

## Metadados e numeração

- Numeração contada a partir da folha de rosto e exibida a partir da introdução, salvo regra diferente da instituição.
- Remissões por `\ref` (ABN-06); nomes "Capítulo", "Seção", "Subseção" conforme o padrão adotado (ESC-12).
