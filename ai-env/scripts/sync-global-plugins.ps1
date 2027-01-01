<#
.SYNOPSIS
    Ensures official global plugins listed in manifests/global-plugins.json are installed
    from upstream marketplaces or official GitHub repositories for Antigravity and Codex.
#>
[CmdletBinding()]
param(
    [switch]$DryRun,
    [switch]$UpdatePlugins,
    [ValidateSet('all', 'antigravity', 'codex')]
    [string]$Client = 'all',
    [string]$WorkspaceRoot,
    [string]$AntigravityConfigDir,
    [string]$CodexConfigDir
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

. (Join-Path $PSScriptRoot "common.ps1")

$cfg = Get-AiEnvConfig -WorkspaceRootOverride $WorkspaceRoot
$aiEnvRoot = $cfg.AiEnvRoot
$agyConfigDir = if ($AntigravityConfigDir) { Expand-EnvPath $AntigravityConfigDir } else { $cfg.AntigravityConfigDir }
$codexDir = if ($CodexConfigDir) { Expand-EnvPath $CodexConfigDir } else { $cfg.CodexConfigDir }

$manifestPath = Join-Path $aiEnvRoot "manifests\global-plugins.json"
if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf)) {
    Write-Host "[Info] No manifests/global-plugins.json found; skipping global plugin sync." -ForegroundColor DarkGray
    return
}

$manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
$plugins = @()
if ($null -ne $manifest -and $manifest.PSObject.Properties.Match("plugins").Count -gt 0 -and $null -ne $manifest.plugins) {
    $plugins = @($manifest.plugins | Where-Object {
        $_ -and (($_.PSObject.Properties.Match("enabled").Count -eq 0) -or ($_.enabled -ne $false))
    })
}

if ($plugins.Count -eq 0) {
    Write-Host "[Info] No enabled global plugins in manifests/global-plugins.json." -ForegroundColor DarkGray
    return
}

function Get-ManifestVersion {
    param([string]$PluginJsonPath)
    try {
        $doc = Get-Content -LiteralPath $PluginJsonPath -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($null -ne $doc -and $doc.PSObject.Properties.Match("version").Count -gt 0 -and $doc.version) {
            return [string]$doc.version
        }
    } catch {
        return "unknown"
    }
    return "unknown"
}

function Test-CodexPluginEnabled {
    param(
        [string]$TomlText,
        [string]$PluginId
    )
    if ([string]::IsNullOrWhiteSpace($TomlText)) { return $false }
    $escapedId = [regex]::Escape($PluginId)
    $sectionPattern = "(?ms)^\s*\[plugins\s*\.\s*['""]$escapedId['""]\s*\][ \t]*\r?\n(.*?)(?=^\s*\[|\z)"
    $match = [regex]::Match($TomlText, $sectionPattern)
    if (-not $match.Success) { return $false }
    $body = $match.Groups[1].Value
    return [regex]::IsMatch($body, "(?m)^\s*enabled\s*=\s*true\b")
}

function Test-CodexMarketplacePresent {
    param(
        [string]$TomlText,
        [string]$MarketplaceName
    )
    if ([string]::IsNullOrWhiteSpace($TomlText)) { return $false }
    $escapedName = [regex]::Escape($MarketplaceName)
    return [regex]::IsMatch($TomlText, "(?m)^\s*\[marketplaces\s*\.\s*(?:$escapedName|['""]$escapedName['""])\s*\]")
}

function Get-CodexCachedVersion {
    param(
        [string]$CodexHome,
        [string]$MarketplaceName,
        [string]$PluginName
    )
    $cacheDir = Join-Path $CodexHome "plugins\cache\$MarketplaceName\$PluginName"
    if (-not (Test-Path -LiteralPath $cacheDir -PathType Container)) { return $null }
    $versions = @(Get-ChildItem -LiteralPath $cacheDir -Directory -ErrorAction SilentlyContinue | Sort-Object Name -Descending)
    if ($versions.Count -eq 0) { return $null }
    return $versions[0].Name
}

