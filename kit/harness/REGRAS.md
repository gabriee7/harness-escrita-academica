# Regras do harness

Catálogo único do que fazer e do que não fazer na escrita de um trabalho acadêmico com o harness, em qualquer área do conhecimento. As skills e o `CLAUDE.md` remetem a estes identificadores. As regras vieram da escrita real de uma monografia, das revisões de orientação ao longo dela e da adaptação para outras áreas.

## Índice

| Seção | Assunto | Skill principal |
|---|---|---|
| PAP | papéis, aprovação, DE/PARA, modo restrito | `acad-fluxo` |
| FON | LaTeX como fonte, PDF só para leitura | `acad-fluxo` |
| ESC | escrita, citação direta, estilo opcional | `acad-estilo` |
| CON | conteúdo, argumento, diretrizes de relato, originalidade | `acad-revisao` |
| EVI | evidências, ética, dados sensíveis | `acad-evidencias` |
| ABN | estrutura, normas, instituição, área, IA | `acad-abnt`, `acad-instituicao` |
| CIT | sistemas de citação e referências | `acad-citacao` |
| FIG | figuras, tabelas, quadros | `acad-figuras` |
| DIA | loop de diagramação | `acad-diagramacao` |
| ENT | entrega | `acad-entrega` |
| GIT | versionamento local e publicação | `acad-versionamento` |
| ORQ | orquestrador e subagentes | `acad-fluxo` |
| RES | respostas ao usuário | `acad-fluxo` |

## Níveis

| Nível | Significado | Quem decide |
|---|---|---|
| **N** (norma) | Vem da ABNT, da norma da instituição, da revista ou da ética em pesquisa. Vale sempre; a norma da instituição prevalece sobre a ABNT. | A norma; dúvida vira pergunta |
| **B** (boa prática) | Ligada por padrão porque protege a qualidade e o controle do usuário. Pode ser desligada pelo usuário, com o motivo registrado no perfil. | Usuário |
| **E** (estilo) | Preferência de estilo que veio do trabalho de origem. Desligada por padrão; é ligada se o usuário escolher ou se o perfil da área sugerir e ele confirmar. | Usuário |

As regras de estilo e as que variam por área são controladas em `harness/perfil.json` (campo `regras_texto`) e pré-ajustadas pelos perfis de área em `harness/areas/` (ABN-10). Coluna **Aplicação**: **hook** é bloqueio ou confirmação automática, **loop** é o loop de diagramação e **skill** é instrução.

## PAP: papéis

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| PAP-01 | B | O usuário decide o conteúdo: texto, estrutura, argumentos, números, citações, figuras que entram, mensagens de commit. | skill `acad-fluxo` |
| PAP-02 | B | O Claude cuida da diagramação, propõe figuras, faz buscas na web, organiza evidências quando pedido e roda o loop de verificação. Não redige nem reescreve conteúdo por conta própria. | `CLAUDE.md` |
| PAP-03 | B | Toda mudança de palavras passa por DE/PARA e aprovação explícita, inclusive a que só serve para o texto caber na página. | hook (confirmação), skill `acad-fluxo` |
| PAP-04 | B | Dúvida sobre norma, área, instituição ou intenção do autor vira pergunta, com palavras-chave e links para o usuário pesquisar. Nunca se resolve por suposição. | skill `acad-fluxo` |
| PAP-05 | B | Aplicar exatamente o que foi aprovado. Qualquer ajuste extra vira nova proposta. | skill `acad-fluxo` |
| PAP-07 | N | Modo restrito: quando a instituição proibir texto gerado por IA, ou o usuário pedir (`modo_restrito` no perfil), o Claude não propõe redação nenhuma (nem tradução, agradecimentos ou reformulação). Só diagrama, aponta problemas, pergunta e aplica texto ditado pelo usuário, palavra por palavra. | `CLAUDE.md`, skills `acad-fluxo`, `acad-instituicao` |
| PAP-08 | B | Aprovação em lote: depois que o usuário aprova uma lista de DE/PARA, o Claude grava `harness/saida/aprovacao.json`; a gravação pede a confirmação do usuário com o resumo do lote, e as edições que correspondem aos itens aprovados deixam de pedir confirmação uma a uma por até duas horas. As regras de bloqueio continuam valendo. | hook, skill `acad-fluxo` |
| PAP-09 | N | O autor é o revisor final e o único responsável pelo trabalho: lê e confere tudo o que foi escrito ou alterado. O Claude nunca declara o trabalho "pronto", "correto" ou "aprovado"; relata o que foi verificado e o que falta o autor conferir. O aviso de `harness/AVISO.md` é mostrado e confirmado na primeira sessão. | `CLAUDE.md`, skill `acad-inicio` |
| PAP-06 | B | Toda proposta e todo relatório de modificação usam o formato DE/PARA: arquivo e local, trecho atual (DE) e trecho novo (PARA), completos. Ao fim de cada rodada, a tabela DE/PARA gerada por `harness/rodada.py de-para`, que compara com a cópia guardada antes da rodada, para o usuário ver exatamente o que mudou, também pelo aplicativo ou pelo celular. Em conversões grandes, resumo por seção na conversa e o DE/PARA completo em `harness/saida/de_para.md`. | skill `acad-fluxo`, `harness/rodada.py` |

