<#
  Verificação do ambiente do harness (Windows).

  Não depende de Python nem de LaTeX: roda no PowerShell que já vem no Windows.
  Uso:
      powershell -ExecutionPolicy Bypass -File verificar_ambiente.ps1
      powershell -ExecutionPolicy Bypass -File verificar_ambiente.ps1 -Json

  Mostra o que está instalado, o que falta e como instalar.
  Código de saída 0 quando todos os itens obrigatórios estão presentes; 1 quando falta algum.
#>
param([switch]$Json)

$ErrorActionPreference = 'SilentlyContinue'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}
$itens = New-Object System.Collections.ArrayList
$pythonCmd = $null

function Registrar($nome, $nivel, $ok, $versao, $papel, $instalar) {
    [void]$itens.Add([pscustomobject]@{
        nome = $nome; nivel = $nivel; ok = [bool]$ok; versao = $versao; papel = $papel; instalar = $instalar
    })
}

function Executar($exe, [string[]]$argumentos) {
    $ErrorActionPreference = 'Continue'
    try {
        $saida = & $exe @argumentos 2>&1 | ForEach-Object { "$_" } | Out-String
        if ($LASTEXITCODE -ne 0 -and -not $saida) { return $null }
        return $saida
    } catch { return $null }
}

function PrimeiraLinha($texto) {
    if (-not $texto) { return '' }
    return ($texto -split "`r?`n" | Where-Object { $_.Trim() } | Select-Object -First 1).Trim()
}

# === Python 3.10 ou superior (hooks e verificação) ===
$candidatos = @(@('py', '-3'), @('python'), @('python3'))
foreach ($c in $candidatos) {
    if (-not (Get-Command $c[0])) { continue }
    $extra = @()
    if ($c.Count -gt 1) { $extra = $c[1..($c.Count - 1)] }
    $v = PrimeiraLinha (Executar $c[0] ($extra + @('-c', 'import sys;print(sys.version.split()[0])')))
    if ($v -match '^(\d+)\.(\d+)\.(\d+)$' -and ([int]$Matches[1] -gt 3 -or ([int]$Matches[1] -eq 3 -and [int]$Matches[2] -ge 10))) {
        $pythonCmd = ($c -join ' ')
        Registrar 'Python 3.10+' 'obrigatório' $true $v 'hooks, loop de diagramação, evidências' ''
        break
    }
}
if (-not $pythonCmd) {
    Registrar 'Python 3.10+' 'obrigatório' $false '' 'hooks, loop de diagramação, evidências' 'winget install -e --id Python.Python.3.12  (ou https://www.python.org/downloads/ marcando "Add python.exe to PATH")'
}

# === Pillow ===
if ($pythonCmd) {
    $partes = $pythonCmd -split ' '
    $extra = @()
    if ($partes.Count -gt 1) { $extra = $partes[1..($partes.Count - 1)] }
    $pil = PrimeiraLinha (Executar $partes[0] ($extra + @('-c', 'import PIL;print(PIL.__version__)')))
    $okPil = $pil -match '^\d'
    Registrar 'Pillow (Python)' 'obrigatório' $okPil $(if ($okPil) { $pil } else { '' }) 'espaços em branco no PDF' "$pythonCmd -m pip install --user pillow"
} else {
    Registrar 'Pillow (Python)' 'obrigatório' $false '' 'espaços em branco no PDF' 'instale o Python primeiro; depois: py -3 -m pip install --user pillow'
}

# === Distribuição LaTeX ===
$motores = @()
foreach ($m in @('pdflatex', 'xelatex', 'lualatex')) {
    if (Get-Command $m) { $motores += $m }
}
$distro = ''
if ($motores.Count -gt 0) {
    $distro = PrimeiraLinha (Executar $motores[0] @('--version'))
}
Registrar 'Motor LaTeX (pdflatex, xelatex ou lualatex)' 'obrigatório' ($motores.Count -gt 0) (($motores -join ', ') + $(if ($distro) { " | $distro" } else { '' })) 'compilar o documento' 'winget install -e --id MiKTeX.MiKTeX  (ou https://miktex.org/download; alternativa: TeX Live, https://tug.org/texlive/)'

$bib = @()
foreach ($b in @('bibtex', 'biber')) { if (Get-Command $b) { $bib += $b } }
Registrar 'Bibliografia (bibtex ou biber)' 'obrigatório' ($bib.Count -gt 0) ($bib -join ', ') 'referências' 'vem com o MiKTeX ou o TeX Live'
Registrar 'kpsewhich' 'obrigatório' ([bool](Get-Command kpsewhich)) '' 'localizar pacotes LaTeX' 'vem com o MiKTeX ou o TeX Live'
Registrar 'latexmk' 'recomendado' ([bool](Get-Command latexmk)) '' 'compilação automática' 'vem com o MiKTeX (precisa de Perl) ou o TeX Live'

