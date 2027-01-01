<#
.SYNOPSIS
    Pulls latest ai-env config, decrypts secrets into RAM, re-renders Antigravity & Codex,
    checks manifests/repos.json, and verifies Tailscale + Syncthing health.
#>
[CmdletBinding()]
param(
    [switch]$CloneMissing,
    [switch]$SkipPull,
    [switch]$SkipSecrets,
    [switch]$SkipPlugins,
    [switch]$UpdatePlugins,
    [switch]$DryRun,
    [string]$WorkspaceRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

. (Join-Path $PSScriptRoot "common.ps1")

$cfg = Get-AiEnvConfig -WorkspaceRootOverride $WorkspaceRoot
$aiEnvRoot = $cfg.AiEnvRoot

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  AI-ENV Sync ($env:COMPUTERNAME)" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan

# 1. Pull latest workspace / ai-env repo (supports standalone ai-env or parent monorepo)
$gitRoot = if (Test-Path (Join-Path $aiEnvRoot ".git")) {
    $aiEnvRoot
} elseif (Test-Path (Join-Path $cfg.WorkspaceRoot ".git")) {
    $cfg.WorkspaceRoot
} else {
    $null
}
if (-not $SkipPull -and $gitRoot) {
    $repoLabel = Split-Path -Leaf $gitRoot
    Push-Location $gitRoot
    try {
        $dirty = & git status --porcelain
        if ($dirty) {
            Write-Warning "$repoLabel has uncommitted local changes. Skipping git pull to avoid conflicts."
            Write-Host ($dirty | Select-Object -First 10) -ForegroundColor Yellow
        } else {
            $remotes = & git remote
            if ($remotes) {
                if ($DryRun) {
                    Write-Host "[DryRun] Would run in $repoLabel`: git pull --rebase" -ForegroundColor DarkGray
                } else {
                    Write-Host "[Git] Pulling latest $repoLabel..."
                    Invoke-GitChecked -Arguments @("pull", "--rebase")
                }
            } else {
                Write-Host "[Info] $repoLabel has no git remote configured yet; skipping pull." -ForegroundColor Yellow
            }
        }
    } finally {
        Pop-Location
    }
}

# 2. Render Antigravity & Codex configs
Write-Host ""
$renderScript = Join-Path $PSScriptRoot "render-configs.ps1"
& $renderScript -DryRun:$DryRun -SkipSecrets:$SkipSecrets -WorkspaceRoot $cfg.WorkspaceRoot

if (-not $SkipPlugins) {
    $syncPluginsScript = Join-Path $PSScriptRoot "sync-global-plugins.ps1"
    if (Test-Path -LiteralPath $syncPluginsScript -PathType Leaf) {
        & $syncPluginsScript -DryRun:$DryRun -UpdatePlugins:$UpdatePlugins -WorkspaceRoot $cfg.WorkspaceRoot
    }
}

# 2b. Apply tool groups for ai-env root and managed sub-workspaces (e.g. coach-studio)
function Invoke-EnvRepoApply {
    param(
        [Parameter(Mandatory = $true)][string]$EnvRepoScript,
        [Parameter(Mandatory = $true)][string]$TargetDir,
        [string]$Label = "",
        [switch]$DryRun
    )
    if (-not (Test-Path -LiteralPath $EnvRepoScript -PathType Leaf)) { return }
    $pwshCmd = Get-Command pwsh -ErrorAction SilentlyContinue
    $display = if ($Label) { $Label } else { Split-Path -Leaf $TargetDir }
    foreach ($targetClient in @("antigravity", "codex")) {
        if ($PSVersionTable.PSVersion.Major -ge 7) {
            $repoParams = @{
                Action   = "Apply"
                Client   = $targetClient
                RepoRoot = $TargetDir
            }
            if ($DryRun) { $repoParams.DryRun = $true }
            & $EnvRepoScript @repoParams
        } elseif ($pwshCmd) {
            $repoArgs = @("Apply", "-Client", $targetClient, "-RepoRoot", $TargetDir)
            if ($DryRun) { $repoArgs += "-DryRun" }
            & $pwshCmd.Source -NoProfile -File $EnvRepoScript @repoArgs
            if ($LASTEXITCODE -ne 0) {
                throw "Failed applying '$display' for $targetClient (exit code $LASTEXITCODE)."
            }
        } else {
            Write-Warning "pwsh 7.2+ not found; skipping apply for '$display' ($targetClient)."
        }
    }
}

$envRepoScript = Join-Path $PSScriptRoot "env-repo.ps1"
if ((Test-Path -LiteralPath $envRepoScript -PathType Leaf) -and (Test-Path -LiteralPath (Join-Path $aiEnvRoot ".ai-env") -PathType Container)) {
    Write-Host "`n--- Home Repo Tool Group ($aiEnvRoot) ---" -ForegroundColor Cyan
    Invoke-EnvRepoApply -EnvRepoScript $envRepoScript -TargetDir $aiEnvRoot -Label "ai-env" -DryRun:$DryRun
}

$subWorkspaces = @(Get-ChildItem -LiteralPath $aiEnvRoot -Directory -ErrorAction SilentlyContinue | Where-Object {
    Test-Path -LiteralPath (Join-Path $_.FullName ".ai-env\groups\default.json") -PathType Leaf
})
if ($subWorkspaces.Count -gt 0 -and (Test-Path -LiteralPath $envRepoScript -PathType Leaf)) {
    Write-Host "`n--- Sub-Workspaces ($aiEnvRoot) ---" -ForegroundColor Cyan
    foreach ($sw in $subWorkspaces) {
        Invoke-EnvRepoApply -EnvRepoScript $envRepoScript -TargetDir $sw.FullName -Label $sw.Name -DryRun:$DryRun
    }
}

# 3. Check repositories listed in manifests/repos.json
$reposManifestPath = Join-Path $aiEnvRoot "manifests\repos.json"
if (Test-Path $reposManifestPath) {
    Write-Host "`n--- Workspace Repos ($($cfg.ReposDir)) ---" -ForegroundColor Cyan
    $manifest = Get-Content -Path $reposManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $enabledRepos = @($manifest.repos | Where-Object { $_.enabled -ne $false })

    if ($enabledRepos.Count -eq 0) {
        Write-Host "[Info] No enabled repos in manifests/repos.json yet." -ForegroundColor DarkGray
    } else {
        foreach ($repo in $enabledRepos) {
            $repoPath = Join-Path $cfg.ReposDir $repo.name
            if (-not (Test-Path $repoPath)) {
                if ($CloneMissing) {
                    if ($DryRun) {
                        Write-Host "[DryRun] Would clone $($repo.url) -> $repoPath" -ForegroundColor DarkGray
                    } else {
                        Write-Host "[Clone] Cloning $($repo.name)..." -ForegroundColor Cyan
                        Invoke-GitChecked -Arguments @("clone", $repo.url, $repoPath)
                    }
                } else {
                    Write-Host "[Missing] $($repo.name) (run 'env-sync -CloneMissing' to clone)" -ForegroundColor Yellow
                }
            } else {
                if (Test-Path -LiteralPath (Join-Path $repoPath ".git")) {
                    Push-Location $repoPath
                    try {
                        $branch = (& git rev-parse --abbrev-ref HEAD 2>$null)
                        $changes = @(& git status --porcelain 2>$null)
                        $statusLabel = if ($changes.Count -gt 0) { "$($changes.Count) uncommitted" } else { "clean" }
                        $color = if ($changes.Count -gt 0) { "Yellow" } else { "Green" }
                        Write-Host "[Repo] $($repo.name) | branch: $branch | $statusLabel" -ForegroundColor $color
                    } finally {
                        Pop-Location
                    }
                } else {
                    Write-Host "[Repo] $($repo.name) | tracked in workspace monorepo" -ForegroundColor Green
                }
                if (Test-Path -LiteralPath (Join-Path $repoPath ".ai-env") -PathType Container) {
                    Invoke-EnvRepoApply -EnvRepoScript $envRepoScript -TargetDir $repoPath -Label $repo.name -DryRun:$DryRun
                }
            }
        }
    }
}

# 4. Health check: Optional multi-machine sync services (Tailscale & Syncthing)
Write-Host "`n--- Connectivity & Sync Services ---" -ForegroundColor Cyan
$tsCmd = Get-Command tailscale -ErrorAction SilentlyContinue
$stProc = Get-Process -Name "syncthing" -ErrorAction SilentlyContinue
if (-not $tsCmd -and -not $stProc) {
    Write-Host "[Info] Single-machine mode (Tailscale & Syncthing optional; skipped)." -ForegroundColor Green
} else {
    if ($tsCmd) {
        $tsIp = (& tailscale ip -4 2>$null) | Select-Object -First 1
        if ($tsIp) {
            Write-Host "[OK] Tailscale connected: $tsIp" -ForegroundColor Green
        } else {
            Write-Host "[Warn] Tailscale installed but not connected." -ForegroundColor Yellow
        }
    }
    if ($stProc) {
        Write-Host "[OK] Syncthing is running (PID: $($stProc[0].Id))." -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "Sync check complete." -ForegroundColor Cyan
