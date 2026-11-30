# Harness de escrita acadêmica

Harness para escrever artigos, TCCs, monografias, dissertações e teses em LaTeX com o Claude Code, em qualquer área do conhecimento: computação e engenharias, saúde, biológicas, humanas e sociais, Direito, História, Filosofia e Letras, sociais aplicadas, arquitetura, artes e design.

- **O autor decide o conteúdo.** O Claude cuida da diagramação, propõe figuras, faz buscas na web, organiza evidências e roda um loop de verificação até o PDF não ter texto partido, sobreposto ou fora da margem.
- **O PDF é só para leitura**, gerado a cada rodada a partir do LaTeX.
- **Toda dúvida vira pergunta**, com palavras-chave e links para o autor pesquisar.

As regras vêm da escrita completa de uma monografia, do início à entrega à banca, e das revisões de orientação ao longo dela. Estão reunidas em [kit/harness/REGRAS.md](kit/harness/REGRAS.md).

## Comece aqui: prompt inicial

Se você nunca usou o harness, não precisa baixar nada antes. Instale o Claude Code (veja [docs/INSTALACAO.md](docs/INSTALACAO.md)), abra uma sessão na aba **Code** do Claude Desktop ou rode `claude` no terminal, em qualquer pasta, e cole o prompt abaixo:

```text
Quero usar o harness de escrita acadêmica deste repositório: https://github.com/gabriee7/harness-escrita-academica

1. Verifique se o Git está instalado. Se estiver, clone o repositório em ~/.claude/harness-academico
   (no Windows, %USERPROFILE%\.claude\harness-academico); se a pasta já existir, atualize com git pull.
   Se o Git não estiver instalado, baixe o ZIP do repositório (https://github.com/gabriee7/harness-escrita-academica/archive/refs/heads/main.zip)
   e extraia nessa mesma pasta.
2. Leia o CLAUDE.md do repositório e siga a seção "Primeiro uso": registre a skill harness-academico
   no meu perfil e me explique em poucas linhas como o harness funciona.
3. Siga a seção "Começar um trabalho": verifique o meu ambiente e me diga o que falta instalar;
   depois me pergunte, uma coisa de cada vez, o caso e o estado da minha escrita (em que ponto
   está o trabalho, onde estão os arquivos, se há indicações do orientador, se a instituição tem
   documento próprio de normas). Se eu tiver o texto em andamento em PDF ou Word, peça o arquivo,
   leia e me mostre um resumo antes de propor a conversão para LaTeX. Depois prepare a pasta do trabalho.

Peça minha autorização antes de instalar qualquer programa e antes de criar ou alterar arquivos
fora da pasta do harness. Responda em português, de forma curta.
```

Depois disso, em qualquer sessão nova do Claude Code, basta digitar `/harness-academico` para retomar.

O que acontece com esse prompt:

1. O Claude clona o harness numa pasta do seu perfil (`.claude/harness-academico`).
2. Registra a skill `harness-academico` em `.claude/skills/`, que aponta para essa pasta.
3. Verifica o ambiente e propõe a instalação do que faltar.
4. Pergunta o caso e o estado da sua escrita e decide o caminho: modelo novo, conversão de `.docx` ou `.pdf`, instalação numa pasta LaTeX que já existe, ou revisão.
5. Instala o kit na pasta do trabalho e pede que você abra uma sessão nela para dizer "iniciar trabalho".

## Do que você precisa

| Item | Obrigatório | Para quê |
|---|---|---|
| Conta Claude com acesso ao Claude Code (planos Pro, Max, Team, Enterprise ou Console) | sim | executar o harness |
| Claude Code: terminal, extensão de IDE ou aplicativo Claude Desktop | sim | sessão de trabalho |
| Distribuição LaTeX (MiKTeX, TeX Live ou MacTeX) | sim | compilar o documento |
| Python 3.10 ou superior, com Pillow | sim | hooks, loop de diagramação, evidências |
| Poppler (`pdftotext` e `pdftoppm`) | sim | ler e renderizar o PDF; no Windows já vem com o MiKTeX |
| Git | sim | histórico local do trabalho (comparar versões, voltar atrás), mesmo sem publicar |
| Pandoc | só para converter `.docx` | conversão inicial |

