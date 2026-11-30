# Mapa do harness

Inventário de tudo o que existe no repositório, com a função de cada arquivo e como foi testado. Atualizar a cada arquivo novo.

## Raiz

| Arquivo | Função |
|---|---|
| `README.md` | Entry point humano: prompt inicial, o que é, requisitos, passo a passo, orquestrador e subagentes, DE/PARA, modelos, guardrails |
| `CLAUDE.md` | Entry point e roteador do Claude aberto na pasta do harness: verificar ambiente, criar trabalho, onde usar, manter o harness, publicar |
| `.gitignore` | Ignora saídas de verificação e cache do Python |
| `CONTRIBUTING.md` | Como abrir issue, fazer fork, rodar os testes e enviar pull request; convenções do projeto |
| `.github/ISSUE_TEMPLATE/` | Modelos de issue: problema, regra ou área, melhoria |
| `.github/PULL_REQUEST_TEMPLATE.md` | Lista de conferência do pull request |

## `docs/`

| Arquivo | Função |
|---|---|
| `INSTALACAO.md` | Instalação por sistema, com comandos e links oficiais, e problemas comuns |
| `ONDE_USAR.md` | Aba Code ou Chat do Claude Desktop, terminal, IDE; melhor abordagem; Remote Control pelo celular |
| `ARQUITETURA.md` | Entry points, roteadores, camadas e fluxo de uma rodada |
| `DECISOES.md` | Decisões de projeto do harness |
| `MAPA.md` | Este inventário |

## `ferramentas/`

| Arquivo | Função | Testado |
|---|---|---|
| `instalar.ps1` | Instala o kit e um modelo num trabalho (Windows), grava os hooks com o Python e o caminho absoluto, não sobrescreve | Windows PowerShell 5.1: instalação, conflito, hooks com `py -3`, agente copiado |
| `instalar.sh` | O mesmo para macOS e Linux (e Git Bash, com caminho convertido por `cygpath`) | Git Bash: quatro modelos, conflito, `--ativar-hooks`, `--excluir-do-git`, agente copiado |
| `configurar_usuario.ps1` | Registra a skill `harness-academico` em `%USERPROFILE%\.claude\skills`, apontando para esta cópia do harness | Windows PowerShell 5.1, pasta de perfil de teste |
| `configurar_usuario.sh` | O mesmo em `~/.claude/skills` | Git Bash, pasta de perfil de teste, recusa sem `--atualizar` |
| `skill-usuario/SKILL.md` | Modelo da skill de usuário, com `{HARNESS}` | gerado pelos dois scripts |

## `kit/` (vai para a pasta de cada trabalho)

