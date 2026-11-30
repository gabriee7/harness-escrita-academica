---
name: acad-inicio
description: Primeira sessão de um trabalho acadêmico com o harness. Verifica o ambiente (Python, LaTeX, Poppler, Git, Pandoc) e propõe a instalação do que faltar, faz as perguntas essenciais (estado da escrita, área, documento da instituição, sistema de citação), cria o repositório Git local, converte o material existente para LaTeX, preenche o perfil e entrega o primeiro PDF. As demais perguntas ficam pendentes e são feitas quando o assunto aparecer. Use quando o usuário pedir para iniciar um trabalho, quando o perfil não tiver o campo "respostas", quando os hooks estiverem pendentes ou para retomar perguntas pendentes.
---

# Início do trabalho

Cada passo termina com uma confirmação do usuário. Nada é instalado, criado ou convertido sem aprovação.

O início é **essencial** por padrão (ABN-13): só o indispensável para começar a escrever. Se o usuário pedir "início completo", fazer também as perguntas da seção "Pendentes" de uma vez.

## Passo 0: aviso de responsabilidade

Mostrar o texto de `harness/AVISO.md` e pedir que o usuário confirme que leu. Registrar a confirmação em `respostas.aviso_lido` no perfil. Sem a confirmação, não seguir.

## Passo 1: ambiente

1. Rodar a verificação, que não depende de Python:
   - Windows: `powershell -ExecutionPolicy Bypass -File harness/verificar_ambiente.ps1`
   - macOS e Linux: `sh harness/verificar_ambiente.sh`
2. Mostrar ao usuário só o que falta, com o comando de instalação que o próprio script sugere e o link oficial. O Git é obrigatório: é o histórico local do trabalho, mesmo sem publicar.
3. Perguntar se ele quer que o Claude rode os comandos de instalação ou se prefere instalar sozinho. Instalação com `winget`, `brew` ou `apt` só com autorização; o que pede senha de administrador o usuário roda.
4. Depois de instalar, pedir que ele feche e abra o terminal (ou o Claude Code) e rodar a verificação de novo.
5. Se os hooks estiverem em `.claude/settings.hooks-pendentes.json`, ativar depois do Python:
   - Windows: `powershell -ExecutionPolicy Bypass -File <harness>/ferramentas/instalar.ps1 -Projeto . -AtivarHooks`
   - macOS e Linux: `sh <harness>/ferramentas/instalar.sh . --ativar-hooks`
   Os hooks passam a valer na sessão seguinte do Claude Code.

No MiKTeX, sugerir ligar a instalação automática de pacotes (MiKTeX Console, Settings, "Always install missing packages on-the-fly"); sem isso, a primeira compilação pode parar pedindo pacote.

## Passo 2: perguntas essenciais

Seguir `harness/DUVIDAS.md`, uma decisão por pergunta:

1. **Caso e estado da escrita** (seção 0): em que ponto está o trabalho; se há texto em andamento num arquivo (PDF, Word, LibreOffice, Markdown, LaTeX, Overleaf), pedindo o caminho para ler e resumir; indicações do orientador pendentes; se há dados de participantes (se houver, perguntar já onde estão os brutos, para listar em `dados_sensiveis` antes de qualquer leitura, EVI-14).
2. **Área do conhecimento** (seção 1a, ABN-10): listar com `python -X utf8 harness/aplicar_area.py --listar`, perguntar, rodar `--area <id>` sem gravar, mostrar o DE/PARA do perfil e as sugestões; gravar com `--gravar` só depois do sim.
3. **Documento da instituição** (skill `acad-instituicao`): especificação do trabalho (seção 1) e, na mesma conversa, se a instituição proíbe ou regula texto gerado por IA. Se proibir, ligar o modo restrito (`modo_restrito: true`, PAP-07) e explicar ao usuário o que muda.
4. **Tipo de documento e modelo**: o da instituição ou da revista, se houver; senão um dos modelos do harness:
   - `monografia-abntex2`: TCC, monografia, dissertação ou tese com a classe abnTeX2;
   - `monografia-article`: monografia na classe `article`, com pré-textuais escritos à mão e lista de referências ABNT montada à mão;
   - `artigo-abntex2`: artigo no padrão ABNT.

   O `apresentacao-beamer` não é modelo de trabalho: são os slides opcionais da defesa (skill `acad-entrega`).
5. **Sistema de citação** (seção 4, skill `acad-citacao`): se for diferente do modelo instalado, propor em DE/PARA a troca de pacote; o loop escolhe sozinho entre `bibtex` e `biber`.

Gravar as respostas em `harness/perfil.json`, campo `respostas`, e a lista do que ficou para depois em `pendencias_inicio`.

## Pendentes (perguntadas quando o assunto aparecer)

| Pendência | Quando perguntar | Onde |
|---|---|---|
| Identificação (título, nomes, titulações, comissão) | ao preencher capa, folha de rosto ou aprovação | `DUVIDAS.md` seção 2, skill `acad-abnt` |
| Elementos opcionais (dedicatória, agradecimentos, epígrafe, listas) | ao montar os pré-textuais | seção 3 |
| Preferências de estilo (ESC-01, ESC-02, ESC-03, ESC-05, EVI-09) | na primeira proposta de texto, ou se o usuário mencionar | seção 1b; `aplicar_area.py --estilo` |
| Idioma | se o texto não for em português | seção 1 |
| Evidências e ética | antes da primeira coleta de dados | seção 6, skill `acad-evidencias` |
| Declaração de uso de IA | ao montar os apêndices ou se o usuário mencionar | seção 7, skill `acad-instituicao` |
| Entrega (PDF/A, PDF acessível, revisão no Word) | quando o usuário falar em orientador, banca ou depósito | seção 9, skill `acad-entrega` |
| Publicação (GitHub, Overleaf) | só se o usuário pedir | skill `acad-versionamento` |

Quando uma pendência for respondida, tirar de `pendencias_inicio` e gravar em `respostas`.

## Passo 3: projeto e Git

1. Se o projeto ainda não tem o modelo, instalar com o modelo escolhido (o instalador não sobrescreve nada).
2. Ajustar no perfil `arquivo_principal`, `compilacao`, `margens_cm`, `fontes_de_chaves`, `capitulo_de_resultados`, `somente_leitura`, `dados_sensiveis` e `comandos_proibidos`, mostrando o DE/PARA antes de gravar.
3. Criar o repositório Git local, se não houver (skill `acad-versionamento`, seção 1).

## Passo 4: conversão

Se houver documento de partida, seguir a skill `acad-conversao`. O texto convertido é o do autor: nada é reescrito.

## Passo 5: primeiro PDF

1. Rodar o loop de diagramação (`acad-diagramacao`).
2. Entregar o PDF e listar: o que foi feito, o que ficou pendente (dados que faltam, figuras a refazer, referências incompletas, perguntas pendentes) e a próxima decisão.
3. Propor o primeiro commit (mensagem em português, sem prefixo) e aguardar o sim.