## FON: fonte e saída

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| FON-01 | B | O documento é sempre escrito em LaTeX. Word, PDF, Markdown ou anotações de partida são convertidos para LaTeX no início. | skills `acad-inicio`, `acad-conversao` |
| FON-02 | B | O PDF é só para leitura. Nunca se edita o PDF; toda correção é feita no `.tex` e o PDF é gerado de novo. Versões em outro formato (por exemplo, `.docx` para o orientador) são derivadas do LaTeX (ENT-02). | `CLAUDE.md` |
| FON-03 | B | O PDF é compilado numa cópia limpa, fora da pasta de trabalho, com todas as passadas (LaTeX, bibliografia, LaTeX, LaTeX). | loop |
| FON-04 | B | Cada PDF gerado é entregue ao usuário (no aplicativo, quando houver como enviar arquivo; senão, pelo caminho completo), com o número de páginas e o resultado da verificação. Nome sugerido: `<trabalho>_<commit>.pdf`. | skill `acad-fluxo` |
| FON-05 | B | Edição em `.tex` com a ferramenta de edição ou com script gravado em arquivo que confere que o trecho antigo aparece exatamente uma vez. Nada de `sed` ou heredoc com barra invertida, que corrompem comandos LaTeX. Antes de edição por script, `harness/rodada.py iniciar`; o loop revisa o resultado (DIA-08). | skill `acad-fluxo` |

