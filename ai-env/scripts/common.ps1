# Shared helper utilities for ai-env scripts
# Compatible with Windows PowerShell 5.1 and PowerShell 7+

Set-StrictMode -Version Latest

function Get-AiEnvRoot {
    return (Split-Path -Parent $PSScriptRoot)
}

function Expand-EnvPath {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )
    return [System.Environment]::ExpandEnvironmentVariables($Path)
}

function Get-AiEnvConfig {
    param(
        [string]$WorkspaceRootOverride
    )

    $root = Get-AiEnvRoot
    $configPath = Join-Path $root "config.json"
    if (-not (Test-Path $configPath)) {
        throw "Missing config.json at $configPath"
    }

    $raw = Get-Content -Path $configPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $wsRoot = if ($WorkspaceRootOverride) { $WorkspaceRootOverride } else { Expand-EnvPath $raw.workspaceRoot }

    $codexConfigDir = if (-not [string]::IsNullOrWhiteSpace($env:CODEX_HOME)) {
        $env:CODEX_HOME
    } else {
        Expand-EnvPath $raw.codexConfigDir
    }

    return [PSCustomObject]@{
        AiEnvRoot            = $root
        WorkspaceRoot        = $wsRoot
        ReposDir             = Join-Path $wsRoot $raw.reposSubdir
        LocalDir             = Join-Path $wsRoot $raw.localSubdir
        ScratchDir           = Join-Path $wsRoot $raw.scratchSubdir
        AgeKeyPath           = Expand-EnvPath $raw.ageKeyPath
        AntigravityConfigDir = Expand-EnvPath $raw.antigravityConfigDir
        CodexConfigDir       = $codexConfigDir
        MaxMergedAgentsBytes = [int]$raw.maxMergedAgentsBytes
    }
}

function Write-Utf8NoBom {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path,
        [Parameter(Mandatory = $true)]
        [string]$Content,
        [switch]$DryRun
    )

    if ($DryRun) {
        Write-Host "[DryRun] Would write: $Path ($($Content.Length) chars)" -ForegroundColor DarkGray
        return
    }

    $parent = Split-Path -Parent $Path
    if ($parent -and -not (Test-Path $parent)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }

    $encoding = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText($Path, $Content, $encoding)
}

function Backup-PathIfExists {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path,
        [switch]$MoveInsteadOfCopy,
        [switch]$DryRun
    )

    if (-not (Test-Path $Path)) {
        return $null
    }

    $stamp = Get-Date -Format "yyyyMMdd-HHmmss"
    $backupPath = "$Path.bak.$stamp"

    if ($DryRun) {
        $verb = if ($MoveInsteadOfCopy) { "move" } else { "copy" }
        Write-Host "[DryRun] Would $verb backup: $Path -> $backupPath" -ForegroundColor DarkGray
        return $backupPath
    }

    if ($MoveInsteadOfCopy) {
        Move-Item -Path $Path -Destination $backupPath -Force
    } else {
        Copy-Item -Path $Path -Destination $backupPath -Recurse -Force
    }

    Write-Host "[Backup] $Path -> $backupPath" -ForegroundColor Yellow
    return $backupPath
}