function Install-AntigravityFromGitHub {
    param(
        [string]$SourceRepo,
        [string]$PluginSubdir,
        [switch]$DryRun
    )
    if ($DryRun) {
        Write-Host "[DryRun] git clone --depth 1 $SourceRepo <temp> && agy plugin install <temp>\$PluginSubdir" -ForegroundColor DarkGray
        return $true
    }
    $gitCmd = Get-Command git -ErrorAction SilentlyContinue
    if (-not $gitCmd) {
        Write-Warning "git CLI not found; cannot install from $SourceRepo."
        return $false
    }
    $tempDir = Join-Path ([System.IO.Path]::GetTempPath()) ("ai-env-plugin-" + [guid]::NewGuid().ToString("N"))
    try {
        & git clone --depth 1 $SourceRepo $tempDir
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "git clone failed for $SourceRepo (exit code $LASTEXITCODE)."
            return $false
        }
        $pluginPath = Join-Path $tempDir ($PluginSubdir -replace '/', '\')
        $manifestFile = Join-Path $pluginPath "plugin.json"
        if (-not (Test-Path -LiteralPath $manifestFile -PathType Leaf)) {
            Write-Warning "Official plugin manifest not found at $manifestFile."
            return $false
        }
        & agy plugin install $pluginPath
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "agy plugin install failed for $pluginPath (exit code $LASTEXITCODE)."
            return $false
        }
        return $true
    } finally {
        if (Test-Path -LiteralPath $tempDir) {
            Remove-Item -LiteralPath $tempDir -Recurse -Force -ErrorAction SilentlyContinue
        }
    }
}

Write-Host "`n--- Global Official Plugins ---" -ForegroundColor Cyan