| Arquivo | Função | Testado |
|---|---|---|
| `CLAUDE.md` | Entry point e roteador de pedidos do trabalho: papéis, roteamento para as skills, ciclo, orquestração, guardrails | lido |
| `.claude/settings.modelo.json` | Modelo dos hooks com `{PYTHON}` e `{HOOK}` | JSON válido; gerado pelos dois instaladores |
| `.claude/hooks/harness_hooks.py` | Modos `edicao`, `leitura`, `comando`, `marca`, `parada`; estilos só quando ligados; expressões por idioma; dados sensíveis; aprovação em lote; cópia da rodada | bateria de testes (39 verificações) |
| `.claude/skills/acad-inicio` | Primeira sessão: ambiente, perguntas, modelo, conversão, perfil, primeiro PDF | lido |
| `.claude/skills/acad-fluxo` | Quando e como perguntar, formato DE/PARA (proposta e relatório), delegação e conferência, commit e push, respostas | lido |
| `.claude/skills/acad-instituicao` | Documento de especificação da instituição (prevalece sobre a ABNT) e declaração de uso de IA opcional, a partir do PDF ou link do usuário | lido |
| `.claude/agents/acad-executor.md` | Subagente de menor custo (`model: sonnet`) para tarefas mecânicas aprovadas, com relatório DE/PARA | copiado pelos dois instaladores |
| `.claude/skills/acad-conversao` | `.docx`, `.pdf`, `.md` e anotações para LaTeX | lido |
| `.claude/skills/acad-abnt` | Estrutura, pré e pós-textuais, folha de aprovação, agradecimentos, declaração de uso de IA | lido |
| `.claude/skills/acad-estilo` | Proibições, escrita humana, onde cada conteúdo fica, marcação | lido |
| `.claude/skills/acad-citacao` | natbib e abntex2cite, referência nova, citação indefinida | lido |
| `.claude/skills/acad-figuras` | Proposta, TikZ, gráficos de dados, capturas | lido |
| `.claude/skills/acad-diagramacao` | Loop de verificação, ações permitidas e ações que exigem pergunta | lido |
| `.claude/skills/acad-busca-web` | Fontes primárias, privacidade, formato de apresentação | lido |
| `.claude/skills/acad-evidencias` | Pacote de evidências por tipo de pesquisa | lido |
| `.claude/skills/acad-revisao` | Revisão como banca, gravidade, relatório, diretrizes de relato, originalidade, ética, estrutura da área | lido |
| `.claude/skills/acad-entrega` | `.docx` para o orientador e retorno em DE/PARA, originalidade, slides, versão final, ficha, PDF/A | lido; PDF/A não validado de ponta a ponta |
| `harness/REGRAS.md` | Catálogo de 112 regras com índice, identificadores (PAP, FON, ESC, CON, EVI, ABN, CIT, FIG, DIA, ENT, GIT, ORQ, RES) e nível (N, B, E) | lido |
| `harness/AVISO.md` | Aviso de responsabilidade, mostrado e confirmado na primeira sessão | lido |
| `harness/DUVIDAS.md` | Perguntas obrigatórias com opções, palavras-chave e links, a começar pelo caso e estado da escrita | lido |
| `harness/NORMAS_INSTITUICAO.md` | Modelo para registrar as particularidades da instituição e a norma de uso de IA | lido |
| `harness/perfil.json` | Perfil genérico: idioma, área, estilos disponíveis e ligados (todos desligados por padrão), expressões por idioma | JSON válido |
| `harness/areas/*.json` | Oito perfis de área do conhecimento | JSON válido; aplicado em projeto de teste |
| `harness/aplicar_area.py` | Lista áreas, mostra o DE/PARA do perfil, liga estilos, avisa conflitos, grava só com `--gravar` | `--listar`, `--area direito`, `--estilo ESC-03,ESC-01 --gravar`, aviso de conflito |
| `harness/verificar_diagramacao.py` | Compila em cópia limpa (sem dados sensíveis, MiKTeX sem instalador automático, `bibtex` ou `biber` escolhido sozinho), revisa todos os `.tex` com as regras, confere referências e siglas, e analisa log e PDF; páginas em formato especial (paisagem, giradas, outro tamanho, slides) vão para inspeção | quatro modelos, página girada com `pdflscape` e uma monografia real de 254 páginas |
| `harness/duplicatas.py` | Frases quase iguais (Jaccard sobre 5 palavras) | monografia real |
| `harness/regras_texto.py` | Regras de texto compartilhadas pelos hooks e pelo loop (estilos, citação, expressões, datas, pastas) | bateria de testes |
| `harness/rodada.py` | Cópia da rodada, DE/PARA gerado por script, desfazer e fechar | bateria de testes |
| `harness/mesclar_perfil.py` | Acrescenta ao perfil de um trabalho os campos novos do kit, sem mudar valores | atualização pelos dois instaladores |
| `harness/gitignore.modelo` | `.gitignore` do trabalho (arquivos auxiliares do LaTeX, saídas do harness, dados sensíveis) | lido |
| `harness/exemplos-citacao/` | Preâmbulos de exemplo para APA e Vancouver com `biblatex` | não compilado (pacotes ausentes nesta máquina) |
| `.claude/skills/acad-versionamento` | Git local, rodada e commit, histórico, voltar versões, publicação opcional, Overleaf | lido |
| `harness/evidencias.py` | Criar pacote, nova coleta, hashes, conferir | criar, nova coleta, hashes, conferir (conferido também com sha256sum) e detecção de arquivo alterado |
| `harness/verificar_ambiente.ps1` | Verificação de ambiente no Windows, sem Python | Windows PowerShell 5.1 e PowerShell 7 |
| `harness/verificar_ambiente.sh` | Verificação de ambiente em sh | Git Bash |