function Ensure-DirectoryJunction {
    param(
        [Parameter(Mandatory = $true)]
        [string]$LinkPath,
        [Parameter(Mandatory = $true)]
        [string]$TargetPath,
        [switch]$DryRun
    )

    if (-not (Test-Path $TargetPath)) {
        throw "Junction target does not exist: $TargetPath"
    }

    $normalizedTarget = (Resolve-Path $TargetPath).Path.TrimEnd('\')

    if (Test-Path $LinkPath) {
        $item = Get-Item -Path $LinkPath -Force
        $isReparse = [bool]($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint)
        if ($isReparse) {
            $existingTargets = @($item.Target)
            if ($existingTargets.Count -gt 0) {
                $existingResolved = ($existingTargets[0] -replace '^\\\?\?\\', '').TrimEnd('\')
                if ($existingResolved -ieq $normalizedTarget) {
                    Write-Host "[OK] Junction already linked: $LinkPath -> $normalizedTarget" -ForegroundColor Green
                    return
                }
            }
            if ($DryRun) {
                Write-Host "[DryRun] Would relink junction: $LinkPath -> $normalizedTarget" -ForegroundColor DarkGray
                return
            }
            cmd /c rmdir "$LinkPath" | Out-Null
        } else {
            Backup-PathIfExists -Path $LinkPath -MoveInsteadOfCopy -DryRun:$DryRun | Out-Null
        }
    }

    if ($DryRun) {
        Write-Host "[DryRun] Would create junction: $LinkPath -> $normalizedTarget" -ForegroundColor DarkGray
        return
    }

    $parent = Split-Path -Parent $LinkPath
    if ($parent -and -not (Test-Path $parent)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }

    New-Item -ItemType Junction -Path $LinkPath -Target $normalizedTarget | Out-Null
    Write-Host "[Linked] Junction: $LinkPath -> $normalizedTarget" -ForegroundColor Cyan
}

function Get-SopsSecrets {
    param(
        [Parameter(Mandatory = $true)]
        [string]$EncryptedFilePath,
        [Parameter(Mandatory = $true)]
        [string]$AgeKeyPath
    )

    $result = @{}

    if (-not (Test-Path $EncryptedFilePath)) {
        Write-Host "[Info] Encrypted secrets file not found ($EncryptedFilePath). Proceeding without secrets." -ForegroundColor Yellow
        return $result
    }

    $sopsCmd = Get-Command sops -ErrorAction SilentlyContinue
    if (-not $sopsCmd) {
        Write-Warning "sops CLI is not installed or not in PATH. Servers requiring secrets will be skipped."
        return $result
    }

    if (-not (Test-Path $AgeKeyPath)) {
        Write-Warning "Age private key not found at $AgeKeyPath. Servers requiring secrets will be skipped."
        return $result
    }

    $prevAgeKey = $env:SOPS_AGE_KEY_FILE
    try {
        $env:SOPS_AGE_KEY_FILE = $AgeKeyPath
        $jsonOutput = & sops --decrypt --output-type json $EncryptedFilePath 2>&1
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "Failed to decrypt ${EncryptedFilePath}: $jsonOutput"
            return $result
        }

        $parsed = ($jsonOutput -join "`n") | ConvertFrom-Json
        foreach ($prop in $parsed.PSObject.Properties) {
            if ($prop.Name -ne "sops") {
                $result[$prop.Name] = [string]$prop.Value
            }
        }
        Write-Host "[OK] Decrypted $($result.Count) secret(s) into memory via SOPS + Age." -ForegroundColor Green
    } finally {
        if ($null -eq $prevAgeKey) {
            Remove-Item Env:SOPS_AGE_KEY_FILE -ErrorAction SilentlyContinue
        } else {
            $env:SOPS_AGE_KEY_FILE = $prevAgeKey
        }
    }

    return $result
}

function Resolve-SecretString {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$Value,
        [Parameter(Mandatory = $true)]
        [hashtable]$Secrets,
        [Parameter(Mandatory = $true)]
        [AllowEmptyCollection()]
        [System.Collections.Generic.List[string]]$MissingKeys
    )

    return [System.Text.RegularExpressions.Regex]::Replace(
        $Value,
        '\$\{([A-Za-z0-9_]+)\}',
        {
            param($m)
            $key = $m.Groups[1].Value
            if ($Secrets.ContainsKey($key)) {
                return $Secrets[$key]
            }
            if (-not $MissingKeys.Contains($key)) {
                $MissingKeys.Add($key)
            }
            return $m.Value
        }
    )
}

function ConvertTo-TomlString {
    param(
        [AllowEmptyString()]
        [string]$Value
    )
    $escaped = $Value.Replace('\', '\\').Replace('"', '\"').Replace("`r", '\r').Replace("`n", '\n').Replace("`t", '\t')
    return '"' + $escaped + '"'
}

function Invoke-GitChecked {
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$Arguments,
        [string]$WorkingDirectory
    )

    if ($WorkingDirectory) {
        Push-Location -LiteralPath $WorkingDirectory
    }
    try {
        & git @Arguments
        if ($LASTEXITCODE -ne 0) {
            throw "git $($Arguments -join ' ') failed with exit code $LASTEXITCODE."
        }
    } finally {
        if ($WorkingDirectory) {
            Pop-Location
        }
    }
}

function ConvertTo-CodexMcpToml {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyCollection()]
        [System.Collections.Specialized.OrderedDictionary]$Servers
    )

    $lines = New-Object System.Collections.Generic.List[string]
    $lines.Add("# BEGIN AI-ENV MANAGED MCP SERVERS")
    $lines.Add("# Generated by scripts/render-configs.ps1 — do not edit manually.")

    if ($Servers.Count -eq 0) {
        $lines.Add("# (No enabled Codex MCP servers configured yet)")
    } else {
        foreach ($name in $Servers.Keys) {
            $srv = $Servers[$name]
            $lines.Add("")
            $lines.Add("[mcp_servers.$(ConvertTo-TomlString $name)]")

            if ($srv.Contains("url")) {
                $lines.Add("url = $(ConvertTo-TomlString $srv['url'])")
                if ($srv.Contains("headers") -and $srv["headers"].Count -gt 0) {
                    $lines.Add("")
                    $lines.Add("[mcp_servers.$(ConvertTo-TomlString $name).http_headers]")
                    foreach ($hk in $srv["headers"].Keys) {
                        $lines.Add("$(ConvertTo-TomlString $hk) = $(ConvertTo-TomlString ([string]$srv['headers'][$hk]))")
                    }
                }
            } else {
                $lines.Add("command = $(ConvertTo-TomlString $srv['command'])")
                if ($srv.Contains("args") -and $srv["args"].Count -gt 0) {
                    $argItems = @()
                    foreach ($a in $srv["args"]) {
                        $argItems += (ConvertTo-TomlString ([string]$a))
                    }
                    $lines.Add("args = [$($argItems -join ', ')]")
                }
                if ($srv.Contains("env") -and $srv["env"].Count -gt 0) {
                    $lines.Add("")
                    $lines.Add("[mcp_servers.$(ConvertTo-TomlString $name).env]")
                    foreach ($ek in $srv["env"].Keys) {
                        $lines.Add("$(ConvertTo-TomlString $ek) = $(ConvertTo-TomlString ([string]$srv['env'][$ek]))")
                    }
                }
            }
        }
    }

    $lines.Add("# END AI-ENV MANAGED MCP SERVERS")
    return ($lines -join "`n")
}