Ninguém precisa ter nada disso antes de começar: a verificação de ambiente roda sem Python nem LaTeX, mostra o que falta e o comando de instalação de cada item. O passo a passo por sistema está em [docs/INSTALACAO.md](docs/INSTALACAO.md).

## Passo a passo

1. **Instale o Claude Code** e entre na sua conta (veja [docs/INSTALACAO.md](docs/INSTALACAO.md)).
2. **Baixe este repositório**, com `git clone` ou pelo botão "Download ZIP" do GitHub.
3. **Abra uma sessão do Claude Code na pasta do harness** (aba **Code** do Claude Desktop ou `claude` no terminal; a aba Chat não serve, veja [docs/ONDE_USAR.md](docs/ONDE_USAR.md)) e diga: "quero começar um trabalho novo". O Claude:
   - verifica o ambiente e propõe a instalação do que faltar;
   - pergunta onde criar a pasta do trabalho, o tipo de documento, se a instituição tem modelo ou documento de especificação próprio, o modelo e se existe documento para converter;
   - instala o harness e o modelo na pasta do trabalho.
4. **Abra uma sessão do Claude Code na pasta do trabalho** e diga: "iniciar trabalho". O Claude:
   - faz as perguntas iniciais (norma, documento da instituição, identificação, citação, evidências);
   - pergunta se haverá declaração de uso de IA e se a instituição regula isso; se você enviar o PDF ou o link, ele lê e propõe o texto; se não quiser, nada é feito;
   - converte o documento de partida para LaTeX;
   - entrega o primeiro PDF.
5. **Escreva e peça.** A cada pedido o Claude propõe em DE/PARA, espera o seu sim, aplica, confere, verifica a diagramação e entrega o PDF com a tabela DE/PARA do que mudou. Commit e push só com a sua aprovação.

Para acompanhar ou conduzir a sessão pelo celular, use o Remote Control do Claude Code (`/remote-control`), que funciona só em sessões do Claude Code; detalhes em [docs/ONDE_USAR.md](docs/ONDE_USAR.md).

## Modelo orquestrador e subagentes

Use na sessão principal o modelo mais capaz disponível: ele é o orquestrador, que entende o pedido, raciocina, decide o que perguntar, monta as propostas e confere os resultados. Tarefas mecânicas que você já aprovou (aplicar uma lista de DE/PARA, ajustar várias tabelas no mesmo padrão, converter um capítulo aprovado) podem ser disparadas para o subagente `acad-executor`, que usa um modelo de menor custo. Quando o subagente termina, o orquestrador confere no arquivo cada DE/PARA, verifica que nada além do pedido mudou, roda o loop de diagramação e só então relata. Se algo veio errado, ele corrige ou desfaz e avisa. Decisões de conteúdo e perguntas a você nunca são delegadas.

## Como as mudanças aparecem para você

Toda proposta e todo relatório usam o formato DE/PARA: o arquivo e o local, o trecho atual (DE) e o trecho novo (PARA), completos. Ao fim de cada rodada, o Claude mostra uma tabela DE/PARA com o que de fato mudou, conferida no arquivo, para você ver exatamente o que foi modificado, inclusive pelo aplicativo ou pelo celular.

Também dá para instalar sem o Claude, direto no terminal:

```
# Windows
powershell -ExecutionPolicy Bypass -File kit\harness\verificar_ambiente.ps1
powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto C:\caminho\do\trabalho -Modelo monografia-abntex2

# macOS e Linux
sh kit/harness/verificar_ambiente.sh
sh ferramentas/instalar.sh ~/caminho/do/trabalho --modelo monografia-abntex2
```

## Atualizar, desinstalar e testar