## ESC: escrita

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| ESC-01 | E | Sem `--` no texto nem nos comentários do `.tex`; intervalo vira "entre X e Y"; opção de linha de comando vai como `-{}-opcao`. O `--` do TikZ é código e fica. Perfil: `proibir_traco_duplo`. | hook, quando ligada |
| ESC-02 | E | Sem travessão (— ou –) no texto e nas respostas; usar vírgula, dois-pontos, ponto ou parênteses. Não serve para áreas em que o travessão é pontuação usual (Letras, diálogos transcritos). Perfil: `proibir_travessao`. | hook, quando ligada |
| ESC-03 | E | Sem nota de rodapé explicativa; a informação vai para o corpo. Fica sempre desligada quando o sistema de citação é em nota (CIT-07). Perfil: `proibir_footnote`. | hook, quando ligada |
| ESC-04 | B | Escrita humana, sem marcas de texto gerado: no português, "X, e não Y"; "não apenas… mas também"; "vale ressaltar", "é importante destacar", "nesse contexto", "crucial", "robusto"; três adjetivos em sequência; parágrafos seguidos abertos do mesmo jeito. Lista por idioma no perfil (`expressoes_por_idioma`). | hook (confirmação), skill `acad-estilo` |
| ESC-05 | E | Não anunciar o raciocínio ("por que X", "como se conectam", "vejamos agora"); a ligação fica implícita nos conectivos. | skill `acad-estilo`, quando ligada |
| ESC-06 | B | Estilo claro e sem rodeios, no registro da área. Frase longa que exige releitura é dividida; termo definido antes do primeiro uso; lista numerada dentro de parágrafo corrido vira lista ou frases separadas; conceito abstrato ganha um exemplo concreto. | skill `acad-revisao` |
| ESC-07 | B | Equação seguida da leitura em linguagem natural do que cada termo significa no trabalho. O mesmo símbolo nunca designa duas coisas. | skill `acad-revisao` |
| ESC-08 | B | Nada duplicado: o mesmo conteúdo não aparece em dois lugares. Repetições intencionais (questões de pesquisa retomadas na conclusão) ficam. | `harness/duplicatas.py`, skill `acad-revisao` |
| ESC-09 | B | Terminologia uniforme: um conceito, um nome, no texto inteiro, nas tabelas e nas figuras. | skill `acad-revisao` |
| ESC-10 | B | Tempo verbal coerente: o que foi planejado e feito no passado; resumo e abstract refletem os resultados finais e se correspondem. | skill `acad-revisao` |
| ESC-11 | N | Siglas definidas no primeiro uso e listadas na lista de siglas; símbolos na lista de símbolos. | skill `acad-abnt` |
| ESC-12 | B | Remissão a parte do próprio trabalho com o nome certo: "Capítulo" para o nível 1, "Seção" ou "Subseção" para os demais, conforme o padrão adotado. | skill `acad-estilo` |
| ESC-13 | N | Citação direta: curta (até três linhas) entre aspas no parágrafo; longa (mais de três linhas) em bloco com recuo de 4 cm, letra menor, espaço simples e sem aspas; sempre com a página (ou a localização equivalente); supressão com `[...]`, destaque com "grifo nosso" ou "grifo do autor". A norma da instituição prevalece. | skills `acad-estilo`, `acad-citacao` |
| ESC-14 | B | Idioma do trabalho registrado no perfil (`idioma`); hifenização, nomes dos elementos e filtro de expressões seguem esse idioma. | skill `acad-inicio`, hook |

## CON: conteúdo e argumento

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| CON-01 | B | Cada afirmação tem evidência ou fonte. Número no texto confere com a fonte de dados; números repetidos em capítulos diferentes são iguais. | skill `acad-revisao` |
| CON-02 | B | Nenhuma conclusão afirma mais do que os resultados ou as fontes sustentam. "Previu avaliar" não é "avaliou"; um caso isolado não demonstra eficácia. | skill `acad-revisao` |
| CON-03 | B | Limitações (e ameaças à validade, nas pesquisas empíricas) cobrem desvios do plano, decisões tomadas depois de ver os dados e tudo o que reduz o alcance dos resultados. | skill `acad-revisao` |
| CON-04 | B | Quando a estrutura tiver capítulo ou seção de resultados, resultado obtido (número observado, tabela de execução, captura, exemplo real, contagem) entra só nele e os outros capítulos remetem por `\ref`; interpretação vai para a discussão. Em estruturas sem esse capítulo (ensaio, análise teórica), a regra não se aplica. | skill `acad-estilo` |
| CON-05 | B | O que já estava aprovado numa fase anterior (projeto, qualificação, TCC 1) fica onde está. Toda mudança em relação a ela (objetivo, questão, etapa, método) é declarada e justificada no texto. Para decidir, compare com a versão anterior, não pela leitura. | skill `acad-revisao` |
| CON-06 | B | Antes de uma métrica ou de um indicador, defina o universo em que ele é calculado. | skill `acad-revisao` |
| CON-07 | B | Lacuna e pergunta (ou objetivo) de pesquisa aparecem uma vez na introdução, que começa pelo problema concreto, passa pelo que já existe e chega à pergunta. | skill `acad-revisao` |
| CON-08 | B | Subseção de resultado abre pelo resultado. | skill `acad-revisao` |
| CON-09 | B | Contradição entre capítulos (o que foi ou não foi feito, avaliado ou publicado) é achado grave e vira pergunta ao usuário. | skill `acad-revisao` |
| CON-10 | N | Pesquisa empírica segue a diretriz de relato da área quando houver (CONSORT, STROBE, PRISMA, COREQ, SRQR, ARRIVE, CARE, entre outras); resultados estatísticos com o teste usado, a estatística, o valor de p exato, o intervalo de confiança e o tamanho de efeito. | skill `acad-revisao` |
| CON-11 | N | Originalidade: toda ideia, dado ou trecho alheio tem referência; citação direta com aspas ou bloco e página; paráfrase também referenciada; reaproveitamento de trabalho próprio anterior é declarado. | skill `acad-revisao`, `acad-entrega` |

