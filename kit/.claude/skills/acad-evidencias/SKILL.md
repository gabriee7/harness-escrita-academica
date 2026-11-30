---
name: acad-evidencias
description: Pacote de evidências do trabalho acadêmico. Pergunta se o usuário quer um, define como coletar conforme o tipo de pesquisa (software e experimento, questionário, entrevista, estudo de caso, revisão de literatura, análise documental), organiza pastas numeradas, diário e hashes SHA-256, e mantém tudo congelado. Use no início do trabalho, antes de qualquer coleta de dados e quando um número do texto precisar de comprovação.
---

# Evidências

Regras: `harness/REGRAS.md`, seção EVI. Perguntas: `harness/DUVIDAS.md`, seção 6.

## 1. Perguntar

Antes de propor qualquer estrutura, pergunte (uma decisão por vez):

1. O trabalho terá pacote de evidências? (sim; não; só para os resultados)
2. Que tipo de dado ele produz? (tabela abaixo)
3. Há participantes humanos? Se sim, há termo de consentimento e aprovação de comitê de ética?
4. Há procedimento que só pode rodar uma vez? Qual comando ou etapa deve ficar proibido de repetir?
5. Onde o pacote fica? (pasta fora do repositório do texto é o recomendado; nunca dentro de `harness/`)

## 2. O que coletar por tipo de pesquisa

| Tipo | Coletar | Cuidados | Pesquisar |
|---|---|---|---|
| Software, experimento, benchmark | versão do código (commit), ambiente (sistema, versões), comando exato, saídas brutas, códigos de saída, logs, tempos medidos | rodar sobre commit limpo; saída congelada nunca reexecutada; análise pré-registrada antes de abrir os dados | "reproducible research artifact evaluation"; "ACM artifact badging" |
| Questionário | instrumento aplicado (versão final), respostas exportadas sem identificação, data de abertura e fechamento no pacote (não no texto), critérios de exclusão | anonimizar antes de entrar no pacote; consentimento | "questionário pesquisa acadêmica consentimento livre e esclarecido"; "LGPD anonimização pesquisa" |
| Entrevista | roteiro, termo de consentimento, transcrições anonimizadas, códigos da análise | áudio original fora do pacote público; trechos citados conferem com a transcrição | "análise temática Braun Clarke"; "transcrição entrevista anonimização" |
| Estudo de caso | protocolo do caso, documentos coletados (ou referência a eles), registro de observação, cadeia de evidências | autorização da organização; dados confidenciais fora do pacote | "Yin estudo de caso protocolo cadeia de evidências" |
| Revisão de literatura | protocolo, bases consultadas, strings de busca, resultados exportados, planilha de triagem com critérios de inclusão e exclusão, fluxo PRISMA | registrar a data da busca no pacote; versão das bases | "PRISMA 2020 fluxograma"; "Kitchenham systematic literature review guidelines" |
| Laboratório (Biologia, Química, Farmácia, Engenharias) | caderno de laboratório digitalizado, protocolos e versões, registros de amostras e lotes, calibração de equipamentos, planilhas brutas exportadas do equipamento, saídas estatísticas | dado bruto nunca sobrescrito; unidade e incerteza de medida; autorização SisGen ou CEUA quando houver | "caderno de laboratório boas práticas"; "ARRIVE guidelines" |
| Pesquisa clínica ou em saúde | protocolo aprovado, parecer do CEP, registro do ensaio, termos de consentimento (guardados fora do pacote público), banco anonimizado, plano de análise estatística, saídas do programa estatístico | anonimização antes de qualquer cópia; diretriz de relato da área (CONSORT, STROBE, PRISMA, CARE) | "Plataforma Brasil"; "ReBEC"; "EQUATOR Network" |
| Trabalho de campo e etnografia | diário de campo, registros de observação, fotografias e áudios com autorização, mapas e croquis, termo de anuência do local | identidade de participantes protegida; material sensível fora do pacote público | "diário de campo etnografia"; "Resolução CNS 510/2016" |
| Fontes de arquivo e históricas | lista de documentos com acervo, fundo, série, código e data de consulta; fotografias dos documentos quando o acervo permitir; transcrições | regras de reprodução do acervo; direito autoral | "referência documento de arquivo ABNT"; "transcrição paleográfica normas" |
| Pesquisa jurídica | legislação e jurisprudência com tribunal, processo, relator, data de julgamento e data de acesso; buscas nos sistemas dos tribunais com termos e filtros usados | versão da norma vigente na data analisada | "pesquisa de jurisprudência metodologia"; "NBR 6023 jurisprudência" |
| Projeto, criação, artes | processo de criação (esboços, versões), pranchas, fotografias de maquetes e protótipos, partituras, registros de apresentação | autorização de imagem e direito autoral de obras de terceiros | "memorial descritivo processo criativo"; "licença Creative Commons obra" |
| Análise documental ou de repositórios públicos | lista de fontes com endereço e versão (commit, DOI, data de acesso), critérios de seleção, saídas da extração | não copiar material de terceiros quando a licença não permitir | "mining software repositories sampling"; "dataset versioning DOI Zenodo" |

