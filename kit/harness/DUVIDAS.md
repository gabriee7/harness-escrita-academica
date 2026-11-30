# Dúvidas que sempre viram pergunta

Estes pontos dependem do usuário, da instituição, do orientador ou da revista. O Claude não decide sozinho: pergunta, oferece opções quando houver e indica palavras-chave e links para o usuário pesquisar. A resposta fica registrada em `harness/perfil.json` (campo `respostas`) ou no `DECISOES.md` do trabalho.

## 0. Caso e estado da escrita

Perguntado antes de tudo, para adaptar o resto do início ao ponto em que o usuário está.

| Pergunta | Opções comuns | O que muda |
|---|---|---|
| Em que ponto está o trabalho? | não comecei; tenho projeto ou proposta aprovada (por exemplo, TCC 1); tenho capítulos escritos fora do LaTeX; já escrevo em LaTeX; está quase pronto; estou revisando para a banca ou para o orientador | Sem nada: modelo do harness. Projeto aprovado: ele entra como base e as mudanças em relação a ele são declaradas (CON-05). Fora do LaTeX: conversão. Já em LaTeX: instalar sem modelo, na pasta existente. Revisão: skill `acad-revisao` depois do início. |
| Você tem o texto em andamento num arquivo? Se tiver, me passe o caminho completo (ou copie o arquivo para a pasta do trabalho). | PDF; Word (`.docx` ou `.doc`); LibreOffice (`.odt`); Markdown; pasta LaTeX; ZIP do Overleaf; Google Docs (baixar como `.docx`); não tenho | O Claude lê o arquivo, mostra um resumo do que encontrou (capítulos, figuras, tabelas, referências) e propõe a conversão para LaTeX (skill `acad-conversao`) |
| Onde estão os demais arquivos (figuras, dados, referências, PDF anotado pelo orientador)? | caminho da pasta; repositório Git; nenhum | Define a pasta do trabalho e o que entra na conversão |
| Há indicações do orientador pendentes? | sim (pedir o arquivo, o PDF anotado ou o texto); não | Viram a primeira lista de tarefas, uma a uma, em DE/PARA |
| Há prazo de entrega ou de defesa? | data; não sei | Ajuda a priorizar; não entra no texto |
| Quem mais escreve ou revisa? | só o autor; coautores; orientador direto no arquivo | Cuidado com versões e branches (GIT-05) |
| O trabalho tem dados, experimentos ou entrevistas? | sim; não | Dispara a seção 6 (evidências) |

## 1. Tipo de trabalho e norma

| Pergunta | Opções comuns | Pesquisar |
|---|---|---|
| Qual é o tipo de documento? | artigo; TCC; monografia de especialização; dissertação; tese; relatório técnico; projeto de pesquisa | "tipos de trabalhos acadêmicos ABNT NBR 14724" |
| Qual norma vale? | ABNT; manual da biblioteca da instituição; modelo da revista ou do evento (SBC, IEEE, ACM, Springer) | "manual de normalização <sigla da instituição> biblioteca"; "template LaTeX <nome do evento ou revista>" |
| A instituição tem modelo LaTeX próprio? | sim (pedir o arquivo ou o link); não (usar um modelo do harness) | "modelo LaTeX TCC <sigla da instituição>"; "abntex2 <sigla da instituição>" |
| A instituição, o curso ou o programa tem documento próprio de especificação do trabalho? Muitos seguem a ABNT com particularidades. | manual de normalização; regulamento de TCC; guia da biblioteca; não tem; não sei (skill `acad-instituicao`, ABN-09) | "manual de normalização de trabalhos acadêmicos <sigla da instituição>"; "regulamento TCC <curso> <sigla da instituição>" |
| Qual idioma do texto e do resumo em língua estrangeira? | português com abstract; inglês com resumo | regra do curso ou do programa |

Normas ABNT mais usadas (o usuário confere a edição vigente; o texto das normas é pago):

- NBR 14724: trabalhos acadêmicos (estrutura e apresentação);
- NBR 6023: referências;
- NBR 10520: citações;
- NBR 6024: numeração progressiva das seções;
- NBR 6027: sumário;
- NBR 6028: resumo;
- NBR 6022: artigo em publicação periódica;
- NBR 15287: projeto de pesquisa.