foreach ($entry in $plugins) {
    $pluginName = [string]$entry.name
    $sourceRepo = if ($entry.PSObject.Properties.Match("sourceRepo").Count -gt 0) { [string]$entry.sourceRepo } else { "" }

    # Antigravity
    if ($Client -in @('all', 'antigravity') -and $entry.PSObject.Properties.Match("antigravity").Count -gt 0 -and $null -ne $entry.antigravity) {
        $agySpec = $entry.antigravity
        $pluginDirName = [string]$agySpec.pluginDir
        $agyManifestPath = Join-Path $agyConfigDir "plugins\$pluginDirName\plugin.json"
        $isInstalled = Test-Path -LiteralPath $agyManifestPath -PathType Leaf

        if ($isInstalled -and -not $UpdatePlugins) {
            $ver = Get-ManifestVersion -PluginJsonPath $agyManifestPath
            Write-Host "[OK] Antigravity global plugin already installed: $pluginName (v$ver)" -ForegroundColor Green
        } else {
            $agyCmd = Get-Command agy -ErrorAction SilentlyContinue
            $marketplaceId = if ($agySpec.PSObject.Properties.Match("marketplaceId").Count -gt 0) { [string]$agySpec.marketplaceId } else { "" }
            $marketplaceTarget = if ($agySpec.PSObject.Properties.Match("marketplaceTarget").Count -gt 0) { [string]$agySpec.marketplaceTarget } else { "" }
            $githubSubdir = if ($agySpec.PSObject.Properties.Match("githubPluginSubdir").Count -gt 0) { [string]$agySpec.githubPluginSubdir } else { "plugins/$pluginDirName" }

            if (-not $agyCmd) {
                Write-Warning "agy CLI not found. Install Antigravity plugin '$pluginName' manually via Marketplace ($marketplaceId) or GitHub ($sourceRepo)."
            } elseif ($DryRun) {
                if ($marketplaceTarget) {
                    Write-Host "[DryRun] agy plugin install $marketplaceTarget" -ForegroundColor DarkGray
                }
                if ($sourceRepo) {
                    Write-Host "[DryRun] Fallback: git clone --depth 1 $sourceRepo <temp> && agy plugin install <temp>\$githubSubdir" -ForegroundColor DarkGray
                }
            } else {
                $installedOk = $false
                if ($marketplaceTarget -and -not $UpdatePlugins) {
                    Write-Host "[Install] Antigravity plugin '$pluginName' from marketplace ($marketplaceTarget)..." -ForegroundColor Cyan
                    & agy plugin install $marketplaceTarget
                    if ($LASTEXITCODE -eq 0 -and (Test-Path -LiteralPath $agyManifestPath -PathType Leaf)) {
                        $installedOk = $true
                    } else {
                        Write-Warning "Marketplace install did not complete for '$marketplaceTarget'. Falling back to official GitHub source."
                    }
                }
                if (-not $installedOk -and $sourceRepo) {
                    Write-Host "[Install] Antigravity plugin '$pluginName' from GitHub ($sourceRepo :: $githubSubdir)..." -ForegroundColor Cyan
                    $installedOk = Install-AntigravityFromGitHub -SourceRepo $sourceRepo -PluginSubdir $githubSubdir -DryRun:$DryRun
                }
                if ($installedOk -and (Test-Path -LiteralPath $agyManifestPath -PathType Leaf)) {
                    $ver = Get-ManifestVersion -PluginJsonPath $agyManifestPath
                    Write-Host "[OK] Antigravity global plugin ready: $pluginName (v$ver)" -ForegroundColor Green
                } else {
                    Write-Warning "Could not verify Antigravity global plugin '$pluginName' at $agyManifestPath. Install manually from Marketplace ($marketplaceId) or GitHub ($sourceRepo)."
                }
            }
        }
    }

    # Codex
    if ($Client -in @('all', 'codex') -and $entry.PSObject.Properties.Match("codex").Count -gt 0 -and $null -ne $entry.codex) {
        $codexSpec = $entry.codex
        $marketplaceName = [string]$codexSpec.marketplaceName
        $marketplaceSource = [string]$codexSpec.marketplaceSource
        $pluginId = [string]$codexSpec.pluginId
        $codexTomlPath = Join-Path $codexDir "config.toml"
        $tomlText = if (Test-Path -LiteralPath $codexTomlPath -PathType Leaf) { Get-Content -LiteralPath $codexTomlPath -Raw -Encoding UTF8 } else { "" }
        if ($null -eq $tomlText) { $tomlText = "" }

        $isEnabled = Test-CodexPluginEnabled -TomlText $tomlText -PluginId $pluginId
        $cachedVersion = Get-CodexCachedVersion -CodexHome $codexDir -MarketplaceName $marketplaceName -PluginName $pluginName

        if ($isEnabled -and $cachedVersion -and -not $UpdatePlugins) {
            Write-Host "[OK] Codex global plugin already installed: $pluginId (v$cachedVersion)" -ForegroundColor Green
        } else {
            $codexCmd = Get-Command codex -ErrorAction SilentlyContinue
            $hasMarketplace = Test-CodexMarketplacePresent -TomlText $tomlText -MarketplaceName $marketplaceName

            if (-not $codexCmd) {
                Write-Warning "codex CLI not found. Install Codex plugin '$pluginId' manually: codex plugin marketplace add $marketplaceSource && codex plugin add $pluginId"
            } elseif ($DryRun) {
                if (-not $hasMarketplace) {
                    Write-Host "[DryRun] codex plugin marketplace add $marketplaceSource" -ForegroundColor DarkGray
                } elseif ($UpdatePlugins) {
                    Write-Host "[DryRun] codex plugin marketplace upgrade" -ForegroundColor DarkGray
                }
                Write-Host "[DryRun] codex plugin add $pluginId" -ForegroundColor DarkGray
            } else {
                $prevCodexHome = $env:CODEX_HOME
                try {
                    $env:CODEX_HOME = $codexDir
                    if (-not $hasMarketplace) {
                        Write-Host "[Install] Adding Codex marketplace '$marketplaceName' ($marketplaceSource)..." -ForegroundColor Cyan
                        & codex plugin marketplace add $marketplaceSource
                        if ($LASTEXITCODE -ne 0) {
                            throw "codex plugin marketplace add failed with exit code $LASTEXITCODE."
                        }
                    } elseif ($UpdatePlugins) {
                        Write-Host "[Update] Refreshing Codex Git marketplaces..." -ForegroundColor Cyan
                        & codex plugin marketplace upgrade
                        if ($LASTEXITCODE -ne 0) {
                            Write-Warning "codex plugin marketplace upgrade exited with code $LASTEXITCODE."
                        }
                    }

                    Write-Host "[Install] Codex plugin '$pluginId'..." -ForegroundColor Cyan
                    & codex plugin add $pluginId
                    if ($LASTEXITCODE -ne 0) {
                        throw "codex plugin add $pluginId failed with exit code $LASTEXITCODE."
                    }
                } finally {
                    if ($null -eq $prevCodexHome) {
                        Remove-Item Env:CODEX_HOME -ErrorAction SilentlyContinue
                    } else {
                        $env:CODEX_HOME = $prevCodexHome
                    }
                }

                $updatedToml = if (Test-Path -LiteralPath $codexTomlPath -PathType Leaf) { Get-Content -LiteralPath $codexTomlPath -Raw -Encoding UTF8 } else { "" }
                $updatedEnabled = Test-CodexPluginEnabled -TomlText $updatedToml -PluginId $pluginId
                $updatedVersion = Get-CodexCachedVersion -CodexHome $codexDir -MarketplaceName $marketplaceName -PluginName $pluginName
                if ($updatedEnabled -and $updatedVersion) {
                    Write-Host "[OK] Codex global plugin ready: $pluginId (v$updatedVersion)" -ForegroundColor Green
                } else {
                    Write-Warning "Could not verify Codex global plugin '$pluginId' (enabled=$updatedEnabled, cached=$updatedVersion)."
                }
            }
        }
    }
}