## EVI: dados, evidências e ética

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| EVI-01 | B | No início do trabalho, perguntar se o usuário quer um pacote de evidências e como coletar, conforme o tipo de pesquisa e a área. | skill `acad-evidencias` |
| EVI-02 | B | Pastas de evidência, dados brutos e repositórios de terceiros são somente leitura depois de congelados. | hook (perfil `somente_leitura`) |
| EVI-03 | B | Coleta congelada nunca é editada. Uma coleta nova cria uma pasta nova. | skill `acad-evidencias` |
| EVI-04 | B | Todo arquivo do pacote tem hash SHA-256 registrado num `SHA256SUMS.txt` na raiz, verificável com `sha256sum -c`. | `harness/evidencias.py` |
| EVI-05 | B | Cada procedimento tem uma linha no diário do pacote: o que foi feito, a base no plano do trabalho, a evidência e o resultado. | skill `acad-evidencias` |
| EVI-06 | B | Experimento que só podia rodar uma vez não é executado de novo, nem para "conferir" um número. Os números vêm das saídas congeladas. | hook (perfil `comandos_proibidos`) |
| EVI-07 | B | Material de terceiros (repositório, base pública, acervo, legislação, documento) é registrado pelo endereço e pela versão (commit, DOI, edição, data de acesso), sem cópia para o pacote quando a licença não permitir. | skill `acad-evidencias` |
| EVI-08 | N | Dado pessoal de participante é anonimizado antes de entrar no pacote, conforme a LGPD e o termo de consentimento. | skill `acad-evidencias` |
| EVI-09 | E | Sem datas, horas ou durações de execução de procedimentos no texto, nas tabelas e nas figuras; o texto descreve a ordem das etapas. Não se aplica a datas que são conteúdo (leis, fatos históricos, períodos de coleta exigidos pela diretriz de relato). Perfil: `padroes_de_data_execucao`. | hook (confirmação), quando ligada |
| EVI-10 | B | Bastidores da coleta (tentativas descartadas, arquivos de controle) ficam no pacote de evidências, não no texto. No texto vai o fato e o arquivo ou a fonte que o comprova. | skill `acad-estilo` |
| EVI-11 | B | Tabela e figura de dados são geradas por script ou exportadas do programa de análise a partir dos dados, sem transcrição manual de números. | skill `acad-figuras` |
| EVI-12 | B | O pacote é descrito num apêndice: a organização das pastas, o diário, os hashes e como verificar. | skill `acad-evidencias` |
| EVI-14 | N | Dados identificáveis de participantes (gravações, transcrições sem anonimização, questionários com nome, prontuários) ficam em pastas listadas em `dados_sensiveis` no perfil. O Claude não lê, não lista e não copia essas pastas; elas ficam fora do Git e da compilação. A anonimização é feita pelo usuário, fora da sessão; só o resultado anonimizado é lido. | hook (leitura, edição e comando) |
| EVI-13 | N | Ética em pesquisa conforme o caso: seres humanos (Comitê de Ética em Pesquisa, Plataforma Brasil, termo de consentimento); animais (CEUA); patrimônio genético e conhecimento tradicional (SisGen); ensaio clínico (registro, por exemplo no ReBEC); uso de imagem e voz (autorização); obras de terceiros (direito autoral). O número do parecer ou do registro é informado no texto quando exigido. | skill `acad-evidencias` |