Links: catálogo da ABNT (https://www.abntcatalogo.com.br), abnTeX2 (https://www.abntex.net.br e https://github.com/abntex/abntex2), CTAN (https://ctan.org/pkg/abntex2, https://ctan.org/pkg/biblatex-abnt).

## 1a. Área do conhecimento (ABN-10)

| Pergunta | Opções | O que muda |
|---|---|---|
| Qual é a área do trabalho? | computação, engenharias e exatas; saúde; biológicas, agrárias e ambientais; humanas e sociais; Direito; História, Filosofia e Letras; sociais aplicadas; arquitetura, artes e design; outra | Carrega o perfil de área (`harness/areas/`): sistema de citação sugerido, estrutura textual, tipos de evidência, diretrizes de relato, ética e figuras típicas. O DE/PARA do perfil é mostrado antes de gravar. |

## 1b. Preferências de estilo (nível E, todas desligadas por padrão)

| Pergunta | Opções (seleção múltipla) | Conflitos |
|---|---|---|
| Quer ligar alguma preferência de estilo? | ESC-01 sem `--`; ESC-02 sem travessão; ESC-03 sem nota de rodapé explicativa; ESC-05 não anunciar o raciocínio; EVI-09 sem datas de execução; nenhuma | ESC-03 não combina com citação em nota (Direito, História); ESC-02 não combina com áreas em que o travessão é pontuação usual; EVI-09 não vale para datas que são conteúdo |

## 2. Identificação

| Pergunta | Observação |
|---|---|
| Título e subtítulo exatos | Confirmar a grafia; a mesma em capa, folha de rosto, aprovação e metadados (ABN-03). |
| Nome do autor como deve aparecer | Nome completo, sem abreviar, salvo regra da instituição. |
| Instituição, centro, departamento, curso | Denominação oficial do curso: "nome oficial do curso <instituição> projeto pedagógico". |
| Cidade e ano | Os da entrega. |
| Orientador e coorientador, com titulação | Prof. Dr., Profa. Dra., Prof. Me. |
| Membros da comissão, com titulação e instituição | Pedir também como a instituição chama a comissão ("banca" ou "comissão examinadora"). |
| Data de aprovação | Em branco para preencher à mão ou já preenchida. |

## 3. Elementos opcionais

| Pergunta | Observação |
|---|---|
| Dedicatória, agradecimentos, epígrafe? | Texto do autor (ABN-05). |
| Listas de figuras, tabelas, quadros, siglas, símbolos? | Só as que o trabalho usa. |
| Glossário, apêndices, anexos, índice? | Apêndice é do autor; anexo é de terceiros. |
| Ficha catalográfica? | Normalmente feita pela biblioteca; perguntar se entra e quando. |

## 4. Citação e referências

| Pergunta | Opções | Pesquisar |
|---|---|---|
| Sistema de citação | ABNT autor-data, "(SILVA, 2020)"; ABNT numérico, "[1]"; ABNT em nota de rodapé; APA; Vancouver; Chicago; IEEE; estilo da revista | NBR 10520; "APA 7 citação"; "Vancouver ICMJE"; manual do curso |
| Ferramenta | abntex2cite (bibtex); biblatex-abnt (biber); natbib com lista ABNT escrita à mão; biblatex com `style=apa` ou `style=vancouver`; estilo da revista | "abntex2cite alf"; "biblatex-abnt exemplo"; "biblatex-apa"; "biblatex-vancouver" |
| Citação direta longa tem regra própria na instituição? | recuo de 4 cm, letra menor, espaço simples (ABNT); outra | manual do curso |
| Onde estão as referências que o usuário já tem? | arquivo `.bib`; Zotero ou Mendeley (exportar `.bib`); lista no documento de partida | "exportar BibTeX Zotero" |

## 5. Documento de partida

| Pergunta | Opções |
|---|---|
| Existe material para converter? | `.docx`; `.pdf`; `.md`; anotações; nada (começar do modelo) |
| A conversão preserva o texto como está? | sim, só converter; converter e listar o que precisa de revisão |
| Existem figuras e tabelas no original? | extrair as imagens; refazer em TikZ; manter como captura |

## 6. Evidências

| Pergunta | Opções |
|---|---|
| O trabalho terá pacote de evidências? | sim; não; só para os resultados |
| Que tipo de dado o trabalho produz? | execução de software ou experimento; questionário; entrevista; estudo de caso; revisão de literatura; análise documental |
| Há participantes humanos? | Se sim: termo de consentimento, anonimização, comitê de ética ("Plataforma Brasil comitê de ética pesquisa"; "LGPD pesquisa acadêmica anonimização"). |
| Há experimento que só pode rodar uma vez? | Registrar o comando proibido em `comandos_proibidos` do perfil. |
| Onde ficam os dados que identificam pessoas (gravações, transcrições, questionários com nome, prontuários)? | Listar a pasta em `dados_sensiveis` antes de qualquer leitura; o Claude não lê esses dados (EVI-14); a anonimização é feita pelo usuário. |

## 7. Uso de inteligência artificial

A declaração é opcional e decidida pelo usuário (ABN-08, skill `acad-instituicao`). Se ele não quiser e a instituição não exigir, nada é feito. Se ele fornecer o PDF ou o link do documento da instituição, o Claude lê e propõe o texto conforme o documento.

| Pergunta | Pesquisar |
|---|---|
| O trabalho terá declaração de uso de IA? | sim; não; quero saber se a instituição exige |
| A instituição tem política, portaria ou resolução sobre uso de IA em trabalhos acadêmicos? | "política uso de inteligência artificial <sigla da instituição>"; "resolução inteligência artificial trabalhos acadêmicos <sigla da instituição>" |
| Onde a declaração entra? | apêndice; seção da metodologia; folha própria; modelo de declaração da instituição |
| Quais ferramentas, versões, modelos e finalidades declarar? | O usuário confirma cada item (ABN-08). |
| Como foi o acesso e que dados foram submetidos? | Conta pessoal ou institucional; dados pessoais ou confidenciais verificados antes. |

## 8. Versionamento e publicação

| Pergunta | Opções |
|---|---|
| O Git já está instalado e a pasta já é um repositório? | O Git é obrigatório: o histórico local é o que permite comparar versões e voltar atrás, mesmo sem publicar nada. Se a pasta não for repositório, criar (skill `acad-versionamento`). |
| Como você quer aparecer nos commits (nome e e-mail)? | Configurado só neste repositório; nunca inventado. |
| O trabalho vai ser publicado em algum lugar? | não, só local (padrão); GitHub ou GitLab privado; público; Overleaf |
| Qual branch usar? | Perguntar antes do primeiro commit. |
| Os arquivos do harness entram nos commits do trabalho? | não (`.git/info/exclude`); sim |

## 9. Entrega

| Pergunta | Opções | Pesquisar |
|---|---|---|
| A instituição exige formato específico para o depósito no repositório? | PDF/A (qual parte: 1b, 2b ou 3b); PDF comum; não sei | "repositório institucional <sigla da instituição> depósito PDF/A" |
| O orientador revisa no Word, no PDF ou no próprio LaTeX? | Word com controle de alterações; comentários no PDF; LaTeX ou Overleaf | |
| A instituição usa verificação de similaridade (antiplágio)? | sim; não; não sei | regulamento do curso |
| Precisa de ficha catalográfica e termo de autorização? | sim (feitos pela biblioteca); não | "ficha catalográfica <sigla da instituição> biblioteca" |
| O repositório exige PDF acessível (com marcação de estrutura)? | sim; não; não sei | "repositório institucional <sigla da instituição> acessibilidade PDF"; "LaTeX tagged PDF" |

## Como perguntar

Uma pergunta por decisão, com opções e a recomendada primeiro. Quando a resposta depender de documento que o Claude não tem (manual da instituição, edital, política de IA), indicar as palavras-chave acima e, se o usuário autorizar, fazer a busca na web (skill `acad-busca-web`).
