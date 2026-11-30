# Como contribuir

Obrigado pelo interesse em melhorar o harness de escrita acadêmica. Contribuições são bem-vindas: correções, regras novas, perfis de área, normas que mudaram, modelos LaTeX, testes e documentação.

Antes de começar, leia o [README](README.md), a [arquitetura](docs/ARQUITETURA.md) e o [catálogo de regras](kit/harness/REGRAS.md).

## Abrir uma issue

Use as issues para relatar problemas e propor mudanças antes de escrever código. Há modelos prontos ao clicar em **New issue**:

| Modelo | Quando usar |
|---|---|
| Problema | algo não funciona: instalador, verificação de ambiente, hook, loop de diagramação, modelo LaTeX |
| Regra ou área | propor regra nova, corrigir regra, novo perfil de área do conhecimento, norma que mudou |
| Melhoria | qualquer outra ideia: skill nova, documentação, fluxo |

Numa issue de problema, informe:

- sistema operacional e versão;
- distribuição LaTeX (MiKTeX, TeX Live, MacTeX) e versão;
- versão do Python e do Claude Code;
- o comando ou o pedido feito ao Claude, o que aconteceu e o que era esperado;
- a saída da verificação de ambiente e, se for o caso, o `harness/saida/relatorio.md`.

**Nunca cole trechos de um trabalho acadêmico real, dados de participantes, nomes de pessoas, dados pessoais ou documentos internos de uma instituição.** Reproduza o problema com um dos modelos do harness ou com um exemplo inventado.

Para propor uma regra ligada a uma norma (ABNT, manual de instituição, diretriz de relato, política de uso de IA), cite a fonte: nome da norma, edição, seção ou página, e o link quando for público.

## Enviar um pull request

1. **Faça um fork** do repositório no GitHub e clone o seu fork:
   ```
   git clone https://github.com/<seu-usuario>/harness-escrita-academica.git
   cd harness-escrita-academica
   git remote add upstream https://github.com/gabriee7/harness-escrita-academica.git
   ```
2. **Crie uma branch** a partir da `main` atualizada, com um nome que diga o assunto:
   ```
   git fetch upstream
   git switch -c regra-citacao-chicago upstream/main
   ```
3. **Faça a mudança** seguindo as convenções abaixo.
4. **Rode os testes** e confira que todos passam:
   ```
   python -X utf8 testes/testar.py
   python -X utf8 testes/testar.py --compilar   # se mexeu em modelos, no loop ou em scripts LaTeX
   ```
5. **Commit** com mensagem em português, sem prefixo (`feat:`, `fix:`), nomeando o assunto novo. Exemplos: "Acrescenta o perfil de área de Enfermagem", "Corrige a detecção de páginas em paisagem". Um assunto por commit.
6. **Envie para o seu fork** e abra o pull request para a `main` deste repositório, preenchendo o modelo de PR.
7. **Acompanhe a revisão.** O teste contínuo (GitHub Actions) roda em Linux, macOS e Windows; o PR só é aceito com os testes passando.

Mantenha o fork atualizado com `git fetch upstream` e `git rebase upstream/main` (ou `git merge upstream/main`) antes de abrir o PR.

## Convenções

| Assunto | Convenção |
|---|---|
| Idioma | Português do Brasil, com acentuação correta, em textos, regras, skills, mensagens e commits. Nomes de arquivos e identificadores em código sem acento. |
| Estilo | Frases curtas e diretas; sem travessão; sem expressões típicas de texto gerado (veja ESC-04 no catálogo). |
| Regras | Toda regra nova entra em `kit/harness/REGRAS.md` com identificador da seção, nível (N, B ou E) e onde é aplicada; e na skill que a aplica e no roteador de `kit/CLAUDE.md`, quando for o caso. Regra de estilo pessoal entra como nível E, desligada por padrão. |
| Perfis de área | Um arquivo em `kit/harness/areas/` no formato dos existentes, com `sobrepor` só para o que a área exige e `sugestoes` para o resto. |
| Scripts | Python 3.10 ou superior, só com a biblioteca padrão e Pillow. Os instaladores e a verificação de ambiente não podem depender de Python (PowerShell e `sh`). |
| Compatibilidade | Windows, macOS e Linux. Caminhos com `pathlib`; nada de comando que só exista num sistema sem alternativa. |
| Modelos LaTeX | Compilam pelo loop com zero falhas; sem dados de trabalhos reais; campos a preencher entre `< >`. |
| Documentação | Arquivo novo entra em `docs/MAPA.md`; decisão de projeto, em `docs/DECISOES.md`; mudança de estrutura, em `docs/ARQUITETURA.md`. |
| Privacidade | Nada de dados pessoais, de trabalhos reais ou de instituições específicas nos arquivos do harness. Normas de uma instituição entram como exemplo genérico ou como palavra-chave de pesquisa. |

## O que o PR precisa ter

- descrição do que muda e por quê, com a issue relacionada (`Resolve #12`);
- testes passando (`testes/testar.py`) e, quando fizer sentido, um teste novo na bateria;
- documentação atualizada (README, mapa, decisões, regras ou skills);
- nenhuma mudança fora do assunto do PR.

## Licença das contribuições

Ao enviar uma contribuição, você concorda que ela seja distribuída sob a licença deste repositório (veja a seção "Licença" do README).

## Responsabilidade

O harness é uma ferramenta de apoio, e o autor de cada trabalho é o único responsável por ele (veja o [aviso de responsabilidade](kit/harness/AVISO.md)). Contribuições não podem prometer resultados, aprovação ou conformidade com normas.
