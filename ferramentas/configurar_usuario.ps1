<#
  Registra o harness no perfil do usuário (Windows). Não depende de Python.

  Cria a skill harness-academico em <perfil>\.claude\skills\, apontando para esta cópia
  do harness, para que /harness-academico funcione em qualquer sessão do Claude Code.

  Uso:
      powershell -ExecutionPolicy Bypass -File ferramentas\configurar_usuario.ps1 [-Atualizar] [-PastaClaude <pasta>]

  -Atualizar    substitui a skill se ela já existir (por exemplo, depois de mover o harness)
  -PastaClaude  outra pasta .claude (o padrão é %USERPROFILE%\.claude)
#>
param([switch]$Atualizar, [string]$PastaClaude)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}
$raiz = (Split-Path -Parent $PSScriptRoot) -replace '\\', '/'
if (-not $PastaClaude) { $PastaClaude = Join-Path $env:USERPROFILE '.claude' }
$destino = Join-Path $PastaClaude 'skills\harness-academico\SKILL.md'

if ((Test-Path $destino) -and -not $Atualizar) {
    Write-Output "A skill já existe em $destino. Use -Atualizar para substituir."
    exit 1
}
New-Item -ItemType Directory -Force (Split-Path -Parent $destino) | Out-Null
$modelo = Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot 'skill-usuario\SKILL.md')
[System.IO.File]::WriteAllText($destino, $modelo.Replace('{HARNESS}', $raiz), (New-Object System.Text.UTF8Encoding $false))
Write-Output "Skill harness-academico registrada em $destino"
Write-Output "Harness em: $raiz"
Write-Output 'Em qualquer sessão nova do Claude Code, digite /harness-academico ou peça para começar um trabalho acadêmico.'