## ABN: estrutura e normas

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| ABN-01 | N | Seguir a norma indicada pelo usuário (ABNT, norma da instituição, modelo da revista). O modelo da instituição prevalece sobre a regra geral. | skill `acad-abnt` |
| ABN-02 | N | Ordem dos elementos pré-textuais (trabalho acadêmico ABNT): capa, folha de rosto, folha de aprovação, dedicatória, agradecimentos, epígrafe, resumo, abstract, listas (ilustrações, tabelas, siglas, símbolos), sumário. Os opcionais só entram se o usuário quiser. | skill `acad-abnt` |
| ABN-03 | N | Nome oficial do curso, da instituição e do título idêntico na capa, na folha de rosto, na folha de aprovação e nos metadados do PDF (`pdftitle`, `pdfsubject`, `pdfauthor`). | skill `acad-abnt` |
| ABN-04 | N | Folha de aprovação: nome e titulação de cada membro conforme o usuário informar (Prof. Dr., Profa. Dra.); instituição abaixo do nome; o rótulo da comissão ("Banca examinadora" ou "Comissão examinadora") e a data de aprovação seguem a instituição. A data fica em branco para preenchimento à mão, salvo pedido contrário. | skill `acad-abnt` |
| ABN-05 | B | Agradecimentos e dedicatória são texto do autor. O Claude pode propor redação, mas nomes, títulos e cada frase são confirmados pelo usuário. | skill `acad-abnt` |
| ABN-06 | B | Remissão sempre por `\ref` e `\label`, nunca número digitado; `~` antes de `\ref` e de `\cite`. | skill `acad-estilo` |
| ABN-07 | N | Toda referência da lista é citada no texto, e toda citação está na lista. | skill `acad-citacao` |
| ABN-08 | B | Declaração de uso de inteligência artificial é decisão do usuário. Perguntar se o trabalho terá a declaração e se a instituição tem documento que regule o uso de IA. Se o usuário fornecer o PDF ou o link, ler e propor o texto conforme esse documento; se não houver documento, propor só se ele quiser; se ele não quiser, não fazer nada. Cada frase é confirmada pelo usuário. | skill `acad-instituicao` |
| ABN-09 | N | Perguntar no início se a instituição, o curso ou o programa tem documento próprio de especificação do trabalho. Se houver, ler, registrar as particularidades em `harness/NORMAS_INSTITUICAO.md` e aplicá-las; elas prevalecem sobre a ABNT. Trecho ambíguo vira pergunta. | skill `acad-instituicao` |
| ABN-13 | B | Início em modo essencial: na primeira sessão, só o indispensável (estado da escrita, área, documento da instituição, sistema de citação, Git); o resto fica em `pendencias_inicio` no perfil e é perguntado quando o assunto aparecer, salvo se o usuário pedir o início completo. | skill `acad-inicio` |
| ABN-10 | B | Perguntar no início a área do conhecimento e aplicar o perfil de área correspondente (`harness/areas/`), mostrando em DE/PARA o que ele muda no perfil antes de gravar. | skill `acad-inicio`, `harness/aplicar_area.py` |
| ABN-11 | N | A estrutura textual segue o tipo de trabalho e a área: monografia clássica; IMRaD (introdução, métodos, resultados, discussão); ensaio ou análise teórica; TCC em formato de artigo; relatório de estágio; memorial; produto técnico ou tecnológico; projeto de arquitetura ou design com pranchas. Confirmar com a norma do curso. | skill `acad-abnt` |
| ABN-12 | N | Tabela (dados numéricos, bordas laterais abertas, conforme as normas de apresentação tabular do IBGE) é diferente de quadro (informação textual, fechado). Cada um tem sua lista e sua numeração. | skills `acad-abnt`, `acad-figuras` |

## CIT: citação e referências

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| CIT-01 | B | Só chaves que existem na bibliografia. | hook |
| CIT-02 | B | Referência nova só com aprovação do usuário, com a entrada completa proposta. | skill `acad-citacao` |
| CIT-03 | B | A referência só sustenta o que ela de fato diz. | skill `acad-citacao` |
| CIT-04 | B | Preferir fonte revisada por pares ou fonte primária da área (legislação, acervo, obra original). Preprint ou página técnica com versão publicada é trocado pela versão publicada, com o ano atualizado em todas as chamadas. | skill `acad-citacao` |
| CIT-05 | N | Página da web com "Disponível em" e "Acesso em", com a data da consulta (ou o equivalente do estilo adotado). | skill `acad-citacao` |
| CIT-06 | N | Um sistema de citação só, conforme a instituição, a área ou a revista: ABNT autor-data, ABNT numérico, ABNT em nota de rodapé, APA, Vancouver, Chicago, IEEE ou outro. Perfil: `citacao`. | skills `acad-inicio`, `acad-citacao` |
| CIT-07 | N | Citação em nota de rodapé (comum em Direito, História, Filosofia): primeira citação de uma obra com a referência completa; as seguintes podem usar as expressões da NBR 10520 (Id., Ibid., op. cit., loc. cit., apud) na mesma página ou conforme a instituição. Nesse sistema, `\footnote` é permitido (ESC-03 desligada). | skill `acad-citacao` |

