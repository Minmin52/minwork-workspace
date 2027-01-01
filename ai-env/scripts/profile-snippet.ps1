# Source this file from your PowerShell $PROFILE (done automatically by env-bootstrap.ps1)

$script:AiEnvScriptsDir = $PSScriptRoot
$script:AiEnvRepoRoot   = Split-Path -Parent $PSScriptRoot

function env-bootstrap { & (Join-Path $script:AiEnvScriptsDir "env-bootstrap.ps1") @args }
function env-sync      { & (Join-Path $script:AiEnvScriptsDir "env-sync.ps1") @args }
function env-handoff   { & (Join-Path $script:AiEnvScriptsDir "env-handoff.ps1") @args }
function env-render    { & (Join-Path $script:AiEnvScriptsDir "render-configs.ps1") @args }
function env-repo {
    $scriptPath = Join-Path $script:AiEnvScriptsDir "env-repo.ps1"
    if ($PSVersionTable.PSVersion.Major -ge 7) {
        & $scriptPath @args
    } else {
        $pwsh = Get-Command pwsh -ErrorAction SilentlyContinue
        if (-not $pwsh) {
            throw "env-repo requires PowerShell 7.2+ (pwsh). Install pwsh (e.g. into D:\Antigravity\tools\pwsh) and add it to PATH."
        }
        & $pwsh.Source -NoProfile -File $scriptPath @args
    }
}

function cdw {
    param([string]$Subpath = "")
    $cfgPath = Join-Path $script:AiEnvRepoRoot "config.json"
    if (Test-Path $cfgPath) {
        $ws = (Get-Content $cfgPath -Raw | ConvertFrom-Json).workspaceRoot
        $target = if ($Subpath) { Join-Path $ws $Subpath } else { $ws }
        if (Test-Path $target) { Set-Location $target }
    }
}

# Lightweight throttled update check (at most once every 10 minutes)
try {
    if (Test-Path (Join-Path $script:AiEnvRepoRoot ".git")) {
        $stampFile = Join-Path $env:TEMP "ai-env-last-fetch.txt"
        $shouldFetch = $true
        if (Test-Path $stampFile) {
            $ageMinutes = ((Get-Date) - (Get-Item $stampFile).LastWriteTime).TotalMinutes
            if ($ageMinutes -lt 10) { $shouldFetch = $false }
        }

        if ($shouldFetch -and (Get-Command git -ErrorAction SilentlyContinue)) {
            $remotes = & git -C $script:AiEnvRepoRoot remote 2>$null
            if ($remotes) {
                & git -C $script:AiEnvRepoRoot fetch --quiet 2>$null
                Set-Content -Path $stampFile -Value (Get-Date -Format "o") -ErrorAction SilentlyContinue
            }
        }

        $behind = & git -C $script:AiEnvRepoRoot rev-list --count 'HEAD..@{u}' 2>$null
        if ($behind -and [int]$behind -gt 0) {
            Write-Host "[ai-env] $behind new commit(s) from the other machine - run 'env-sync' to update." -ForegroundColor Yellow
        }
    }
} catch {
    # Never block shell startup if offline or git is unavailable
}
