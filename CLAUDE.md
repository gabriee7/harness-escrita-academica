# Repositório do harness de escrita acadêmica

Entry point do harness. Esta pasta é o harness em si, e não um trabalho acadêmico. Aqui o Claude prepara o ambiente, cria trabalhos novos e mantém o próprio harness. A escrita acontece depois, numa sessão aberta na pasta do trabalho, cujo entry point é o `CLAUDE.md` instalado lá (cópia de `kit/CLAUDE.md`).

## Roteador

| Se o pedido for... | Fazer |
|---|---|
| primeiro uso, vindo do prompt inicial do README | seção "Primeiro uso" e, em seguida, "Começar um trabalho" |
| começar ou retomar um trabalho | seção "Começar um trabalho" |
| verificar ou instalar ferramentas | seção "Começar um trabalho", passo 1 |
| onde usar (Chat ou Code no Claude Desktop, terminal, celular) | explicar com `docs/ONDE_USAR.md` |
| entender a estrutura do harness | `docs/ARQUITETURA.md` |
| instalar o harness num trabalho que já existe | passo 4, sem `-Modelo`, depois `acad-inicio` na pasta do trabalho |
| mudar regras, skills, hooks, modelos ou scripts | seção "Manter o harness" |
| contribuir (issue, fork, pull request) | explicar com `CONTRIBUTING.md`; rodar `testes/testar.py` antes de propor o PR |
| publicar ou atualizar o repositório no GitHub | perguntar nome, visibilidade e licença; commit e push só com aprovação, em mensagens separadas |
| escrever ou revisar texto de um trabalho | explicar que isso é feito numa sessão aberta na pasta do trabalho, e qual é a pasta |

## Primeiro uso

Quando o usuário chega pelo prompt inicial do README, o repositório acabou de ser clonado. Antes de começar o trabalho:

1. Confirmar onde o harness ficou (o padrão é `~/.claude/harness-academico`; no Windows, `%USERPROFILE%\.claude\harness-academico`).
2. Com a autorização do usuário, registrar a skill de usuário, que faz `/harness-academico` funcionar em qualquer sessão:
   - Windows: `powershell -ExecutionPolicy Bypass -File ferramentas/configurar_usuario.ps1`
   - macOS e Linux: `sh ferramentas/configurar_usuario.sh`
3. Explicar em poucas linhas como o harness funciona: o usuário decide o conteúdo; o Claude diagrama, propõe, pergunta e verifica; toda mudança aparece em DE/PARA; o PDF é só para leitura.
4. Mostrar o aviso de responsabilidade (`kit/harness/AVISO.md`) e pedir que o usuário confirme que leu antes de seguir.
5. Seguir para "Começar um trabalho".

## Começar um trabalho

1. **Ambiente.** Rodar a verificação (não depende de Python):
   - Windows: `powershell -ExecutionPolicy Bypass -File kit/harness/verificar_ambiente.ps1`
   - macOS e Linux: `sh kit/harness/verificar_ambiente.sh`

   Mostrar só o que falta, com o comando e o link de instalação. Perguntar se o Claude roda a instalação ou se o usuário prefere fazer sozinho. Depois de instalar, rodar a verificação de novo (com o terminal reaberto).
2. **Caso e estado da escrita** (`kit/harness/DUVIDAS.md`, seção 0), uma pergunta de cada vez: em que ponto está o trabalho (não começou, projeto aprovado, capítulos fora do LaTeX, já em LaTeX, quase pronto, em revisão), onde estão os arquivos atuais, se há indicações do orientador pendentes, se há prazo. A resposta decide os passos seguintes:
   - trabalho já em LaTeX: instalar na pasta existente, sem modelo;
   - capítulos em `.docx`, `.pdf` ou `.md`: modelo novo e conversão;
   - nada escrito: modelo novo;
   - em revisão: instalar e, depois do início, `acad-revisao`.
3. **Perguntas mínimas para criar o projeto** (o resto é feito na pasta do trabalho, pela skill `acad-inicio`):
   - onde criar a pasta do trabalho, ou qual é a pasta existente (caminho completo; nunca dentro desta pasta);
   - tipo de documento;
   - se a instituição, o curso ou a revista tem modelo ou documento de especificação próprio;
   - qual modelo do harness usar, se não houver modelo próprio: `monografia-abntex2`, `monografia-article` ou `artigo-abntex2` (o `apresentacao-beamer` é só para os slides opcionais da defesa);
   - se existe documento de partida (`.docx`, `.pdf`, `.md`) para converter.

   Indicar palavras-chave e links de `kit/harness/DUVIDAS.md` quando a resposta depender da instituição.
4. **Instalar** (não sobrescreve nada):
   - Windows: `powershell -ExecutionPolicy Bypass -File ferramentas/instalar.ps1 -Projeto <pasta> -Modelo <modelo>`
   - macOS e Linux: `sh ferramentas/instalar.sh <pasta> --modelo <modelo>`
   - Com modelo próprio da instituição: instalar sem `-Modelo`, copiar o modelo para a pasta e ajustar `harness/perfil.json` junto com o usuário.
   - Se a pasta for um repositório Git e o usuário não quiser os arquivos do harness nos commits: acrescentar `-ExcluirDoGit` (`--excluir-do-git`).
5. **Passar para a pasta do trabalho.** Explicar ao usuário que deve abrir uma sessão do Claude Code na pasta criada (aba Code do Claude Desktop, terminal ou extensão de IDE; ver `docs/ONDE_USAR.md`) e dizer "iniciar trabalho". Os hooks, as skills e o agente executor só valem numa sessão aberta lá.

## Manter o harness

- Regras novas entram em `kit/harness/REGRAS.md` com identificador, na skill que as aplica e no roteador de `kit/CLAUDE.md`.
- Toda mudança em `kit/harness/verificar_diagramacao.py` é testada compilando os quatro modelos (`modelos/`) até zero falhas (o de slides tem um alerta esperado de formato especial).
- Toda mudança nos hooks, nos scripts ou nas regras é testada com `python -X utf8 testes/testar.py` (rápido) e, antes de publicar, com `--compilar`. O mesmo teste roda no GitHub em Linux, macOS e Windows (`.github/workflows/testes.yml`).
- Registrar a decisão em `docs/DECISOES.md` e o arquivo novo em `docs/MAPA.md` e em `docs/ARQUITETURA.md`.
- Mostrar cada mudança em DE/PARA antes de aplicar.
- Nada de dados pessoais, de trabalhos reais ou de instituições específicas nos arquivos do harness.
- Commit e push só com aprovação do usuário, em mensagens separadas; mensagens em português, sem prefixo e sem atribuição ao Claude.

## Respostas

Português do Brasil, curto e direto, sem travessão.