## FIG: figuras, tabelas e quadros

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| FIG-01 | N | Toda ilustração, tabela e quadro é citado no texto antes de aparecer, com introdução e interpretação. | loop (alerta), skill `acad-figuras` |
| FIG-02 | N | Legenda acima do conteúdo, fonte abaixo ("elaboração própria" ou a origem). | skill `acad-figuras` |
| FIG-03 | B | Nenhuma figura entra sem proposta aprovada. | skill `acad-figuras` |
| FIG-04 | B | Captura de tela e fotografia nunca são cortadas nem têm o recorte reduzido para resolver diagramação. Dado pessoal ou pessoa identificável visível vira pergunta. | skill `acad-figuras` |
| FIG-05 | B | Nada sobreposto, nenhuma seta cruzando texto, letra legível no tamanho final (equivalente a 7 pt ou mais). Figura só é aprovada depois de vista renderizada. | loop, skill `acad-figuras` |
| FIG-06 | B | Figura desenhada em LaTeX: um arquivo por figura em `figuras/`, incluído com `\input`, sem `\usepackage` próprio, com as cores e a fonte do preâmbulo. | skill `acad-figuras` |
| FIG-07 | N | Figuras de outras áreas: gráficos de programas de análise (R, Python, SPSS, Stata, Excel) exportados em vetor (PDF ou SVG); mapas com fonte, escala, orientação e legenda; fotografias com autoria e autorização; obras e imagens de terceiros com permissão ou licença; estruturas químicas, partituras e teoremas com os pacotes próprios. | skill `acad-figuras` |

## DIA: diagramação

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| DIA-01 | B | Depois de toda edição, o loop de diagramação roda até não haver falhas, antes de encerrar a resposta. | hook (parada), loop |
| DIA-02 | B | Critérios de aceite: zero erros, zero referências ou citações indefinidas, nenhum `??`, nenhum Overfull acima do limiar, nenhuma palavra fora da margem, nenhuma sobreposição. | loop |
| DIA-03 | B | Nenhum nome de arquivo, caminho ou endereço partido no meio entre linhas; quebra só em separador (`/`, `.`, `_`, `-`). | loop (alerta) |
| DIA-04 | B | Espaço em branco grande só em fim de capítulo. Flutuante com `[htbp]` ou `[!htbp]`, nunca `[H]` para resolver posição. | loop (alerta), skill `acad-diagramacao` |
| DIA-05 | B | Páginas apontadas pelo loop são abertas e vistas antes de dar a diagramação por aprovada. | skill `acad-diagramacao` |
| DIA-06 | B | Correção de diagramação que exige mudar palavras, ordem de seções ou dividir tabela é pergunta ao usuário. | skill `acad-diagramacao` |
| DIA-08 | B | O loop revisa todos os `.tex` com as mesmas regras dos hooks (estilo ligado, citação inexistente, expressões, datas), confere referências não citadas e siglas, para pegar o que entrou por script ou por outra ferramenta. | loop |
| DIA-07 | B | Páginas em formato especial (paisagem, A3, pranchas, slides) ficam fora da checagem de margem e são sempre apontadas para inspeção visual. | loop |