# === Pacotes LaTeX ===
if (Get-Command kpsewhich) {
    $pacotes = @('abntex2.cls', 'abntex2cite.sty', 'natbib.sty', 'biblatex.sty', 'tikz.sty', 'pgfplots.sty',
                 'booktabs.sty', 'tabularx.sty', 'longtable.sty', 'multirow.sty', 'xurl.sty', 'microtype.sty',
                 'needspace.sty', 'tcolorbox.sty', 'lmodern.sty', 'hyperref.sty', 'geometry.sty', 'enumitem.sty',
                 'caption.sty', 'newfloat.sty', 'fancyhdr.sty', 'float.sty', 'setspace.sty', 'xcolor.sty', 'brazil.ldf')
    # No MiKTeX, procurar um arquivo ausente pode abrir o instalador e ficar parado: cada busca tem tempo-limite.
    $faltando = @()
    $kpse = (Get-Command kpsewhich).Source
    foreach ($p in $pacotes) {
        $saidaTmp = [System.IO.Path]::GetTempFileName()
        $proc = Start-Process -FilePath $kpse -ArgumentList $p -NoNewWindow -PassThru -RedirectStandardOutput $saidaTmp
        if (-not $proc.WaitForExit(15000)) { try { $proc.Kill() } catch {} }
        $r = (Get-Content -Raw $saidaTmp -ErrorAction SilentlyContinue)
        Remove-Item $saidaTmp -ErrorAction SilentlyContinue
        if (-not $r -or -not $r.Trim()) { $faltando += $p }
    }
    $dica = 'MiKTeX: abra o MiKTeX Console > Settings > "Always install missing packages on-the-fly", ou instale cada pacote em Packages. TeX Live: tlmgr install <pacote>'
    Registrar 'Pacotes LaTeX dos modelos' 'obrigatório' ($faltando.Count -eq 0) $(if ($faltando.Count) { 'faltam: ' + ($faltando -join ', ') } else { "$($pacotes.Count) encontrados" }) 'modelos do harness' $dica
}

# === Poppler (pdftotext com -bbox e pdftoppm) ===
$poppler = $null
foreach ($cmd in (Get-Command pdftotext -All)) {
    $v = Executar $cmd.Source @('-v')
    if ($v -match 'Poppler') { $poppler = $cmd.Source; break }
}
Registrar 'pdftotext do Poppler' 'obrigatório' ([bool]$poppler) $(if ($poppler) { $poppler } else { '' }) 'ler posições do texto no PDF' 'já vem com o MiKTeX; senão: winget install -e --id oschwartz10612.Poppler (o pdftotext do Git, que é do Xpdf, não serve)'
Registrar 'pdftoppm' 'obrigatório' ([bool](Get-Command pdftoppm)) '' 'renderizar páginas para inspeção' 'já vem com o MiKTeX; senão: winget install -e --id oschwartz10612.Poppler'

# === Opcionais e recomendados ===
Registrar 'Git' 'obrigatório' ([bool](Get-Command git)) (PrimeiraLinha (Executar 'git' @('--version'))) 'histórico local do trabalho (desfazer, comparar versões), mesmo sem publicar' 'winget install -e --id Git.Git  (ou https://git-scm.com/downloads)'
Registrar 'Pandoc' 'condicional' ([bool](Get-Command pandoc)) (PrimeiraLinha (Executar 'pandoc' @('--version'))) 'converter .docx para LaTeX' 'winget install -e --id JohnMacFarlane.Pandoc'
Registrar 'Claude Code' 'recomendado' ([bool](Get-Command claude)) (PrimeiraLinha (Executar 'claude' @('--version'))) 'executar o harness' 'winget install -e --id Anthropic.ClaudeCode  (ou https://code.claude.com/docs/en/setup); o aplicativo Claude Desktop também abre sessões do Claude Code'

# === Saída ===
$faltamObrig = @($itens | Where-Object { -not $_.ok -and $_.nivel -eq 'obrigatório' })
if ($Json) {
    [pscustomobject]@{ sistema = 'windows'; python = $pythonCmd; pronto = ($faltamObrig.Count -eq 0); itens = $itens } | ConvertTo-Json -Depth 4
} else {
    Write-Output ''
    Write-Output 'Verificação do ambiente do harness'
    Write-Output '=================================='
    foreach ($i in $itens) {
        $marca = if ($i.ok) { '[ok]   ' } else { '[falta]' }
        Write-Output ("{0} {1} ({2}) {3}" -f $marca, $i.nome, $i.nivel, $i.versao)
    }
    $pend = @($itens | Where-Object { -not $_.ok })
    if ($pend.Count) {
        Write-Output ''
        Write-Output 'Como instalar o que falta'
        Write-Output '-------------------------'
        foreach ($i in $pend) { Write-Output ("- {0}: {1}" -f $i.nome, $i.instalar) }
    }
    Write-Output ''
    if ($faltamObrig.Count) {
        Write-Output "Faltam $($faltamObrig.Count) item(ns) obrigatório(s). Instale, feche e abra o terminal de novo, e rode esta verificação outra vez."
    } else {
        Write-Output "Ambiente pronto. Comando do Python para os hooks: $pythonCmd"
    }
}
if ($faltamObrig.Count) { exit 1 } else { exit 0 }
