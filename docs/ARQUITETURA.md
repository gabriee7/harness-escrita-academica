# Arquitetura do harness

## Entry points

| Quem entra | Por onde | Para quê |
|---|---|---|
| Pessoa que nunca usou | prompt inicial do `README.md`, colado numa sessão do Claude Code | Clonar, registrar a skill de usuário, verificar o ambiente e responder o caso e o estado da escrita |
| Pessoa que chega ao repositório | `README.md` | Saber o que é, o que instalar e o passo a passo |
| Qualquer sessão do Claude Code, em qualquer pasta | skill de usuário `/harness-academico` | Voltar ao harness sem lembrar onde ele está |
| Pessoa instalando | `docs/INSTALACAO.md`, `kit/harness/verificar_ambiente.*`, `ferramentas/instalar.*` | Preparar o computador e criar um trabalho |
| Pessoa decidindo onde usar | `docs/ONDE_USAR.md` | Aba Code ou Chat, terminal, Remote Control |
| Claude aberto na pasta do harness | `CLAUDE.md` (raiz) | Verificar ambiente, criar trabalho, manter o harness |
| Claude aberto na pasta de um trabalho | `CLAUDE.md` do trabalho (cópia de `kit/CLAUDE.md`) | Escrever, diagramar, verificar |
| Primeira sessão num trabalho | skill `acad-inicio` | Ambiente, perguntas, documentos da instituição, conversão, primeiro PDF |

## Roteadores

Há dois roteadores, um em cada entry point do Claude:

1. **Raiz (`CLAUDE.md`)**: começar trabalho, verificar ambiente, explicar onde usar, instalar em trabalho existente, manter o harness, publicar. Pedido de escrita é redirecionado para a pasta do trabalho.
2. **Trabalho (`kit/CLAUDE.md`)**: cada tipo de pedido vai para uma skill `acad-*`, com as regras que ela aplica. Pedido fora da tabela vai para `acad-fluxo`, que pergunta o objetivo antes de agir.

```
README.md ─────────────► docs/INSTALACAO.md, docs/ONDE_USAR.md
                                 │
CLAUDE.md (raiz) ── roteador ──► verificar_ambiente ─► instalar ─► pasta do trabalho
                                                                     │
                     CLAUDE.md do trabalho ── roteador de pedidos ───┤
                                                                     ▼
   acad-inicio ─► acad-instituicao ─► acad-conversao ─► acad-abnt
   acad-fluxo (DE/PARA, perguntas, commit) ◄── toda decisão passa aqui
   acad-estilo · acad-citacao · acad-figuras · acad-busca-web · acad-evidencias · acad-revisao · acad-entrega
   acad-diagramacao (loop) ◄── toda edição termina aqui
   rodada.py (DE/PARA, desfazer) ─► acad-versionamento (commit local)
                                                                     │
                       subagente acad-executor ◄─ tarefas mecânicas aprovadas
                                                                     │
                       hooks (edicao, comando, marca, parada) ◄─ toda ferramenta passa aqui
```

## Camadas

| Camada | Arquivos | Natureza |
|---|---|---|
| Instrução | `CLAUDE.md`, skills `acad-*`, `REGRAS.md`, `DUVIDAS.md`, `NORMAS_INSTITUICAO.md` | O Claude lê e segue |
| Delegação | agente `acad-executor` | Executa o mecânico com modelo de menor custo; o orquestrador confere |
| Guardrail | `harness_hooks.py`, `settings.json` | Bloqueia ou pede confirmação, sem depender de lembrança |
| Verificação | `verificar_diagramacao.py`, `regras_texto.py`, `duplicatas.py`, `evidencias.py` | Mede o PDF, revisa as fontes, o texto e o pacote de evidências |
| Rodada e versões | `rodada.py`, Git local, skill `acad-versionamento` | Cópia antes de editar, DE/PARA real, desfazer, um commit por rodada |
| Testes | `testes/testar.py`, `.github/workflows/testes.yml` | Garantem que o harness funciona antes de cada publicação |
| Ambiente | `verificar_ambiente.ps1`, `.sh`; `instalar.ps1`, `.sh` | Funciona sem Python e sem LaTeX |
| Área e estilo | `areas/*.json`, `aplicar_area.py`, níveis N, B e E em `REGRAS.md` | Ajustam o harness à área e às preferências do usuário |
| Dados do trabalho | `perfil.json`, `NORMAS_INSTITUICAO.md`, `saida/` | Preenchidos por trabalho |

## Fluxo de uma rodada

1. O pedido chega e o roteador escolhe a skill.
2. A skill pergunta o que for decisão do usuário.
3. O orquestrador propõe em DE/PARA.
4. O usuário aprova.
5. O orquestrador aplica, ou delega ao `acad-executor`. Os hooks barram o que fere as regras.
6. O orquestrador confere cada DE/PARA no arquivo.
7. O loop de diagramação compila e mede. O hook de parada não deixa encerrar sem isso.
8. O usuário recebe o PDF e a tabela DE/PARA.
9. Commit e push com aprovações separadas.