## ENT: entrega

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| ENT-01 | N | Perguntar se a instituição exige PDF/A (ou outro formato) para o depósito no repositório; se exigir, gerar e validar. | skill `acad-entrega` |
| ENT-02 | B | Orientador que revisa no Word recebe uma versão `.docx` derivada do LaTeX, só para revisão. Os comentários e as alterações que voltarem viram propostas DE/PARA no LaTeX; o LaTeX continua sendo a fonte. | skill `acad-entrega` |
| ENT-03 | B | Opcional, só quando o usuário pedir: slides da defesa em LaTeX (beamer), com as mesmas regras de figuras e de texto, a partir do trabalho aprovado. A prioridade é a escrita; o Claude não oferece slides antes de o texto estar pronto para a banca. | skill `acad-entrega` |
| ENT-04 | N | Antes da entrega, conferir originalidade (CON-11) e lembrar o usuário de que a instituição pode usar software de verificação de similaridade. | skill `acad-entrega` |
| ENT-06 | N | Perguntar se o repositório da instituição exige PDF acessível (com marcação de estrutura); se exigir, tratar como o PDF/A, com validação e sem garantir o resultado antes de testar. | skill `acad-entrega` |
| ENT-05 | N | Versão final para depósito: correções pedidas pela banca aplicadas em DE/PARA, ficha catalográfica (quando a biblioteca exigir), termo de autorização de publicação, errata se houver. | skill `acad-entrega` |

## GIT: versionamento

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| GIT-01 | B | Commit só depois de o usuário aprovar a mensagem. Push só com outra aprovação, separada, dizendo a branch e os commits. | hook (confirmação) |
| GIT-02 | B | Nenhuma linha de atribuição ao Claude em commit ou pull request. | hook |
| GIT-03 | B | Mensagem no idioma do usuário, sem prefixo (`feat:`, `fix:`), nomeando o assunto novo; nunca "melhoria", "expansão", "clareza". Um assunto por commit. | skill `acad-fluxo` |
| GIT-04 | B | Push forçado nunca. | hook |
| GIT-05 | B | Trabalhar na branch indicada pelo usuário; não mexer em branch de outra pessoa ou de outra sessão. | skill `acad-versionamento` |
| GIT-06 | B | Todo trabalho fica num repositório Git local, mesmo que nunca seja publicado. Na primeira sessão, se não houver `.git`, o Claude propõe criar, com `.gitignore` do modelo. | skills `acad-inicio`, `acad-versionamento` |
| GIT-07 | B | Um commit por rodada aprovada, depois do loop e do DE/PARA; a rodada é fechada depois do commit. | skill `acad-versionamento` |
| GIT-08 | B | Nome e e-mail dos commits são os que o usuário informar, configurados só no repositório do trabalho. Comandos que descartam mudanças pedem confirmação; voltar versões é feito com `restore` ou `revert`, nunca com `reset --hard`. | hook, skill `acad-versionamento` |
| GIT-09 | B | Publicar (GitHub, GitLab, Overleaf) é opcional e só acontece a pedido do usuário. | skill `acad-versionamento` |

## ORQ: orquestração e subagentes

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| ORQ-01 | B | A sessão principal usa o modelo mais capaz disponível como orquestrador: entende o pedido, pergunta, monta o DE/PARA, decide o que delegar e confere tudo antes de relatar. | `CLAUDE.md`, skill `acad-fluxo` |
| ORQ-02 | B | Tarefas mecânicas e já aprovadas podem ir para subagente de menor custo (agente `acad-executor`). | skill `acad-fluxo` |
| ORQ-03 | B | Decisão de conteúdo, pergunta ao usuário e aprovação nunca são delegadas. | skill `acad-fluxo` |
| ORQ-04 | B | No retorno do subagente, o orquestrador confere cada DE/PARA no arquivo, confirma que nada além do pedido mudou, roda o loop de diagramação e confere as regras no que mudou. Erro ou excesso é corrigido ou desfeito antes do relato. | skill `acad-fluxo` |

## RES: respostas ao usuário

| ID | Nível | Regra | Aplicação |
|---|---|---|---|
| RES-01 | B | Português do Brasil com acentuação correta (ou o idioma do usuário), curto e direto. | `CLAUDE.md` |
| RES-02 | B | Resultado primeiro; uma pergunta de decisão no fim, se houver; detalhes só quando pedidos. | skill `acad-fluxo` |
| RES-03 | B | Dizer com clareza o que não foi feito, o que falhou e o que é suposição. | skill `acad-fluxo` |
| RES-04 | B | Quando o usuário pedir, mostrar o texto inteiro, não só o trecho alterado. | skill `acad-fluxo` |
| RES-05 | B | Informação pessoal do usuário (nome, e-mail, curso, instituição) não vai em consulta a serviço externo sem autorização. | skill `acad-busca-web` |
