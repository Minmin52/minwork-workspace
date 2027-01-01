<#
.SYNOPSIS
    Pre-departure handoff script before switching between minwork and oaoa:
    checks/pushes ai-env changes, scans D:\Workspace\repos for uncommitted or unpushed work,
    optionally pushes wip/<machine> branches, and checks Syncthing status.
#>
[CmdletBinding()]
param(
    [switch]$PushWip,
    [switch]$AutoCommitEnv,
    [string]$WipMessage,
    [switch]$DryRun,
    [string]$WorkspaceRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

. (Join-Path $PSScriptRoot "common.ps1")

$cfg = Get-AiEnvConfig -WorkspaceRootOverride $WorkspaceRoot
$aiEnvRoot = $cfg.AiEnvRoot
$machine = $env:COMPUTERNAME.ToLowerInvariant()
$wipBranch = "wip/$machine"
$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm"

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  AI-ENV Handoff ($env:COMPUTERNAME -> other)" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan

# 1. Check & push ai-env SSOT repository
if (Test-Path (Join-Path $aiEnvRoot ".git")) {
    Push-Location $aiEnvRoot
    try {
        $envDirty = @(& git status --porcelain)
        if ($envDirty.Count -gt 0) {
            Write-Host "`n[ai-env] Uncommitted configuration changes:" -ForegroundColor Yellow
            $envDirty | ForEach-Object { Write-Host "  $_" }

            if ($AutoCommitEnv) {
                if ($DryRun) {
                    Write-Host "[DryRun] Would commit and push ai-env changes." -ForegroundColor DarkGray
                } else {
                    Invoke-GitChecked -Arguments @("add", "-A")
                    Invoke-GitChecked -Arguments @("commit", "-m", "chore(ai-env): sync from $machine ($timestamp)")
                    Invoke-GitChecked -Arguments @("push")
                    Write-Host "[OK] Committed & pushed ai-env." -ForegroundColor Green
                }
            } else {
                Write-Host "Tip: Run 'env-handoff -AutoCommitEnv' or commit & push ai-env manually." -ForegroundColor DarkYellow
            }
        } else {
            Write-Host "[OK] ai-env is clean." -ForegroundColor Green
        }
    } finally {
        Pop-Location
    }
}

# 2. Scan all Git repos in D:\Workspace\repos
Write-Host "`n--- Scanning Git Repos in $($cfg.ReposDir) ---" -ForegroundColor Cyan
$dirtyRepos = @()

if (Test-Path $cfg.ReposDir) {
    $subdirs = Get-ChildItem -Path $cfg.ReposDir -Directory -ErrorAction SilentlyContinue
    foreach ($dir in $subdirs) {
        if (-not (Test-Path (Join-Path $dir.FullName ".git"))) { continue }

        Push-Location $dir.FullName
        try {
            $branch = (& git rev-parse --abbrev-ref HEAD 2>$null)
            $changes = @(& git status --porcelain 2>$null)
            $handoffPath = Join-Path $dir.FullName ".agents\HANDOFF.md"
            $rootHandoffPath = Join-Path $dir.FullName "handoff.md"
            $handoffNote = if (Test-Path $handoffPath) {
                $hTime = (Get-Item $handoffPath).LastWriteTime.ToString("yyyy-MM-dd HH:mm")
                "HANDOFF.md ($hTime)"
            } elseif (Test-Path $rootHandoffPath) {
                $hTime = (Get-Item $rootHandoffPath).LastWriteTime.ToString("yyyy-MM-dd HH:mm")
                "handoff.md ($hTime)"
            } else {
                "no HANDOFF.md"
            }

            if ($changes.Count -gt 0) {
                $dirtyRepos += $dir.Name
                Write-Host "[Dirty] $($dir.Name) | branch: $branch | $($changes.Count) change(s) | $handoffNote" -ForegroundColor Yellow

                if ($PushWip) {
                    $msg = if ($WipMessage) { $WipMessage } else { "wip($machine): handoff snapshot $timestamp" }
                    if ($DryRun) {
                        Write-Host "  [DryRun] Would switch/create '$wipBranch', commit '$msg', and push to origin." -ForegroundColor DarkGray
                    } else {
                        if ($branch -ne $wipBranch) {
                            Invoke-GitChecked -Arguments @("checkout", "-B", $wipBranch)
                        }
                        Invoke-GitChecked -Arguments @("add", "-A")
                        Invoke-GitChecked -Arguments @("commit", "-m", $msg)
                        Invoke-GitChecked -Arguments @("push", "-u", "origin", $wipBranch)
                        Write-Host "  [Pushed] $wipBranch -> on the other machine run: git fetch && git checkout $wipBranch" -ForegroundColor Green
                    }
                }
            } else {
                # Check if ahead of upstream
                $ahead = (& git rev-list --count '@{u}..HEAD' 2>$null)
                if ($ahead -and [int]$ahead -gt 0) {
                    Write-Host "[Unpushed] $($dir.Name) | branch: $branch | $ahead commit(s) ahead | $handoffNote" -ForegroundColor Yellow
                } else {
                    Write-Host "[Clean] $($dir.Name) | branch: $branch | $handoffNote" -ForegroundColor Green
                }
            }
        } finally {
            Pop-Location
        }
    }
}

# 3. Syncthing reminder
Write-Host "`n--- Syncthing P2P Status ---" -ForegroundColor Cyan
$stProc = Get-Process -Name "syncthing" -ErrorAction SilentlyContinue
if ($stProc) {
    Write-Host "[OK] Syncthing running. Wait a few seconds if you just saved files in local\ or scratch\." -ForegroundColor Green
} else {
    Write-Host "[Warn] Syncthing is NOT running! Files in local\ and scratch\ will not sync until started." -ForegroundColor Yellow
}

Write-Host ""
if ($dirtyRepos.Count -gt 0 -and -not $PushWip) {
    Write-Host "Reminder: $($dirtyRepos.Count) repo(s) have uncommitted changes. Re-run with -PushWip to push to '$wipBranch'." -ForegroundColor Yellow
} else {
    Write-Host "Handoff check complete. Safe to switch machines!" -ForegroundColor Cyan
}
