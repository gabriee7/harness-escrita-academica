---
name: acad-instituicao
description: Documentos da instituição que mudam a forma do trabalho. Pergunta se há especificação própria (manual de normalização, regulamento de TCC, modelo oficial, guia da biblioteca) e se há norma sobre uso de inteligência artificial; lê o PDF ou o link que o usuário fornecer, registra as particularidades que diferem da ABNT e, só se o usuário quiser, propõe a declaração de uso de IA. Use no início do trabalho, quando o usuário mencionar regra do curso ou da biblioteca, e antes de montar capa, folha de rosto, aprovação ou declaração de IA.
---

# Documentos da instituição

Regras: `harness/REGRAS.md`, ABN-01, ABN-08 e ABN-09. A especificação da instituição prevalece sobre a ABNT; a declaração de IA é opcional e decidida pelo usuário.

## 1. Especificação do trabalho (ABN-09)

Perguntar, uma de cada vez:

1. "Sua instituição, curso ou programa tem algum documento que especifica como o trabalho deve ser escrito ou formatado?" Opções: manual de normalização da biblioteca; regulamento ou guia de TCC do curso; modelo oficial (LaTeX ou Word); não tem ou não sei.
2. Se tiver: pedir o PDF (caminho no computador) ou o link.
3. Se não souber: oferecer as palavras-chave para ele procurar ou pedir ao orientador, e a busca na web se autorizar:
   - "manual de normalização de trabalhos acadêmicos <sigla da instituição>";
   - "regulamento TCC <curso> <sigla da instituição>";
   - "modelo LaTeX <sigla da instituição>";
   - site da biblioteca da instituição.

Ao receber o documento:

1. Ler o documento inteiro (PDF com a ferramenta de leitura; link com a busca na web ou a leitura de página).
2. Montar `harness/NORMAS_INSTITUICAO.md` com o modelo do arquivo: só o que difere da ABNT ou o que a ABNT deixa em aberto, com a página do documento de origem.
3. Mostrar a lista ao usuário e perguntar o que for ambíguo ou contraditório.
4. Depois da confirmação, aplicar no projeto em DE/PARA (preâmbulo, capa, margens, ordem dos elementos, rótulos, estilo de citação) e registrar no perfil (`respostas.especificacao_instituicao`).

Pontos que costumam divergir: margens e espaçamento; fonte e tamanho; capa (logotipo, ordem dos dados); folha de rosto (redação da natureza do trabalho); nome da comissão ("banca" ou "comissão examinadora"); data de aprovação; ficha catalográfica; ordem e obrigatoriedade de dedicatória, agradecimentos, epígrafe; resumo (tamanho, número de palavras-chave); numeração das páginas; títulos (caixa alta, numeração, centralização); legenda e fonte de figuras e tabelas; sistema de citação; apêndices e anexos.

## 2. Uso de inteligência artificial (ABN-08)

Perguntar, uma de cada vez:

1. "O trabalho terá declaração de uso de inteligência artificial?" Opções: sim; não; quero saber se a instituição exige.
2. "Sua instituição tem portaria, resolução ou guia sobre o uso de IA em trabalhos acadêmicos?" Opções: sim, tenho o PDF ou o link; não tem; não sei.
   - Palavras-chave: "política de uso de inteligência artificial <sigla da instituição>"; "resolução inteligência artificial trabalhos acadêmicos <sigla da instituição>"; "portaria uso de IA <sigla da instituição>".

Conforme a resposta:

| Situação | O que fazer |
|---|---|
| Usuário não quer a declaração e a instituição não exige | Não fazer nada. Registrar no perfil que não haverá declaração. |
| O documento proíbe ou restringe texto gerado por IA | Ligar o modo restrito (`modo_restrito: true`, PAP-07) com a autorização do usuário: o Claude deixa de propor redação e só diagrama, aponta e pergunta. Registrar a regra em `NORMAS_INSTITUICAO.md`. |
| Há documento da instituição | Ler o documento inteiro, listar o que ele exige (onde a declaração entra, que itens precisa ter, se há modelo oficial, desde quando vale) e propor o texto em DE/PARA no lugar indicado. |
| Usuário quer a declaração, sem documento da instituição | Propor um texto curto com os itens comuns e o local (apêndice ou metodologia), como sugestão. |
| O documento prevê modelo oficial ainda não publicado | Informar e perguntar se o usuário quer uma declaração provisória ou esperar. |

Itens comuns da declaração: ferramenta e versão; modelos; finalidade em cada parte do trabalho; forma de contribuição; interações e métodos de uso; materiais submetidos à ferramenta (remetendo à metodologia, sem expor o que o usuário não quiser citar); proteção de dados e modalidade de acesso; responsabilidade do autor pelo conteúdo.

Nada é declarado por suposição: versão, modelo, plano de acesso, materiais e finalidades são confirmados pelo usuário. Cada frase da declaração passa por aprovação.
