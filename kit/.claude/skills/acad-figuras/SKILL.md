---
name: acad-figuras
description: Como propor e criar ilustrações, tabelas e quadros do trabalho acadêmico em qualquer área (diagramas em TikZ, gráficos de programas de análise, mapas, fotografias, imagens de terceiros, estruturas químicas, partituras, teoremas, pranchas), no padrão visual do documento. Use quando o autor pedir uma figura, quando um trecho se beneficiaria de uma figura, ao inserir imagem ou tabela e ao revisar uma existente.
---

# Figuras, tabelas e quadros

O Claude propõe; o autor decide se a figura entra (FIG-03). Regras: `harness/REGRAS.md`, seção FIG, ABN-12 e EVI-11.

## Proposta (antes de criar)

```
Figura proposta: <título curto>
Objetivo: <o que o leitor entende com ela que o texto sozinho não mostra>
Tipo: diagrama | gráfico de dados | mapa | fotografia | imagem de terceiros | tabela | quadro | outro
Dados ou origem: <arquivo, programa, acervo, autor; "nenhum" para diagrama conceitual>
Autorização ou licença: <própria | autorização de uso de imagem | licença | domínio público | a verificar>
Onde entra: <arquivo e parágrafo que a cita>
Esboço:
  [Caixa A] ──> [Caixa B]
Legenda: <texto do \caption>
Fonte: <elaboração própria | origem>
```

Quando houver mais de um desenho possível, mostre os esboços como opções numa pergunta com prévia.

## Por tipo

| Tipo | Como fazer |
|---|---|
| Diagrama | TikZ, um arquivo por figura em `figuras/<nome>.tex` com `\input`, sem `\usepackage` próprio, com as cores e a fonte do preâmbulo (FIG-06) |
| Gráfico de dados | gerado por script (`pgfplots`, Python, R) ou exportado do programa de análise (SPSS, Stata, Excel) em vetor (PDF ou SVG convertido); nunca número digitado à mão (EVI-11); script ou arquivo de origem guardado |
| Mapa | fonte dos dados, escala, orientação (norte), legenda, sistema de coordenadas quando pertinente |
| Fotografia | autoria, data só se for conteúdo, autorização de uso de imagem quando houver pessoa identificável; nunca cortada para resolver diagramação (FIG-04) |
| Imagem ou obra de terceiros | fonte completa e permissão ou licença; sem permissão, propor descrição ou referência no lugar |
| Captura de tela | em `imagens/`, nunca cortada nem com o recorte reduzido; dado pessoal visível vira pergunta |
| Estrutura química | pacote `chemfig`; equações químicas com `mhchem` |
| Partitura | `lilypond` (gerada à parte e incluída como PDF) ou `musixtex` |
| Teorema, definição, prova | `amsthm`, com numeração por capítulo |
| Prancha (A3, A1) | gerada à parte e incluída com `pdfpages`; o loop trata como página em formato especial (DIA-07) |
| Tabela | dados numéricos, bordas laterais abertas, `booktabs` (ABN-12); `tabularx` com colunas `Y` ou `P{}`; `longtable` quando passar de uma página |
| Quadro | informação textual, fechado com linhas; ambiente e lista próprios (ABN-12) |

Bloco padrão:

```latex
\begin{figure}[htbp]
\centering
\caption{<legenda>}
\label{fig:<nome>}
\includegraphics[width=\textwidth]{imagens/<arquivo>}   % ou \input{figuras/<nome>}
\fonte{<elaboração própria ou origem>}
\end{figure}
```

A ilustração precisa ser citada no texto antes ou na mesma página (FIG-01), com introdução e interpretação.

## Verificação

Rode o loop (`acad-diagramacao`) e abra a página da figura com Read: nada sobreposto, nada fora da margem, letra legível no tamanho final (equivalente a pelo menos 7 pt), nenhuma seta cruzando texto (FIG-05).