## `testes/` e `.github/`

| Arquivo | Função | Testado |
|---|---|---|
| `testes/testar.py` | Bateria: instalação dos quatro modelos, hooks, estilos, idioma, dados sensíveis, comandos, lote, rodada, parada, evidências, áreas, revisão das fontes; com `--compilar`, os modelos pelo loop | 43 de 43 no Windows |
| `.github/workflows/testes.yml` | Teste contínuo: Linux com compilação; macOS e Windows sem | ainda não rodou (repositório não publicado) |

## `modelos/`

| Modelo | Arquivos | Resultado da verificação |
|---|---|---|
| `monografia-abntex2` | `main.tex`, `capitulos/`, `figuras/`, `referencias.bib`, `perfil.json` | 16 páginas, 0 falhas, 0 alertas |
| `monografia-article` | `main.tex`, `secoes/`, `apendices/`, `figuras/`, `lista_siglas.tex`, `referencias_formatadas.tex`, `referencias.bib`, `perfil.json` | 15 páginas, 0 falhas, 0 alertas |
| `artigo-abntex2` | `main.tex`, `figuras/`, `referencias.bib`, `perfil.json` | 2 páginas, 0 falhas, 0 alertas |
| `apresentacao-beamer` | `main.tex`, `figuras/`, `perfil.json` | 6 slides, 0 falhas, 1 alerta esperado (formato especial) |

## Hooks: o que cada modo faz

| Modo | Evento | Bloqueia | Pede confirmação |
|---|---|---|---|
| `edicao` | antes de Edit, Write, MultiEdit | `--` (fora de `figuras/`), travessão, `\footnote`, chave de citação inexistente, escrita em pasta somente leitura | toda edição em `.tex` (se `confirmar_edicao_tex`), expressões a evitar, datas e horários de execução |
| `comando` | antes de Bash e PowerShell | comando proibido do perfil, escrita em pasta somente leitura, commit com atribuição ao Claude, push forçado | todo commit, todo push |
| `marca` | depois de Edit, Write, MultiEdit | nada | nada; registra o arquivo alterado em `harness/saida/estado.json` |
| `parada` | antes de encerrar a resposta | encerrar com edição posterior à última verificação (uma vez por resposta) | nada |

## Verificação de diagramação

| Tipo | O que aponta |
|---|---|
| Falha | erro do LaTeX; referência ou citação indefinida; `??`; Overfull acima do limiar; palavra fora da área de texto (o número de página no rodapé é permitido); palavras sobrepostas; flutuante maior que a página |
| Alerta | Underfull com badness 10000; nome técnico partido entre linhas; página pouco ocupada sem início de seção na seguinte; figura ou tabela longe da citação ou não citada; mudança no número de páginas |

Calibração feita numa monografia real de 254 páginas: tolerância de 5 pt na horizontal (protrusão do `microtype`) e de 8 pt embaixo; caracteres isolados fora da sobreposição (logotipo `\LaTeX`); citações no plural e em intervalo; legendas com dois-pontos ou travessão; linhas das listas de figuras e tabelas ignoradas; títulos de seção em maiúsculas reconhecidos.

## Limitações conhecidas

- A sobreposição é medida entre palavras. Texto sobre imagem raster não é detectado; fica para a inspeção visual.
- A detecção de nome partido usa heurística e pode confundir linhas vizinhas de tabela.
- A capa padrão do abnTeX2 não imprime a instituição; se a norma da instituição exigir, ajustar `\imprimircapa` com o autor.
- Os hooks valem só no Claude Code; em outro editor, as regras ficam só como instrução.
