<#
.SYNOPSIS
    Bootstraps a Windows machine (minwork or oaoa) for the shared LLM workspace:
    creates D:\Workspace layout, installs packages, links configs, and hooks $PROFILE.
#>
[CmdletBinding()]
param(
    [switch]$SkipPackages,
    [switch]$SkipProfile,
    [switch]$SkipSecrets,
    [switch]$SkipPlugins,
    [switch]$DryRun,
    [string]$WorkspaceRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

. (Join-Path $PSScriptRoot "common.ps1")

$cfg = Get-AiEnvConfig -WorkspaceRootOverride $WorkspaceRoot
$aiEnvRoot = $cfg.AiEnvRoot

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  AI-ENV Bootstrap ($env:COMPUTERNAME)" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "Workspace Root : $($cfg.WorkspaceRoot)"
Write-Host "AI-ENV Repo    : $aiEnvRoot"
Write-Host ""

# 1. Verify target drive exists
$driveRoot = [System.IO.Path]::GetPathRoot($cfg.WorkspaceRoot)
if ($driveRoot -and -not (Test-Path $driveRoot)) {
    throw "Target drive '$driveRoot' does not exist on $env:COMPUTERNAME. Create drive $driveRoot or pass -WorkspaceRoot (e.g., C:\Workspace)."
}

# 2. Ensure standardized workspace directories
foreach ($dir in @($cfg.WorkspaceRoot, $cfg.ReposDir, $cfg.LocalDir, $cfg.ScratchDir)) {
    if (-not (Test-Path $dir)) {
        if ($DryRun) {
            Write-Host "[DryRun] Would create directory: $dir" -ForegroundColor DarkGray
        } else {
            New-Item -ItemType Directory -Path $dir -Force | Out-Null
            Write-Host "[Created] $dir" -ForegroundColor Green
        }
    } else {
        Write-Host "[OK] Directory exists: $dir" -ForegroundColor Green
    }
}

# 3. Seed .stignore for Syncthing folders (local & scratch)
$stignoreSrc = Join-Path $aiEnvRoot "manifests\syncthing.stignore"
if (Test-Path $stignoreSrc) {
    foreach ($syncDir in @($cfg.LocalDir, $cfg.ScratchDir)) {
        $destIgnore = Join-Path $syncDir ".stignore"
        if (-not (Test-Path $destIgnore)) {
            if ($DryRun) {
                Write-Host "[DryRun] Would copy .stignore -> $destIgnore" -ForegroundColor DarkGray
            } else {
                Copy-Item -Path $stignoreSrc -Destination $destIgnore
                Write-Host "[Seeded] $destIgnore" -ForegroundColor Green
            }
        }
    }
}

# 4. Install packages from manifests/packages.json
if (-not $SkipPackages) {
    $pkgPath = Join-Path $aiEnvRoot "manifests\packages.json"
    if (Test-Path $pkgPath) {
        $pkg = Get-Content -Path $pkgPath -Raw -Encoding UTF8 | ConvertFrom-Json

        if ($pkg.winget -and $pkg.winget.Count -gt 0) {
            $wingetCmd = Get-Command winget -ErrorAction SilentlyContinue
            if (-not $wingetCmd) {
                Write-Warning "winget not found in PATH. Skipping winget package installation."
            } else {
                Write-Host "`n--- Checking winget packages ---" -ForegroundColor Cyan
                foreach ($item in $pkg.winget) {
                    $existingBin = $null
                    if ($item.PSObject.Properties.Match("command").Count -gt 0 -and $item.command) {
                        $existingBin = Get-Command $item.command -ErrorAction SilentlyContinue
                    }
                    if ($existingBin) {
                        Write-Host "[OK] Already installed: $($item.name) ($($existingBin.Source))" -ForegroundColor Green
                        continue
                    }
                    if ($DryRun) {
                        Write-Host "[DryRun] winget install --id $($item.id) --exact" -ForegroundColor DarkGray
                        continue
                    }
                    Write-Host "[winget] Ensuring $($item.name) ($($item.id))..."
                    & winget install --id $item.id --exact --accept-package-agreements --accept-source-agreements --silent
                }
                if (-not $DryRun) {
                    $seenPaths = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::OrdinalIgnoreCase)
                    $mergedPathParts = New-Object System.Collections.Generic.List[string]
                    foreach ($rawSegment in @(
                        [Environment]::GetEnvironmentVariable('Path', 'Machine'),
                        [Environment]::GetEnvironmentVariable('Path', 'User'),
                        $env:PATH
                    )) {
                        if ([string]::IsNullOrWhiteSpace($rawSegment)) { continue }
                        foreach ($entry in ($rawSegment -split ';')) {
                            $trimmed = $entry.Trim()
                            if ($trimmed -and $seenPaths.Add($trimmed)) {
                                $mergedPathParts.Add($trimmed)
                            }
                        }
                    }
                    $env:PATH = ($mergedPathParts -join ';')
                }
            }
        }

        if ($pkg.npmGlobal -and $pkg.npmGlobal.Count -gt 0) {
            $npmCmd = Get-Command npm -ErrorAction SilentlyContinue
            if (-not $npmCmd) {
                Write-Warning "npm not found yet (reopen terminal after Node.js install, then re-run env-bootstrap)."
            } else {
                Write-Host "`n--- Checking npm global packages ---" -ForegroundColor Cyan
                foreach ($npkg in $pkg.npmGlobal) {
                    $binName = switch ($npkg) {
                        "@openai/codex" { "codex" }
                        default { ($npkg -split '/')[-1] }
                    }
                    $existingNpmBin = Get-Command $binName -ErrorAction SilentlyContinue
                    if ($existingNpmBin) {
                        Write-Host "[OK] Already installed: $npkg ($($existingNpmBin.Source))" -ForegroundColor Green
                        continue
                    }
                    if ($DryRun) {
                        Write-Host "[DryRun] npm install -g $npkg" -ForegroundColor DarkGray
                        continue
                    }
                    Write-Host "[npm] Ensuring $npkg..."
                    & npm install -g $npkg
                }
            }
        }

        if ($pkg.uvTools -and $pkg.uvTools.Count -gt 0) {
            $uvCmd = Get-Command uv -ErrorAction SilentlyContinue
            if (-not $uvCmd) {
                Write-Warning "uv not found yet. Reopen terminal and re-run env-bootstrap."
            } else {
                Write-Host "`n--- Checking uv tools ---" -ForegroundColor Cyan
                $agyRoot = Join-Path $driveRoot "Antigravity"
                $uvToolDir = Join-Path $agyRoot "tools\uv-tools"
                $uvBinDir = Join-Path $agyRoot "tools\bin"
                $uvCacheDir = Join-Path $agyRoot "cache\uv"
                if (-not $DryRun) {
                    foreach ($d in @($uvToolDir, $uvBinDir, $uvCacheDir)) {
                        if (-not (Test-Path -LiteralPath $d)) {
                            New-Item -ItemType Directory -Path $d -Force | Out-Null
                        }
                    }
                    $env:UV_TOOL_DIR = $uvToolDir
                    $env:UV_TOOL_BIN_DIR = $uvBinDir
                    $env:UV_CACHE_DIR = $uvCacheDir
                    [Environment]::SetEnvironmentVariable("UV_TOOL_DIR", $uvToolDir, "User")
                    [Environment]::SetEnvironmentVariable("UV_TOOL_BIN_DIR", $uvBinDir, "User")
                    [Environment]::SetEnvironmentVariable("UV_CACHE_DIR", $uvCacheDir, "User")
                    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
                    $pathParts = @($userPath -split ';' | Where-Object { $_ })
                    if ($pathParts -notcontains $uvBinDir) {
                        $newUserPath = (@($uvBinDir) + $pathParts) -join ';'
                        [Environment]::SetEnvironmentVariable("Path", $newUserPath, "User")
                        $env:PATH = "$uvBinDir;$env:PATH"
                    }
                }
                foreach ($utool in $pkg.uvTools) {
                    $toolName = if ($utool -is [string]) { $utool } else { [string]$utool.name }
                    $toolBin = if ($utool -is [string]) { $utool } elseif ($utool.PSObject.Properties.Match("command").Count -gt 0 -and $utool.command) { [string]$utool.command } else { $toolName }
                    $toolArgs = if ($utool -is [string]) { @("tool", "install", $utool) } else { @("tool") + @($utool.args | ForEach-Object { [string]$_ }) }
                    $expectedExe = Join-Path $uvBinDir "$toolBin.exe"
                    if (Test-Path -LiteralPath $expectedExe -PathType Leaf) {
                        Write-Host "[OK] Already installed: $toolName ($expectedExe)" -ForegroundColor Green
                        continue
                    }
                    if ($DryRun) {
                        Write-Host "[DryRun] uv $($toolArgs -join ' ')" -ForegroundColor DarkGray
                        continue
                    }
                    Write-Host "[uv] Ensuring $toolName..."
                    & uv @toolArgs
                    if ($LASTEXITCODE -ne 0) {
                        throw "uv $($toolArgs -join ' ') failed with exit code $LASTEXITCODE."
                    }
                }
            }
        }
    }
} else {
    Write-Host "[Info] -SkipPackages enabled." -ForegroundColor Yellow
}

