---
name: acad-versionamento
description: Versionamento local do trabalho acadêmico com Git, mesmo sem publicar em lugar nenhum. Cria o repositório na pasta do trabalho, configura o .gitignore, explica o básico ao usuário, faz um commit por rodada aprovada, mostra o histórico e volta versões anteriores com autorização. Também cobre a rodada (cópia de segurança, DE/PARA gerado por script e desfazer) e a publicação opcional (GitHub, Overleaf). Use na primeira sessão, quando não houver .git na pasta do trabalho, e sempre que o usuário falar em versão, histórico, desfazer, voltar atrás, commit, push ou Overleaf.
---

# Versionamento

Regras: `harness/REGRAS.md`, seção GIT. O Git é obrigatório no harness (GIT-06): é ele que guarda o histórico do trabalho e permite voltar atrás. Publicar (GitHub, GitLab, Overleaf) é opcional e decisão do usuário.

## 1. Criar o repositório local (primeira sessão)

Se a pasta do trabalho não tiver `.git`:

1. Explicar em duas linhas: "O Git guarda cada versão aprovada do seu trabalho no seu computador. Nada é enviado para a internet sem você pedir."
2. Com autorização:
   - `git init`
   - copiar `harness/gitignore.modelo` para `.gitignore` (se já existir um, mostrar o DE/PARA da junção); acrescentar ao `.gitignore` as pastas de `dados_sensiveis` do perfil;
   - se o Git ainda não tiver nome e e-mail configurados, perguntar ao usuário como ele quer aparecer nos commits e configurar só neste repositório (`git config user.name` e `git config user.email`, sem `--global`); nunca inventar nem usar dado que o usuário não deu;
   - decidir com o usuário se os arquivos do harness entram nos commits ou ficam fora (`.git/info/exclude`).
3. Primeiro commit, com a mensagem proposta e aprovada (por exemplo, "Inicia o trabalho com o modelo <modelo>").

## 2. Rodada e commit

Cada rodada de mudanças segue:

1. A cópia de segurança da rodada é guardada automaticamente pelo hook antes da primeira edição de cada arquivo. Se a rodada for usar script, rodar antes `python -X utf8 harness/rodada.py iniciar`.
2. Depois das mudanças e do loop de diagramação: `python -X utf8 harness/rodada.py de-para` gera a tabela DE/PARA de verdade, comparando com a cópia, e o arquivo completo `harness/saida/de_para.md`. É essa tabela que vai para o usuário.
3. Se o usuário não gostar de algo: `python -X utf8 harness/rodada.py desfazer <arquivo>` (ou `--tudo`), com autorização.
4. Aprovada a rodada: propor a mensagem de commit (GIT-03), commitar depois do sim e fechar a rodada (`python -X utf8 harness/rodada.py fechar`).

## 3. Histórico e voltar atrás

| Pedido | Comando | Cuidado |
|---|---|---|
| Ver o histórico | `git log --oneline -20` | mostrar em lista simples, com a mensagem de cada versão |
| Ver o que mudou numa versão | `git show --stat <commit>` e o DE/PARA do trecho | |
| Comparar com uma versão antiga | `git diff <commit> -- <arquivo>` | apresentar como DE/PARA |
| Voltar um arquivo a uma versão antiga | `git restore --source <commit> -- <arquivo>` | pede confirmação (hook); vira uma rodada nova, com DE/PARA e commit |
| Voltar o trabalho inteiro | `git revert` dos commits, nunca `reset --hard` | explicar o efeito antes |

Comandos que descartam mudanças (`reset --hard`, `clean -f`, `checkout --`, `restore`) sempre pedem confirmação do usuário.

## 4. Publicação (opcional)

- GitHub ou GitLab: só com pedido do usuário; repositório privado recomendado para trabalho não defendido; push com aprovação separada do commit (GIT-01).
- Overleaf: projetos Overleaf podem ser sincronizados por Git (recurso de planos pagos) ou por download e reenvio do ZIP. Pesquisar: "Overleaf Git integration", "Overleaf GitHub sync". O LaTeX local continua sendo a fonte; antes de reenviar ao Overleaf, conferir se ninguém editou lá no meio do caminho.
- Coautores ou orientador editando o mesmo arquivo: combinar quem edita o quê e trabalhar em branches separadas (GIT-05).
