<#
  Instala o harness num projeto (Windows). Não depende de Python.

  Uso:
      powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto <pasta> [-Modelo <nome>] [-Perfil <arquivo>] [-ExcluirDoGit]
      powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto <pasta> -AtivarHooks
      powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto <pasta> -Atualizar [-Aplicar]
      powershell -ExecutionPolicy Bypass -File ferramentas\instalar.ps1 -Projeto <pasta> -Desinstalar [-Confirmar]

  -Modelo        copia modelos\<nome>\ para o projeto (só se o projeto não tiver o arquivo principal) e usa o perfil do modelo
  -Perfil        perfil a usar no lugar do perfil do modelo ou do genérico
  -ExcluirDoGit  acrescenta os arquivos do harness a .git\info\exclude
  -AtivarHooks   só grava .claude\settings.json com o Python encontrado (depois de instalar o Python, ou ao mover o projeto)
  -Atualizar     compara os arquivos do kit com os do projeto e lista novos e alterados; com -Aplicar, guarda os
                 antigos em harness\saida\atualizacao-<data>\ e atualiza (perfil.json e NORMAS_INSTITUICAO.md nunca
                 são substituídos; o perfil só ganha os campos novos)
  -Desinstalar   lista os arquivos do harness no projeto; com -Confirmar, move todos para harness-removido-<data>\
                 (nada é apagado)

  Na instalação, nunca sobrescreve arquivo existente: lista os conflitos e para.
#>
param(
    [Parameter(Mandatory = $true)][string]$Projeto,
    [string]$Modelo,
    [string]$Perfil,
    [switch]$ExcluirDoGit,
    [switch]$AtivarHooks,
    [switch]$Atualizar,
    [switch]$Aplicar,
    [switch]$Desinstalar,
    [switch]$Confirmar
)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}
$raiz = Split-Path -Parent $PSScriptRoot
$kit = Join-Path $raiz 'kit'
New-Item -ItemType Directory -Force $Projeto | Out-Null
$destino = (Resolve-Path $Projeto).Path

function Achar-Python {
    foreach ($c in @(@('py', '-3'), @('python'), @('python3'))) {
        if (-not (Get-Command $c[0] -ErrorAction SilentlyContinue)) { continue }
        $extra = @(); if ($c.Count -gt 1) { $extra = $c[1..($c.Count - 1)] }
        $ErrorActionPreference = 'Continue'
        $v = (& $c[0] @($extra + @('-c', 'import sys;print(sys.version.split()[0])')) 2>$null | Select-Object -First 1)
        if ($v -match '^(\d+)\.(\d+)' -and ([int]$Matches[1] -gt 3 -or ([int]$Matches[1] -eq 3 -and [int]$Matches[2] -ge 10))) {
            return ($c -join ' ')
        }
    }
    return $null
}

function Gravar-Settings {
    $py = Achar-Python
    $modeloSettings = Get-Content -Raw -Encoding UTF8 (Join-Path $kit '.claude\settings.modelo.json')
    $hook = (Join-Path $destino '.claude\hooks\harness_hooks.py') -replace '\\', '/'
    $conteudo = $modeloSettings.Replace('{HOOK}', $hook)
    $alvo = Join-Path $destino '.claude\settings.json'
    if ($py) {
        [System.IO.File]::WriteAllText($alvo, $conteudo.Replace('{PYTHON}', $py), (New-Object System.Text.UTF8Encoding $false))
        $pend = Join-Path $destino '.claude\settings.hooks-pendentes.json'
        if (Test-Path $pend) { Remove-Item $pend }
        Write-Output "Hooks ativos com: $py"
    } else {
        [System.IO.File]::WriteAllText((Join-Path $destino '.claude\settings.hooks-pendentes.json'), $conteudo, (New-Object System.Text.UTF8Encoding $false))
        Write-Output 'Python 3.10+ não encontrado: os hooks ficaram em .claude\settings.hooks-pendentes.json.'
        Write-Output 'Instale o Python e rode de novo com -AtivarHooks.'
    }
}

if ($AtivarHooks) {
    if (Test-Path (Join-Path $destino '.claude\settings.json')) {
        Write-Output 'O projeto já tem .claude\settings.json. Apague-o (se for o do harness) e rode de novo.'
        exit 1
    }
    Gravar-Settings
    exit 0
}