# 5. Render configs & link junctions
Write-Host ""
$renderScript = Join-Path $PSScriptRoot "render-configs.ps1"
& $renderScript -DryRun:$DryRun -SkipSecrets:$SkipSecrets -WorkspaceRoot $cfg.WorkspaceRoot

if (-not $SkipPlugins) {
    $syncPluginsScript = Join-Path $PSScriptRoot "sync-global-plugins.ps1"
    if (Test-Path -LiteralPath $syncPluginsScript -PathType Leaf) {
        & $syncPluginsScript -DryRun:$DryRun -WorkspaceRoot $cfg.WorkspaceRoot
    }
}

# 6. Install PowerShell $PROFILE snippet (both Windows PowerShell 5.1 and PowerShell 7+)
if (-not $SkipProfile) {
    $snippetPath = Join-Path $PSScriptRoot "profile-snippet.ps1"
    $loaderLine = ". `"$snippetPath`""
    $docsDir = [Environment]::GetFolderPath('MyDocuments')
    $candidateProfiles = New-Object System.Collections.Generic.List[string]
    $seenProfiles = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::OrdinalIgnoreCase)
    foreach ($candidate in @(
        (Join-Path $docsDir "WindowsPowerShell\Microsoft.PowerShell_profile.ps1"),
        (Join-Path $docsDir "PowerShell\Microsoft.PowerShell_profile.ps1"),
        $PROFILE.CurrentUserCurrentHost
    )) {
        if (-not [string]::IsNullOrWhiteSpace($candidate) -and $seenProfiles.Add($candidate)) {
            $candidateProfiles.Add($candidate)
        }
    }

    foreach ($profilePath in $candidateProfiles) {
        $existingProfile = if (Test-Path $profilePath) { Get-Content -Path $profilePath -Raw -Encoding UTF8 } else { "" }
        if ($null -eq $existingProfile) { $existingProfile = "" }
        if ($existingProfile -notmatch [Regex]::Escape($snippetPath)) {
            if ($DryRun) {
                Write-Host "[DryRun] Would append profile loader to $profilePath" -ForegroundColor DarkGray
            } else {
                $newContent = if ($existingProfile.Trim()) {
                    "$($existingProfile.TrimEnd())`n`n# AI-ENV workspace commands & update check`n$loaderLine`n"
                } else {
                    "# AI-ENV workspace commands & update check`n$loaderLine`n"
                }
                Write-Utf8NoBom -Path $profilePath -Content $newContent
                Write-Host "[OK] Hooked PowerShell profile: $profilePath" -ForegroundColor Green
            }
        } else {
            Write-Host "[OK] PowerShell profile already hooked: $profilePath" -ForegroundColor Green
        }
    }
}

Write-Host ""
Write-Host "Bootstrap complete! Restart your terminal to use: env-sync, env-handoff, env-bootstrap, cdw" -ForegroundColor Cyan