```
# atualizar um trabalho para a versão nova do harness (mostra o que muda; aplica com -Aplicar / --aplicar)
powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto <pasta> -Atualizar [-Aplicar]
sh ferramentas/instalar.sh <pasta> --atualizar [--aplicar]

# desinstalar (move os arquivos do harness para harness-removido-<data>; nada é apagado)
powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto <pasta> -Desinstalar [-Confirmar]
sh ferramentas/instalar.sh <pasta> --desinstalar [--confirmar]

# testes do harness
python -X utf8 testes/testar.py [--compilar]
```

A atualização nunca substitui o perfil nem as normas da instituição do trabalho: o perfil só ganha os campos novos, e as versões antigas dos arquivos ficam guardadas em `harness/saida/atualizacao-<data>/`.

## Versões, histórico e desfazer

Cada trabalho fica num repositório Git local, criado na primeira sessão com a sua autorização; nada vai para a internet sem você pedir. A cada rodada, o harness guarda uma cópia dos arquivos antes da primeira edição, gera a tabela DE/PARA comparando com essa cópia e permite desfazer um arquivo ou a rodada inteira. Aprovada a rodada, vira um commit.

## Modelos

| Modelo | Para | Citação |
|---|---|---|
| `monografia-abntex2` | TCC, monografia, dissertação, tese (classe abnTeX2) | abntex2cite autor-data, `.bib` |
| `monografia-article` | monografia na classe `article`, com pré-textuais escritos à mão | natbib autor-data, lista ABNT escrita à mão |
| `artigo-abntex2` | artigo no padrão ABNT (NBR 6022) | abntex2cite autor-data, `.bib` |
| `apresentacao-beamer` | opcional: slides da defesa (16:9), só se você pedir | sem citações; remete ao trabalho |

O sistema de citação pode ser trocado em qualquer modelo (ABNT numérico ou em nota de rodapé, APA, Vancouver, Chicago, IEEE); a skill `acad-citacao` propõe a troca em DE/PARA.

Se a instituição, a revista ou o evento tiver modelo próprio, ele prevalece: instale sem `-Modelo` e copie o modelo da instituição para a pasta.

## O que fica na pasta do trabalho

| Peça | Função |
|---|---|
| `CLAUDE.md` | Entry point e roteador de pedidos: papéis, ciclo, orquestração e guardrails, carregados em toda sessão |
| `.claude/settings.json` | Liga os hooks |
| `.claude/hooks/harness_hooks.py` | Guardrails automáticos: bloqueiam ou pedem confirmação |
| `.claude/skills/acad-*` | 14 skills: início, fluxo, instituição, conversão, ABNT, estilo, citação, figuras, diagramação, busca na web, evidências, revisão, entrega, versionamento |
| `.claude/agents/acad-executor.md` | Subagente de menor custo para tarefas mecânicas aprovadas |
| `harness/REGRAS.md` | Catálogo de regras do que fazer e do que não fazer |
| `harness/DUVIDAS.md` | O que sempre vira pergunta, com palavras-chave e links |
| `harness/NORMAS_INSTITUICAO.md` | Particularidades da instituição, lidas do documento que você fornecer |
| `harness/areas/` e `harness/aplicar_area.py` | Perfis das 8 áreas do conhecimento e o script que os aplica, mostrando o DE/PARA antes de gravar |
| `harness/perfil.json` | Caminhos, compilação, margens e respostas do autor |
| `harness/verificar_diagramacao.py` | Loop de verificação do PDF |
| `harness/duplicatas.py` | Frases quase iguais |
| `harness/evidencias.py` | Pacote de evidências com hashes SHA-256 |
| `harness/rodada.py` | Cópia da rodada, DE/PARA gerado por script e desfazer |
| `harness/regras_texto.py` | Regras de texto usadas pelos hooks e pelo loop |
| `harness/verificar_ambiente.ps1`, `.sh` | Verificação de ambiente |

A estrutura, os entry points e os roteadores estão em [docs/ARQUITETURA.md](docs/ARQUITETURA.md); o inventário completo e os testes, em [docs/MAPA.md](docs/MAPA.md); as decisões de projeto, em [docs/DECISOES.md](docs/DECISOES.md).

## Qualquer área, três níveis de regra