## 2b. Dados sensíveis (EVI-14)

Gravações, transcrições sem anonimização, questionários com nome, prontuários e qualquer dado que identifique uma pessoa ficam numa pasta própria (por exemplo, `dados-brutos/`), listada em `dados_sensiveis` no perfil e no `.gitignore`. A partir daí:

- o hook bloqueia a leitura, a listagem, a edição e os comandos que mencionem essa pasta;
- o loop não copia essa pasta para a compilação;
- a anonimização é feita pelo usuário, fora da sessão do Claude (à mão ou com um script que ele roda); o Claude pode escrever o script de anonimização a partir de um exemplo com dados inventados, sem ver os dados reais;
- só o resultado anonimizado, em outra pasta, é lido pelo Claude e entra no pacote de evidências.

Lembrar o usuário de que o conteúdo lido pelo Claude é processado pelo serviço do modelo; por isso dado identificável nunca é aberto na sessão.

## 2a. Ética em pesquisa (EVI-13)

Perguntar o que se aplica e registrar o número do parecer ou do cadastro no pacote e, quando exigido, no texto:

| Caso | Órgão ou documento | Pesquisar |
|---|---|---|
| Pesquisa com seres humanos (questionário, entrevista, dados de saúde, observação) | Comitê de Ética em Pesquisa pela Plataforma Brasil; termo de consentimento livre e esclarecido | "Plataforma Brasil submissão"; "Resolução CNS 466/2012"; "Resolução CNS 510/2016" |
| Pesquisa com animais | Comissão de Ética no Uso de Animais (CEUA) da instituição | "CEUA <sigla da instituição>"; "CONCEA" |
| Patrimônio genético ou conhecimento tradicional associado | cadastro no SisGen | "SisGen cadastro de acesso" |
| Coleta de material biológico em unidade de conservação | autorização SISBIO | "SISBIO autorização" |
| Ensaio clínico | registro (por exemplo, ReBEC) | "ReBEC registro" |
| Imagem ou voz de pessoas | termo de autorização de uso de imagem e voz | "termo de autorização de uso de imagem pesquisa" |
| Obras de terceiros reproduzidas | permissão do titular ou licença | "Lei 9.610/1998 direito autoral citação" |
| Dados pessoais | LGPD: anonimização, base legal, guarda | "LGPD pesquisa acadêmica" |

O Claude não decide se o trabalho precisa de parecer: aponta os casos e pergunta.

## 3. Estrutura

```
<pacote>/
  README.md          o que é o pacote e como conferir
  DIARIO.md          uma linha por procedimento: o que, base no plano, evidência, resultado
  SHA256SUMS.txt     hash de todos os arquivos
  01_<procedimento>/
  02_<procedimento>/
```

Comandos:

```
python -X utf8 harness/evidencias.py criar <pacote>
python -X utf8 harness/evidencias.py nova-coleta <pacote> "<nome curto>"
python -X utf8 harness/evidencias.py hashes <pacote>
python -X utf8 harness/evidencias.py conferir <pacote>
```

Depois de congelar, acrescente o caminho do pacote a `somente_leitura` no perfil (com aprovação do usuário). A partir daí o hook bloqueia qualquer escrita nele.

## 4. No texto

- No texto vai o fato e o arquivo que o comprova ("conforme `02_coleta/saida.json`"), nunca como a coleta foi feita (EVI-10).
- Sem datas ou durações de execução (EVI-09).
- Todo número do texto confere com a evidência; números repetidos entre capítulos são iguais (CON-01).
- Um apêndice descreve o pacote: pastas, diário, hashes e como verificar (EVI-12).
