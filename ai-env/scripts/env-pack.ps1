<#
.SYNOPSIS
    Packages the minwork Workspace (ai-env + repos, with optional local/scratch)
    into a clean portable ZIP archive for transferring to another machine.
.DESCRIPTION
    Excludes plaintext secrets (.env, keys.txt, auth.json, *.pem, *.key),
    caches, virtualenvs, node_modules, and Syncthing metadata.
    Works on both Windows PowerShell 5.1 and PowerShell 7+.
.EXAMPLE
    .\scripts\env-pack.ps1 -DryRun
.EXAMPLE
    .\scripts\env-pack.ps1 -IncludeLocal
#>
[CmdletBinding()]
param(
    [string]$WorkspaceRoot,
    [string]$OutputPath,
    [switch]$IncludeLocal,
    [switch]$IncludeScratch,
    [switch]$ExcludeGit,
    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

. (Join-Path $PSScriptRoot "common.ps1")

$cfg = Get-AiEnvConfig -WorkspaceRootOverride $WorkspaceRoot
$wsRoot = (Resolve-Path -LiteralPath $cfg.WorkspaceRoot).Path

$stamp = Get-Date -Format "yyyyMMdd-HHmm"
if (-not $OutputPath) {
    $outDir = Join-Path $wsRoot "scratch"
    $OutputPath = Join-Path $outDir "minwork-workspace-$stamp.zip"
}
$resolvedOutput = [System.IO.Path]::GetFullPath($OutputPath)

$folders = New-Object System.Collections.Generic.List[string]
$folders.Add("ai-env")
$folders.Add("repos")
if ($IncludeLocal) { $folders.Add("local") }
if ($IncludeScratch) { $folders.Add("scratch") }

$excludedDirNames = @(
    ".stfolder",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".tmp"
)
if ($ExcludeGit) { $excludedDirNames += ".git" }

$excludedFilePatterns = @(
    "^\.env$",
    "^\.env\..+$",
    "^.*\.env$",
    "^keys\.txt$",
    "^auth\.json$",
    "^.*\.pem$",
    "^.*\.key$",
    "^.*\.bak\..*$",
    "^minwork-workspace-\d{8}-\d{4}\.zip$",
    "^\.DS_Store$",
    "^Thumbs\.db$"
)

function Test-IsExcludedPath {
    param(
        [string]$RelativePath,
        [string]$FileName
    )
    $parts = $RelativePath -split '[\\/]'
    foreach ($part in $parts) {
        if ($excludedDirNames -contains $part) {
            return $true
        }
    }
    if ($RelativePath -match '(^|[\\/])\.ai-env[\\/]runtime([\\/]|$)') {
        return $true
    }
    foreach ($pattern in $excludedFilePatterns) {
        if ($FileName -imatch $pattern) {
            return $true
        }
    }
    return $false
}

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  minwork Portable Workspace Packager" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "Workspace Root : $wsRoot"
Write-Host "Folders        : $($folders -join ', ')"
Write-Host "Output Archive : $resolvedOutput"
Write-Host ""

$includedFiles = New-Object System.Collections.Generic.List[object]
$skippedCount = 0
$totalBytes = [long]0

foreach ($folder in $folders) {
    $srcDir = Join-Path $wsRoot $folder
    if (-not (Test-Path -LiteralPath $srcDir -PathType Container)) {
        Write-Warning "Skipping missing folder: $srcDir"
        continue
    }
    $items = Get-ChildItem -LiteralPath $srcDir -Recurse -File -Force -ErrorAction SilentlyContinue
    foreach ($item in $items) {
        if ($item.FullName -ieq $resolvedOutput) {
            $skippedCount++
            continue
        }
        $rel = $item.FullName.Substring($wsRoot.Length).TrimStart('\', '/')
        if (Test-IsExcludedPath -RelativePath $rel -FileName $item.Name) {
            $skippedCount++
            continue
        }
        $includedFiles.Add([PSCustomObject]@{
            FullName     = $item.FullName
            RelativePath = $rel
            Length       = $item.Length
        })
        $totalBytes += $item.Length
    }
}

$sizeMB = [Math]::Round($totalBytes / 1MB, 2)
Write-Host "Included files : $($includedFiles.Count) ($sizeMB MB uncompressed)" -ForegroundColor Green
Write-Host "Excluded files : $skippedCount (secrets, caches, runtime, temp)" -ForegroundColor Yellow

if ($DryRun) {
    Write-Host "`n[DryRun] Archive not written. Remove -DryRun to create: $resolvedOutput" -ForegroundColor DarkGray
    exit 0
}

$outParent = Split-Path -Parent $resolvedOutput
if ($outParent -and -not (Test-Path -LiteralPath $outParent)) {
    New-Item -ItemType Directory -Path $outParent -Force | Out-Null
}
if (Test-Path -LiteralPath $resolvedOutput) {
    Remove-Item -LiteralPath $resolvedOutput -Force
}

Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

$unpackGuide = @"
minwork Portable Workspace Bundle
Generated: $(Get-Date -Format "yyyy-MM-dd HH:mm zzz")
Source: $wsRoot
Included: $($folders -join ', ')

Quick Setup on Another Windows Machine:
1. Extract this archive to a workspace folder (for example, D:\Workspace or C:\Workspace).
2. Update ai-env\config.json "workspaceRoot" to match the extracted path.
3. Install prerequisites if missing: Git, PowerShell 7 (pwsh), Python 3.11+ (or uv), and Antigravity CLI (agy).
4. Apply repo tools for Antigravity from inside ai-env:
   pwsh -NoProfile -File .\scripts\env-repo.ps1 Apply -Client antigravity
5. Verify contracts:
   python -B -m harness.cli check --repo all

Note: Plaintext secrets (.env, keys.txt, auth.json) and caches were excluded automatically.
"@

$zip = [System.IO.Compression.ZipFile]::Open($resolvedOutput, [System.IO.Compression.ZipArchiveMode]::Create)
try {
    $readmeEntry = $zip.CreateEntry("README-UNPACK.txt", [System.IO.Compression.CompressionLevel]::Optimal)
    $writer = New-Object System.IO.StreamWriter($readmeEntry.Open(), (New-Object System.Text.UTF8Encoding($false)))
    try {
        $writer.Write($unpackGuide)
    } finally {
        $writer.Dispose()
    }

    foreach ($entry in $includedFiles) {
        $zipEntryName = $entry.RelativePath.Replace('\', '/')
        [System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile(
            $zip,
            $entry.FullName,
            $zipEntryName,
            [System.IO.Compression.CompressionLevel]::Optimal
        ) | Out-Null
    }
} finally {
    $zip.Dispose()
}

$zipSizeMB = [Math]::Round((Get-Item -LiteralPath $resolvedOutput).Length / 1MB, 2)
Write-Host "`n[OK] Created portable archive: $resolvedOutput ($zipSizeMB MB)" -ForegroundColor Green
