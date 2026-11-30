# Instalação

Ordem recomendada: Claude Code, LaTeX, Python com Pillow, Poppler (se não veio com o LaTeX), Git e Pandoc. Depois de cada instalação, feche e abra o terminal para o sistema enxergar os comandos novos. A qualquer momento, rode a verificação de ambiente para ver o que ainda falta.

```
# Windows
powershell -ExecutionPolicy Bypass -File kit\harness\verificar_ambiente.ps1
# macOS e Linux
sh kit/harness/verificar_ambiente.sh
```

## 1. Claude Code

O harness roda no Claude Code: no terminal, na extensão do VS Code ou do JetBrains, ou no aplicativo Claude Desktop (que abre sessões do Claude Code). É preciso uma conta com acesso ao Claude Code; o plano gratuito do Claude.ai não inclui.

| Sistema | Comando |
|---|---|
| Windows | `winget install -e --id Anthropic.ClaudeCode` |
| macOS | `brew install --cask claude-code` |
| macOS, Linux | `curl -fsSL https://claude.ai/install.sh \| bash` |

Depois: `claude --version` e `claude` para entrar na conta. Documentação oficial: https://code.claude.com/docs/en/setup. Aplicativo Claude Desktop: https://claude.ai/download.

## 2. LaTeX

| Sistema | Opção | Comando ou link |
|---|---|---|
| Windows | MiKTeX | `winget install -e --id MiKTeX.MiKTeX` ou https://miktex.org/download |
| Windows | TeX Live | https://tug.org/texlive/windows.html |
| macOS | MacTeX | `brew install --cask mactex-no-gui` ou https://tug.org/mactex/ |
| Debian, Ubuntu | TeX Live | `sudo apt-get install texlive-latex-extra texlive-lang-portuguese texlive-publishers texlive-bibtex-extra biber latexmk` |
| Fedora | TeX Live | `sudo dnf install texlive-scheme-medium texlive-abntex2 latexmk biber` |

No MiKTeX, ligue a instalação automática de pacotes: MiKTeX Console, Settings, "Always install missing packages on-the-fly". Sem isso, a primeira compilação pode parar pedindo pacote.

O abnTeX2 vem no pacote `texlive-publishers` do Debian e do Ubuntu. Confira o nome dos pacotes na versão do seu sistema; pesquisar: "abntex2 <nome do sistema> pacote".

## 3. Python 3.10 ou superior, com Pillow

| Sistema | Python | Pillow |
|---|---|---|
| Windows | `winget install -e --id Python.Python.3.12` ou https://www.python.org/downloads/ (marque "Add python.exe to PATH") | `py -3 -m pip install --user pillow` |
| macOS | `brew install python` | `python3 -m pip install --user pillow` |
| Debian, Ubuntu | `sudo apt-get install python3 python3-pip` | `sudo apt-get install python3-pil` |
| Fedora | `sudo dnf install python3 python3-pip` | `sudo dnf install python3-pillow` |

No Windows, o comando `python` pode abrir a Microsoft Store em vez do Python. A verificação de ambiente detecta isso e usa `py -3` quando existir.

## 4. Poppler (`pdftotext` e `pdftoppm`)

| Sistema | Comando |
|---|---|
| Windows | já vem com o MiKTeX; senão `winget install -e --id oschwartz10612.Poppler` |
| macOS | `brew install poppler` |
| Debian, Ubuntu | `sudo apt-get install poppler-utils` |
| Fedora | `sudo dnf install poppler-utils` |

O `pdftotext` que vem com o Git para Windows é de outro projeto (Xpdf) e não serve; o harness procura o do Poppler.

## 5. Git (obrigatório: histórico local do trabalho, mesmo sem publicar)

| Sistema | Comando |
|---|---|
| Windows | `winget install -e --id Git.Git` |
| macOS | `brew install git` |
| Linux | `sudo apt-get install git` ou `sudo dnf install git` |

## 6. Pandoc (só para converter `.docx`)

| Sistema | Comando |
|---|---|
| Windows | `winget install -e --id JohnMacFarlane.Pandoc` |
| macOS | `brew install pandoc` |
| Linux | `sudo apt-get install pandoc` ou https://pandoc.org/installing.html |

## 7. Instalar o harness num trabalho

```
# Windows
powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto <pasta> -Modelo <modelo> [-ExcluirDoGit]
# macOS e Linux
sh ferramentas/instalar.sh <pasta> --modelo <modelo> [--excluir-do-git]
```

- O instalador não sobrescreve nada; se um arquivo já existir, lista o conflito e para.
- Ele grava `.claude/settings.json` com o Python encontrado e o caminho absoluto dos hooks.
- Sem Python, os hooks ficam em `.claude/settings.hooks-pendentes.json`. Depois de instalar o Python, rode o instalador de novo com `-AtivarHooks` (`--ativar-hooks`).
- Se mover a pasta do trabalho, apague `.claude/settings.json` e rode de novo com `-AtivarHooks`, porque o caminho dos hooks é absoluto.
- Os hooks passam a valer na sessão seguinte do Claude Code aberta na pasta do trabalho.

## Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| A compilação para pedindo um pacote | MiKTeX sem instalação automática | Ligar a instalação automática ou instalar o pacote pelo MiKTeX Console |
| "Poppler não encontrado" no Windows | Só existe o `pdftotext` do Git | Instalar o MiKTeX ou o Poppler pelo winget |
| Os hooks não reagem | Sessão aberta antes da instalação, ou na pasta errada | Abrir uma sessão nova na pasta do trabalho |
| "running scripts is disabled" no PowerShell | Política de execução | Usar `powershell -ExecutionPolicy Bypass -File ...` como nos exemplos |
