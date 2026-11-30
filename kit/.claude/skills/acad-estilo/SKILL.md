---
name: acad-estilo
description: Regras de escrita, conteúdo e marcação LaTeX do trabalho acadêmico em qualquer área (escrita humana, citação direta curta e longa, preferências de estilo opcionais, onde cada tipo de conteúdo aparece, rótulos, remissões, números e termos estrangeiros). Use ao revisar texto, ao montar uma proposta DE/PARA e ao conferir uma edição antes de aplicar.
---

# Estilo e conteúdo

O texto é do autor. Estas regras servem para conferir propostas e apontar problemas, nunca para reescrever sem pedido. Regras: `harness/REGRAS.md`, seções ESC, CON e EVI. Confira primeiro `harness/NORMAS_INSTITUICAO.md`, que prevalece.

## Sempre (normas e boas práticas)

- **Escrita humana** (ESC-04): sem as marcas de texto gerado da lista do idioma do trabalho (`expressoes_por_idioma` no perfil); sem três adjetivos em sequência; sem parágrafos seguidos abertos do mesmo jeito.
- **Clareza** (ESC-06): registro da área (técnico, ensaístico, jurídico, clínico), frases que não exigem releitura, termo definido antes do uso.
- **Nada duplicado** (ESC-08): `python -X utf8 harness/duplicatas.py`.
- **Siglas** (ESC-11) definidas no primeiro uso e listadas.

## Citação direta (ESC-13)

| Tipo | Forma no texto | LaTeX |
|---|---|---|
| Curta (até 3 linhas) | entre aspas, no parágrafo, com autor, ano e página | `"trecho" \citep[p.~45]{chave}` ou `\cite[p.~45]{chave}` |
| Longa (mais de 3 linhas) | bloco com recuo de 4 cm, letra menor, espaço simples, sem aspas, com a página | abnTeX2: `\begin{citacao} ... \end{citacao}`; classe `article`: ambiente próprio com `\begin{list}{}{\leftmargin=4cm}`, `\small` e `\singlespacing` |
| Supressão | `[...]` | `[\ldots]` |
| Destaque | itálico ou negrito, com "grifo nosso" ou "grifo do autor" após a página | |
| Citação de citação | apud | `(SOBRENOME, ano, p. X apud SOBRENOME, ano)` ou conforme o sistema |

Confirme na norma da instituição: algumas pedem recuo diferente ou fonte de tamanho específico.

## Preferências de estilo opcionais (nível E)

Ficam desligadas até o usuário escolher (skill `acad-inicio`) e são ligadas com `python -X utf8 harness/aplicar_area.py --estilo <IDs> --gravar`:

| ID | Preferência | Observação |
|---|---|---|
| ESC-01 | sem `--` no texto | intervalo vira "entre X e Y" |
| ESC-02 | sem travessão | não combina com áreas em que o travessão é pontuação usual |
| ESC-03 | sem nota de rodapé explicativa | nunca ligar quando o sistema de citação for em nota |
| ESC-05 | não anunciar o raciocínio | "por que X", "como se conectam" |
| EVI-09 | sem datas de execução de procedimentos | não vale para datas que são conteúdo |

## Onde cada conteúdo fica

- Com capítulo ou seção de resultados, resultado obtido entra só nele; os demais remetem por `\ref`; interpretação vai para a discussão (CON-04). Ensaios e análises teóricas não têm essa separação.
- O que já estava aprovado numa fase anterior (projeto, qualificação, TCC 1) fica onde está; a mudança é declarada (CON-05).
- Bastidores da coleta ficam no pacote de evidências (EVI-10).

## Marcação

| Elemento | Forma |
|---|---|
| Remissão | `Capítulo~\ref{...}`, `Seção~\ref{...}`, `Tabela~\ref{...}`, `Figura~\ref{...}`, `Quadro~\ref{...}`, `Apêndice~\ref{...}`, `Equação~\eqref{...}`; sempre com `~` e nunca com número digitado |
| Rótulos | `cap:`, `sec:`, `tab:`, `fig:`, `qua:`, `ap:`, `eq:`, `alg:` seguidos de um nome descritivo |
| Arquivo, caminho, endereço técnico | `\arquivo{...}` (escape `\_` no nome) |
| Código, comando | `\texttt{...}` |
| Termo estrangeiro | `\textit{...}` |
| Número decimal e milhar (português) | vírgula decimal e ponto de milhar: `15,6~ms`, `3.288`, `92,2\%`; em inglês, o inverso |
| Fonte de figura, tabela ou quadro | `\fonte{...}` logo abaixo do conteúdo |
| Legislação e jurisprudência | conforme a NBR 6023 e o manual do curso |

Antes de usar `\textit{}` repetidamente para um termo, verifique se o preâmbulo já tem macro para ele.
