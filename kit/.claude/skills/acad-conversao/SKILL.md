---
name: acad-conversao
description: Converte para LaTeX um documento de partida (.docx, .pdf, .md, .odt, anotações) preservando o texto do autor, encaixando-o no modelo escolhido e listando o que precisa de revisão. Use no início do trabalho ou quando o usuário trouxer um capítulo escrito fora do LaTeX.
---

# Conversão para LaTeX

O conteúdo é do autor e é preservado. A conversão muda só a forma (FON-01, PAP-02).

## Pedir o arquivo

Se o usuário ainda não entregou o texto em andamento, perguntar: "Você tem o texto em andamento num arquivo (PDF, Word, LibreOffice, Markdown, pasta LaTeX, ZIP do Overleaf)? Se tiver, me passe o caminho completo ou copie o arquivo para a pasta do trabalho." Ao receber:

1. Ler o arquivo inteiro (PDF e Word com a ferramenta de leitura ou com a conversão abaixo).
2. Mostrar um resumo curto: capítulos e seções, quantidade de figuras e tabelas, notas de rodapé, referências, trechos ilegíveis.
3. Perguntar se a conversão preserva o texto como está e se as figuras são extraídas ou refeitas (`harness/DUVIDAS.md`, seção 5).
4. Converter só depois do sim. O arquivo original nunca é alterado.

## Por formato

| Formato | Caminho | Observação |
|---|---|---|
| `.docx`, `.odt` | `pandoc <arquivo> -o bruto.tex --extract-media=imagens` | Pandoc é condicional: verificar com o script de ambiente e pedir para instalar se faltar. Sem Pandoc, pedir ao usuário que exporte para PDF ou Markdown. |
| `.doc` (Word antigo) | O Pandoc não lê `.doc`. Pedir ao usuário que salve como `.docx` ou PDF no Word; ou, com o LibreOffice instalado e autorização, `soffice --headless --convert-to docx <arquivo>` e seguir como `.docx` | Conferir a conversão comparando com o original. |
| Google Docs, Overleaf | Google Docs: pedir o download como `.docx`. Overleaf: pedir o ZIP do projeto (Menu, Download, Source) e tratar como pasta LaTeX existente | Pasta LaTeX existente não é convertida: o harness é instalado nela sem modelo. |
| `.md` | `pandoc <arquivo> -o bruto.tex` ou leitura direta | Markdown simples pode ser convertido sem ferramenta. |
| `.pdf` com texto | `pdftotext -layout <arquivo> bruto.txt` (Poppler) e leitura do PDF | A estrutura (títulos, listas, tabelas) é reconstruída a partir da leitura; conferir página a página. |
| `.pdf` escaneado | Pedir ao usuário o arquivo original ou um OCR | Não inventar texto que não se lê. |
| Anotações ou texto colado | Leitura direta | Perguntar a ordem e os títulos quando não estiverem claros. |

O arquivo bruto gerado pelo Pandoc é só material de trabalho. O texto entra nos arquivos do modelo (`secoes/*.tex`), sem o preâmbulo do Pandoc.

## Encaixe no modelo

1. Um arquivo por capítulo em `secoes/`, com `\section` e `\label{sec:<nome>}` conforme o modelo.
2. Remissões digitadas ("ver Seção 2.1", "Figura 3") viram `\ref` com rótulo (ABN-06).
3. Citações em prosa ("Silva (2020)") viram `\citet`/`\citeonline` ou `\citep`/`\cite`, conforme o perfil. Referência sem dados completos não é inventada: fica marcada com `% PENDENTE: dados da referência` e listada para o usuário.
4. Tabelas viram `tabularx` ou `longtable` no padrão do modelo, com legenda acima e `\fonte{}` abaixo.
5. Imagens vão para `imagens/`, sem corte (FIG-04), com legenda e fonte.
6. Notas de rodapé do original: viram `ootnote` e ficam como estão. Só se a preferência ESC-03 estiver ligada, o texto da nota vai para o corpo, com a mudança listada para aprovação. Se o sistema de citação for em nota, as notas de citação nunca mudam (CIT-07).
7. Traços e travessões ficam como estão. Só se ESC-01 ou ESC-02 estiverem ligadas, viram vírgula, parênteses ou dois-pontos, com cada troca listada para aprovação.
8. Caracteres especiais escapados (`%`, `&`, `_`, `#`, `$`).

## Relatório da conversão

Antes de converter, `python -X utf8 harness/rodada.py iniciar`. Ao terminar, `rodada.py de-para` grava o DE/PARA completo em `harness/saida/de_para.md`; na conversa vai só o resumo por capítulo. Entregar o PDF e uma lista curta com:

- capítulos criados;
- citações convertidas e referências pendentes;
- notas de rodapé e traços que mudaram de forma (só com as preferências de estilo ligadas);
- figuras e tabelas que precisam ser refeitas ou conferidas;
- trechos ilegíveis ou ambíguos, como pergunta.

Nada da lista é resolvido por conta própria: cada item vira proposta ou pergunta.
