# Decisões de projeto do harness

Cada linha registra uma decisão do mantenedor sobre o harness. Decisões novas entram no fim.

| # | Decisão | Escolha | Efeito |
|---|---|---|---|
| D1 | Divisão de papéis | O autor decide o conteúdo; o Claude fica com diagramação, propostas de figuras, buscas na web, evidências e verificação, sempre perguntando | `kit/CLAUDE.md`, skill `acad-fluxo`, regras PAP |
| D2 | Onde o harness fica | Repositório próprio, separado de qualquer trabalho acadêmico | Instalação por `ferramentas/instalar.*` |
| D3 | Escopo | Genérico: artigo, TCC, monografia, dissertação, tese | `kit/` sem dados de trabalho; `modelos/` com três modelos de trabalho e um de slides opcional |
| D4 | Aplicação dos guardrails | Hooks determinísticos mais instruções | `harness_hooks.py`, skills |
| D5 | Ponto de partida do usuário | Pode não ter nada instalado: a verificação de ambiente e a instalação não dependem de Python | `verificar_ambiente.ps1`, `.sh`; `instalar.ps1`, `.sh` |
| D6 | Formato do documento | Sempre LaTeX; o PDF é só para leitura; documentos de partida são convertidos | regras FON, skill `acad-conversao` |
| D7 | Dúvidas | Sempre viram pergunta, com palavras-chave e links | `kit/harness/DUVIDAS.md`, regra PAP-04 |
| D8 | Evidências | Pergunta-se no início se o trabalho terá pacote de evidências e como coletar por tipo de pesquisa | skill `acad-evidencias`, `evidencias.py`, regras EVI |
| D9 | Caminho dos hooks | Absoluto, gravado pelo instalador, com o comando do Python detectado | `settings.modelo.json` com `{PYTHON}` e `{HOOK}` |
| D10 | Conteúdo do repositório | Nada de dados pessoais, de trabalhos reais ou de instituições específicas | varredura antes de cada publicação |
| D11 | Organização | Dois entry points (raiz do harness e pasta do trabalho), cada um com roteador de pedidos | `CLAUDE.md` da raiz, `kit/CLAUDE.md`, `docs/ARQUITETURA.md` |
| D12 | Onde usar | Sessão do Claude Code (aba Code do Claude Desktop, terminal ou IDE); a aba Chat não edita, não compila e não roda hooks. Acompanhamento pelo celular com Remote Control, que só existe para sessões do Claude Code | `docs/ONDE_USAR.md` |
| D13 | Documentos da instituição | Perguntar se há especificação própria (que prevalece sobre a ABNT) e se há norma de uso de IA; a declaração de IA é opcional e decidida pelo usuário | skill `acad-instituicao`, `NORMAS_INSTITUICAO.md`, ABN-08, ABN-09 |
| D14 | Visibilidade das mudanças | Formato DE/PARA em toda proposta e em todo relatório, com tabela do que de fato mudou ao fim de cada rodada | PAP-06, skill `acad-fluxo` |
| D15 | Orquestração | Modelo mais capaz na sessão principal; subagente de menor custo para o mecânico aprovado; o orquestrador confere tudo no retorno | regras ORQ, agente `acad-executor` |
| D16 | Primeiro uso | Prompt inicial no README: o agente clona o harness em `.claude/harness-academico`, registra a skill de usuário `harness-academico` e pergunta o caso e o estado da escrita antes de preparar o trabalho | README, `CLAUDE.md` da raiz, `ferramentas/configurar_usuario.*`, `DUVIDAS.md` seção 0 |
| D17 | Abrangência | Qualquer área do conhecimento; nenhuma regra de estilo do trabalho de origem é imposta | `harness/areas/`, níveis N, B e E |
| D18 | Níveis de regra | N (norma, sempre), B (boa prática, ligada e desligável), E (estilo, desligado por padrão e ligado por escolha) | `REGRAS.md`, `aplicar_area.py --estilo` |
| D19 | Perfis de área | Oito perfis com citação sugerida, estrutura, evidências, diretrizes de relato, ética e figuras; aplicação mostra o DE/PARA antes de gravar | `harness/areas/*.json`, `aplicar_area.py`, ABN-10 |
| D20 | Citação | Qualquer sistema (ABNT autor-data, numérico, em nota; APA; Vancouver; Chicago; IEEE); citação direta curta e longa; citação em nota com Id., Ibid. e apud | skill `acad-citacao`, CIT-06, CIT-07, ESC-13 |
| D21 | Entrega | `.docx` para o orientador, retorno como DE/PARA, originalidade, slides em beamer, versão final, ficha, PDF/A | skill `acad-entrega`, modelo `apresentacao-beamer`, regras ENT |
| D22 | Formatos especiais | Páginas em paisagem, giradas, de outro tamanho ou slides ficam fora da checagem de margem e vão para a inspeção visual | `verificar_diagramacao.py`, DIA-07 |
| D23 | Idioma | Filtro de expressões de texto gerado por idioma (português, inglês, espanhol) | `perfil.json` (`idioma`, `expressoes_por_idioma`), ESC-14 |
| D24 | Prioridade | A escrita vem primeiro; slides da defesa são opcionais, só quando o usuário pedir, e não são perguntados no início | ENT-03, `acad-inicio`, `acad-entrega`, `DUVIDAS.md` |
| D25 | Git | Obrigatório como histórico local do trabalho, mesmo sem publicação; repositório criado na primeira sessão com autorização | `verificar_ambiente.*`, skill `acad-versionamento`, GIT-06 a GIT-09 |
| D26 | Regras em todo caminho de edição | Mesmas regras no hook e no loop, num módulo único, para pegar edição por script | `regras_texto.py`, DIA-08 |
| D27 | DE/PARA de verdade | Cópia guardada antes da primeira edição de cada arquivo; DE/PARA gerado por script; desfazer por arquivo ou rodada | `rodada.py`, hook `edicao`, PAP-06 |
| D28 | Dados sensíveis | Pastas de dados identificáveis bloqueadas para leitura, edição e comandos; fora do Git e da compilação | `dados_sensiveis`, hook `leitura`, EVI-14 |
| D29 | Modo restrito | Quando a instituição proíbe texto gerado por IA, o Claude só diagrama, aponta e pergunta | `modo_restrito`, PAP-07 |
| D30 | Atualizar e desinstalar | Atualização mostra novos e alterados e guarda os antigos; desinstalação move para pasta de reserva | `instalar.* -Atualizar/-Desinstalar`, `mesclar_perfil.py` |
| D31 | Testes | Bateria automática local e no GitHub (Linux com compilação, macOS e Windows sem) | `testes/testar.py`, `.github/workflows/testes.yml` |
| D32 | Início essencial | Primeira sessão só com o indispensável; o resto fica pendente e é perguntado quando o assunto aparecer | ABN-13, skill `acad-inicio` |
| D33 | Aprovação em lote | O usuário aprova uma lista; as edições correspondentes não pedem confirmação uma a uma; regras de bloqueio continuam | PAP-08, `aprovacao.json` |
| D34 | MiKTeX sem travar | Busca de pacote com tempo-limite e compilação com `--disable-installer` | `verificar_ambiente.*`, `verificar_diagramacao.py` |
| D35 | Responsabilidade | O autor é o revisor final e o único responsável; o harness não responde pelo resultado; aviso no README, em cada trabalho e confirmado na primeira sessão | `AVISO.md`, PAP-09 |
| D36 | Publicação e contribuição | Repositório público em github.com/gabriee7/harness-escrita-academica; contribuições por fork, issue e pull request, com testes passando e sem dados pessoais ou de trabalhos reais | `CONTRIBUTING.md`, modelos de issue e de PR |
| D37 | Licença | MIT | `LICENSE` |
