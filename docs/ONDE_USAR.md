# Onde usar o harness

O aplicativo Claude Desktop tem abas diferentes. A escrita com o harness deve ser feita numa **sessão do Claude Code**: a aba **Code** do Claude Desktop, o terminal (`claude`) ou a extensão do VS Code ou do JetBrains. Uma conversa comum na aba **Chat** não serve para escrever o trabalho.

## Por quê

| O harness precisa de... | Aba Code, terminal ou IDE (Claude Code) | Aba Chat (conversa comum) |
|---|---|---|
| Ler e editar os arquivos `.tex` da pasta do trabalho | sim, na pasta conectada à sessão | só leitura de pastas adicionadas a um projeto, conforme a versão do aplicativo |
| Rodar comandos (compilar LaTeX, verificar a diagramação, gerar hashes) | sim | não, por padrão |
| Carregar o `CLAUDE.md` e as skills `acad-*` da pasta do trabalho | sim | não |
| Executar os hooks (guardrails automáticos) | sim | não os da pasta do trabalho |
| Disparar o subagente `acad-executor` | sim | não |
| Mostrar o PDF e as tabelas DE/PARA | sim | sim, mas sem gerar o PDF |

O Chat continua útil para conversar sobre o tema, discutir uma ideia ou pedir uma explicação. Tudo o que muda o trabalho acontece na sessão do Claude Code aberta na pasta do trabalho.

## Melhor abordagem

1. **Abrir a pasta do trabalho na aba Code do Claude Desktop** (ou rodar `claude` no terminal, dentro dela). Uma sessão por trabalho; a pasta da sessão é a pasta do trabalho, não a do harness.
2. **Usar o modelo mais capaz disponível na sessão principal** (o orquestrador). Ele raciocina, pergunta e confere. Tarefas mecânicas já aprovadas podem ir para o subagente `acad-executor`, que usa um modelo de menor custo; no retorno, o orquestrador confere cada DE/PARA no arquivo e roda o loop de diagramação antes de relatar (regras ORQ).
3. **Acompanhar as mudanças pelas tabelas DE/PARA** que o Claude mostra a cada rodada e pelo PDF entregue ao fim de cada rodada.

## Acesso pelo celular ou por outro computador (Remote Control)

Só a **sessão do Claude Code** pode ser acompanhada e conduzida de outro aparelho, como um controle remoto. Com o Remote Control, uma sessão que está rodando no seu computador aparece no aplicativo Claude para iOS ou Android e em claude.ai/code. Os arquivos continuam no seu computador; o celular é só uma janela para a sessão.

- Na sessão já aberta: `/remote-control` (ou `/rc`).
- Para abrir uma sessão nova já com o Remote Control: `claude --remote-control`.
- Depois, abrir o aplicativo Claude no celular (ou ler o QR code mostrado) e escolher a sessão pelo nome.
- O computador precisa ficar ligado com a sessão aberta. Exige conta claude.ai (planos Pro ou Max, segundo a documentação); não funciona só com chave de API.

Uma conversa da aba Chat não dá acesso à sessão do Claude Code, nem aos arquivos do trabalho, a partir do celular.

Documentação oficial: https://code.claude.com/docs/en/remote-control e https://code.claude.com/docs/en/desktop. Os recursos mudam com as versões do aplicativo; confira a documentação se algo não aparecer como descrito.
