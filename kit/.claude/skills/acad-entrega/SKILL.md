---
name: acad-entrega
description: Preparação da entrega do trabalho acadêmico em qualquer área (versão .docx para o orientador que revisa no Word e retorno dos comentários como DE/PARA, conferência de originalidade, slides da defesa em LaTeX, versão final com as correções da banca, PDF/A para o repositório, ficha catalográfica e termo de autorização). Use quando o usuário falar em mandar para o orientador, banca, defesa, apresentação, depósito, repositório, versão final ou PDF/A.
---

# Entrega

Regras: `harness/REGRAS.md`, seção ENT, e CON-11. Perguntas: `harness/DUVIDAS.md`, seção 9. O LaTeX continua sendo a fonte em todas as etapas (FON-02).

## 1. Versão para o orientador que revisa no Word (ENT-02)

1. Gerar o `.docx` a partir do LaTeX, só para revisão: `pandoc main.tex --citeproc --bibliography=referencias.bib -o revisao_<data-ou-commit>.docx` (requer Pandoc). Avisar o usuário de que a formatação do `.docx` não é a do PDF: capa, numeração, figuras TikZ e algumas tabelas podem sair diferentes.
2. Se o Pandoc não converter bem um trecho (macros próprias, TikZ), propor enviar o PDF junto e pedir comentários no PDF.
3. Quando o arquivo voltar com comentários e alterações: extrair com `pandoc revisado.docx --track-changes=all -t markdown -o retorno.md`, ler tudo e transformar cada comentário ou alteração numa proposta DE/PARA no `.tex`, numerada e com o local.
4. Nada do retorno entra direto: cada item é aprovado pelo usuário (PAP-03). Indicações de conteúdo do orientador são do usuário decidir.

## 2. Comentários em PDF

PDF anotado: ler as anotações (texto destacado e notas), listar cada uma com a página e propor a resposta em DE/PARA, como no item 1.

## 3. Originalidade (ENT-04, CON-11)

Antes de enviar à banca:

- toda citação direta com aspas ou bloco e com página (ESC-13);
- toda paráfrase com referência;
- nenhum trecho copiado sem fonte, inclusive de trabalhos do próprio autor (declarar o reaproveitamento);
- `python -X utf8 harness/duplicatas.py` para repetições internas.

Lembrar o usuário de que a instituição pode usar software de verificação de similaridade. O harness não substitui essa verificação.

## 4. Slides da defesa (ENT-03, opcional)

Só quando o usuário pedir. A prioridade é a escrita: não oferecer slides antes de o texto estar pronto para a banca.

1. Perguntar o tempo de apresentação e se a instituição tem modelo de slides.
2. Sem modelo próprio: instalar o modelo `apresentacao-beamer` numa subpasta (`apresentacao/`) com `ferramentas/instalar.*` ou copiá-lo, e propor a sequência de slides em DE/PARA a partir do trabalho aprovado: problema, objetivo, método, resultados principais, conclusão, trabalhos futuros. Regra prática: cerca de um slide por minuto.
3. Figuras e tabelas vêm do próprio trabalho (`\input` ou `\includegraphics`), sem redesenho, salvo pedido.
4. Texto dos slides é do autor: frases curtas propostas em DE/PARA.
5. O loop de diagramação trata as páginas dos slides como formato especial (DIA-07) e aponta cada uma para inspeção visual.

## 5. Versão final e depósito (ENT-05, ENT-01, ENT-06)

1. Correções pedidas pela banca: lista numerada, cada uma em DE/PARA; errata se a instituição pedir em vez de nova versão.
2. Data de aprovação, nomes e titulações da comissão preenchidos conforme a ata (ABN-04).
3. Ficha catalográfica: normalmente feita pela biblioteca; incluir o PDF recebido com `\includepdf` (pacote `pdfpages`) no lugar indicado.
4. Termo de autorização de publicação: documento da instituição, assinado pelo usuário, fora do PDF salvo exigência contrária.
5. PDF/A, se exigido:
   - preferir gerar com o pacote `pdfx` (por exemplo, `\usepackage[a-2b]{pdfx}` no lugar de `\usepackage{hyperref}`, com um arquivo `<principal>.xmpdata` contendo título, autor, idioma e palavras-chave), testando a compilação no projeto;
   - alternativa: converter o PDF pronto com Ghostscript (`gs -dPDFA=2 -dPDFACompatibilityPolicy=1 ...`), que pode alterar fontes e cores;
   - validar com o veraPDF (https://verapdf.org) e mostrar o resultado ao usuário;
   - a configuração do `pdfx` muda o preâmbulo: proposta em DE/PARA, compilada e conferida pelo loop antes de virar a versão de depósito.

PDF acessível (ENT-06): se o repositório exigir, pesquisar "LaTeX tagged PDF" e "pacote tagpdf" e a orientação da biblioteca; tratar como teste e validar com o PAC ou o veraPDF, sem prometer o resultado antes.

O caminho de geração do PDF/A depende da distribuição LaTeX e das fontes usadas; se a validação falhar, relatar o erro do veraPDF e perguntar antes de tentar outro caminho.

Cuidados conhecidos:

- O `pdfx` depende de outros pacotes (perfil de cor, XMP). No MiKTeX, a primeira compilação pode abrir uma janela pedindo para instalar pacotes e ficar parada esperando; com a instalação automática ligada, isso não acontece. Rodar a primeira compilação com o usuário ciente.
- O `pdfx` carrega o `hyperref`: retirar o `\usepackage{hyperref}` do preâmbulo e manter o `\hypersetup` depois do `pdfx`.
- Com a classe abnTeX2, que já carrega o `hyperref`, o `pdfx` pode conflitar; nesse caso, preferir a conversão por Ghostscript e a validação no veraPDF.
- Este caminho ainda não foi validado de ponta a ponta no harness: tratar o primeiro PDF/A de cada trabalho como teste.