No início, o Claude pergunta a área do trabalho e aplica o perfil correspondente: sistema de citação sugerido, estrutura textual (monografia, IMRaD, ensaio, artigo, relatório de estágio, memorial, produto técnico, projeto com pranchas), tipos de evidência, diretrizes de relato (CONSORT, STROBE, PRISMA, COREQ e outras), ética em pesquisa (CEP, CEUA, SisGen) e figuras típicas.

As regras de [kit/harness/REGRAS.md](kit/harness/REGRAS.md) têm três níveis:

| Nível | O que é | Exemplo |
|---|---|---|
| N, norma | ABNT, norma da instituição, ética em pesquisa | citação direta longa com recuo de 4 cm; parecer do comitê de ética |
| B, boa prática | ligada por padrão, você pode desligar | aprovação em DE/PARA; verificação de diagramação |
| E, estilo | desligada por padrão, você escolhe ligar | sem travessão; sem nota de rodapé explicativa; sem `--` |

As preferências de estilo vieram do trabalho de origem e não servem para todas as áreas: em Direito e História a citação é feita em nota de rodapé, e em Letras o travessão é pontuação comum.

## Entrega

A skill `acad-entrega` cuida do fim do trabalho: versão `.docx` para o orientador que revisa no Word, com os comentários voltando como DE/PARA; conferência de originalidade; versão final com as correções da banca; ficha catalográfica; PDF/A para o repositório da instituição. Slides da defesa em LaTeX são opcionais e só entram se você pedir; a prioridade é a escrita.

## Guardrails

| Bloqueia | Pede confirmação |
|---|---|
| `--`, travessão e `\footnote`, só quando você liga essas preferências de estilo | toda edição em `.tex` (proposta DE/PARA aprovada) |
| citação com chave inexistente | expressões típicas de texto gerado por IA, no idioma do trabalho |
| escrita em pasta de evidência ou somente leitura | datas e horários de execução no texto, quando ligado |
| leitura de pastas com dados que identificam pessoas | comandos do Git que descartam mudanças |
| comandos proibidos (por exemplo, repetir um experimento único) | todo commit |
| commit com atribuição ao Claude e push forçado | todo push, separado do commit |
| encerrar a resposta sem verificar a diagramação depois de editar | |

## Contribuir

Issues e pull requests são bem-vindos. Veja como abrir uma issue, fazer o fork, rodar os testes e enviar o PR em [CONTRIBUTING.md](CONTRIBUTING.md).

## Aviso de responsabilidade

O harness é uma ferramenta de apoio à escrita e não substitui a revisão do autor. Quem usa o harness é o autor do trabalho e o único responsável por ele: deve ler, revisar e conferir tudo o que está escrito, inclusive cada mudança aplicada, cada citação, cada referência, cada número, cada figura e cada tabela, e confirmar que o texto atende às normas da instituição, às orientações do orientador e às regras de integridade acadêmica e de uso de inteligência artificial que valem para o seu caso. Os modelos de linguagem, os scripts e as verificações automáticas podem errar, deixar passar problemas ou apontar problemas que não existem, e as regras, os modelos e as normas reunidos aqui podem estar desatualizados ou não se aplicar à sua instituição. O harness, seus autores e seus colaboradores não têm responsabilidade alguma sobre o conteúdo, a correção, a originalidade, a conformidade ou o resultado do trabalho, nem sobre a avaliação que ele receber.

## Limitações conhecidas

- O harness fala português do Brasil; o filtro de texto gerado também cobre inglês e espanhol, mas instruções e perguntas são em português.
- Testado de ponta a ponta no Windows; macOS e Linux são cobertos pelo teste contínuo no GitHub.
- PDF/A, PDF acessível e os exemplos de citação APA e Vancouver ainda não foram validados de ponta a ponta: o primeiro uso em cada trabalho deve ser tratado como teste.
- A conversão de `.docx` depende do Pandoc.
- Os hooks valem só no Claude Code. Quem escreve no Overleaf precisa sincronizar o projeto com a pasta local (Git do Overleaf ou ZIP).

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