# Arquivos do kit que o harness gerencia (dados do trabalho ficam de fora)
function Lista-Kit {
    Get-ChildItem -Recurse -File -Force $kit | Where-Object {
        $_.FullName -notmatch '__pycache__' -and $_.Name -ne 'settings.modelo.json'
    } | ForEach-Object { $_.FullName.Substring($kit.Length + 1) } | Where-Object {
        $_ -ne 'harness\perfil.json' -and $_ -ne 'harness\NORMAS_INSTITUICAO.md'
    } | Sort-Object
}

function Hash-Arquivo($f) {
    $sha = [System.Security.Cryptography.SHA256]::Create()
    $fluxo = [System.IO.File]::OpenRead($f)
    try { return [System.BitConverter]::ToString($sha.ComputeHash($fluxo)) } finally { $fluxo.Close() }
}

function Iguais($a, $b) {
    return (Hash-Arquivo $a) -eq (Hash-Arquivo $b)
}

if ($Atualizar) {
    if (-not (Test-Path (Join-Path $destino 'harness\perfil.json'))) { Write-Output "O harness não está instalado em $destino."; exit 1 }
    $novos = @(); $alterados = @()
    foreach ($rel in Lista-Kit) {
        $alvo = Join-Path $destino $rel
        if (-not (Test-Path $alvo)) { $novos += $rel }
        elseif (-not (Iguais (Join-Path $kit $rel) $alvo)) { $alterados += $rel }
    }
    Write-Output '| Situação | Arquivo |'
    Write-Output '|---|---|'
    $novos | ForEach-Object { Write-Output ('| novo | `' + ($_ -replace '\\', '/') + '` |') }
    $alterados | ForEach-Object { Write-Output ('| alterado | `' + ($_ -replace '\\', '/') + '` |') }
    if (-not ($novos.Count + $alterados.Count)) { Write-Output '| (nada a atualizar) | |' }
    $py = Achar-Python
    $mesclar = Join-Path $kit 'harness\mesclar_perfil.py'
    $perfilProj = Join-Path $destino 'harness\perfil.json'
    $perfilKit = Join-Path $kit 'harness\perfil.json'
    $partes = @(); if ($py) { $partes = $py -split ' ' }
    $extra = @(); if ($partes.Count -gt 1) { $extra = $partes[1..($partes.Count - 1)] }
    if ($py) { & $partes[0] @($extra + @('-X', 'utf8', $mesclar, $perfilProj, $perfilKit)) }
    if ($Aplicar) {
        $copia = Join-Path $destino ('harness\saida\atualizacao-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
        foreach ($rel in $alterados) {
            $alvo = Join-Path $copia $rel
            New-Item -ItemType Directory -Force (Split-Path -Parent $alvo) | Out-Null
            Copy-Item (Join-Path $destino $rel) $alvo
        }
        foreach ($rel in ($novos + $alterados)) {
            $alvo = Join-Path $destino $rel
            New-Item -ItemType Directory -Force (Split-Path -Parent $alvo) | Out-Null
            Copy-Item (Join-Path $kit $rel) $alvo -Force
        }
        if ($py) { $null = (& $partes[0] @($extra + @('-X', 'utf8', $mesclar, $perfilProj, $perfilKit, '--gravar')) | Out-String) }
        $sett = Join-Path $destino '.claude\settings.json'
        if ((Test-Path $sett) -and ((Get-Content -Raw $sett) -match 'harness_hooks')) {
            New-Item -ItemType Directory -Force (Join-Path $copia '.claude') | Out-Null
            Copy-Item $sett (Join-Path $copia '.claude\settings.json')
            Gravar-Settings
        }
        Write-Output "Atualizado. Versões antigas guardadas em $copia. Abra uma sessão nova do Claude Code para os hooks novos valerem."
    } else {
        Write-Output 'Nada foi alterado. Rode de novo com -Aplicar depois da aprovação.'
    }
    exit 0
}

if ($Desinstalar) {
    $presentes = @()
    foreach ($rel in (@(Lista-Kit) + @('harness\perfil.json', 'harness\NORMAS_INSTITUICAO.md', '.claude\settings.hooks-pendentes.json', 'harness\saida'))) {
        if (Test-Path (Join-Path $destino $rel)) { $presentes += $rel }
    }
    $sett = Join-Path $destino '.claude\settings.json'
    if ((Test-Path $sett) -and ((Get-Content -Raw $sett) -match 'harness_hooks')) { $presentes += '.claude\settings.json' }
    if (-not $presentes.Count) { Write-Output "Nenhum arquivo do harness encontrado em $destino."; exit 0 }
    Write-Output 'Arquivos do harness no projeto:'
    $presentes | ForEach-Object { Write-Output "   $_" }
    if ($Confirmar) {
        $alvoRaiz = Join-Path $destino ('harness-removido-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
        foreach ($rel in $presentes) {
            $alvo = Join-Path $alvoRaiz $rel
            New-Item -ItemType Directory -Force (Split-Path -Parent $alvo) | Out-Null
            Move-Item (Join-Path $destino $rel) $alvo
        }
        Write-Output "Movidos para $alvoRaiz (nada foi apagado). O texto do trabalho não foi tocado."
    } else {
        Write-Output 'Nada foi movido. Rode de novo com -Confirmar para mover tudo para harness-removido-<data>\.'
    }
    exit 0
}

# === Arquivos a copiar ===
$copias = @()
Get-ChildItem -Recurse -File -Force $kit | Where-Object { $_.FullName -notmatch '__pycache__' -and $_.Name -ne 'settings.modelo.json' } | ForEach-Object {
    $copias += [pscustomobject]@{ origem = $_.FullName; rel = $_.FullName.Substring($kit.Length + 1) }
}
$perfilOrigem = Join-Path $kit 'harness\perfil.json'
if ($Modelo) {
    $pastaModelo = Join-Path $raiz "modelos\$Modelo"
    if (-not (Test-Path $pastaModelo)) { Write-Output "Modelo inexistente: $Modelo"; exit 1 }
    if (Test-Path (Join-Path $pastaModelo 'perfil.json')) { $perfilOrigem = Join-Path $pastaModelo 'perfil.json' }
    Get-ChildItem -Recurse -File -Force $pastaModelo | Where-Object { $_.Name -ne 'perfil.json' } | ForEach-Object {
        $copias += [pscustomobject]@{ origem = $_.FullName; rel = $_.FullName.Substring($pastaModelo.Length + 1) }
    }
}
if ($Perfil) { $perfilOrigem = (Resolve-Path $Perfil).Path }

$conflitos = @($copias | Where-Object { $_.rel -ne 'harness\perfil.json' -and (Test-Path (Join-Path $destino $_.rel)) } | ForEach-Object { $_.rel })
if (Test-Path (Join-Path $destino '.claude\settings.json')) { $conflitos += '.claude\settings.json' }
if (Test-Path (Join-Path $destino 'harness\perfil.json')) { $conflitos += 'harness\perfil.json' }
if ($conflitos.Count) {
    Write-Output 'Já existem no projeto (nada foi copiado):'
    $conflitos | ForEach-Object { Write-Output "   $_" }
    exit 1
}

foreach ($c in $copias) {
    if ($c.rel -eq 'harness\perfil.json') { continue }
    $alvo = Join-Path $destino $c.rel
    New-Item -ItemType Directory -Force (Split-Path -Parent $alvo) | Out-Null
    Copy-Item $c.origem $alvo
}
Copy-Item $perfilOrigem (Join-Path $destino 'harness\perfil.json')
Gravar-Settings

if ($ExcluirDoGit -and (Test-Path (Join-Path $destino '.git'))) {
    $exc = Join-Path $destino '.git\info\exclude'
    New-Item -ItemType Directory -Force (Split-Path -Parent $exc) | Out-Null
    $linhas = @('# harness de escrita acadêmica', '/CLAUDE.md', '/.claude/settings.json', '/.claude/settings.hooks-pendentes.json',
                '/.claude/hooks/', '/.claude/skills/acad-*/', '/.claude/agents/acad-*.md', '/harness/')
    $atual = ''; if (Test-Path $exc) { $atual = Get-Content -Raw $exc }
    $novas = $linhas | Where-Object { $atual -notmatch [regex]::Escape($_) }
    if ($novas) { Add-Content -Encoding UTF8 $exc ($novas -join "`n") }
}

Write-Output "Harness instalado em $destino"
Write-Output 'Próximos passos: revisar harness\perfil.json, abrir o Claude Code nessa pasta e pedir "iniciar trabalho".'
