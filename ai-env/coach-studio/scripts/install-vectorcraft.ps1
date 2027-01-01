#requires -Version 7.0
<#
.SYNOPSIS
    Download, verify SHA-256, and extract portable VectorCraft binaries into D:\Antigravity\tools\vectorcraft.
.DESCRIPTION
    Downloads the official Windows x64 portable zip and SHA256SUMS.txt from storytold/vectorcraft,
    verifies the SHA-256 checksum before extraction, extracts into v<Version>, and updates the
    current junction. Does not register vectorcraft_thumbnail_handler.dll.
#>
[CmdletBinding()]
param(
    [string]$Version = '0.27.0',
    [string]$InstallRoot = 'D:\Antigravity\tools\vectorcraft',
    [switch]$Force,
    [switch]$VerifyOnly
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$tag = "v$Version"
$assetName = "vectorcraft-$Version-windows-x64-portable.zip"
$sumsName = 'SHA256SUMS.txt'
$versionDir = Join-Path $InstallRoot "v$Version"
$currentLink = Join-Path $InstallRoot 'current'
$cacheDir = Join-Path $InstallRoot 'downloads'

function Assert-PortableLayout {
    param([string]$TargetDir)
    $required = @(
        'vectorcraft.exe',
        'vectorcraft-cli.exe',
        'portable.txt'
    )
    $missing = @()
    foreach ($rel in $required) {
        if (-not (Test-Path -LiteralPath (Join-Path $TargetDir $rel) -PathType Leaf)) {
            $missing += $rel
        }
    }
    if (-not (Test-Path -LiteralPath (Join-Path $TargetDir 'fonts') -PathType Container)) {
        $missing += 'fonts\'
    }
    if ($missing.Count -gt 0) {
        throw "Portable VectorCraft layout incomplete at '$TargetDir'. Missing: $($missing -join ', ')"
    }
}

function Get-ExpectedHash {
    param([string]$SumsPath, [string]$FileName)
    $pattern = "^([0-9a-fA-F]{64})\s+\*?$([regex]::Escape($FileName))\s*$"
    foreach ($line in Get-Content -LiteralPath $SumsPath -Encoding UTF8) {
        if ($line -match $pattern) {
            return $Matches[1].ToLowerInvariant()
        }
    }
    throw "SHA-256 entry for '$FileName' not found in '$SumsPath'."
}

function Update-CurrentJunction {
    param([string]$LinkPath, [string]$TargetPath)
    $resolvedTarget = (Resolve-Path -LiteralPath $TargetPath).Path
    if (Test-Path -LiteralPath $LinkPath) {
        $item = Get-Item -LiteralPath $LinkPath -Force
        if ($item.LinkType -eq 'Junction' -or $item.LinkType -eq 'SymbolicLink') {
            $item.Delete()
        } elseif ($item.PSIsContainer) {
            Remove-Item -LiteralPath $LinkPath -Recurse -Force
        } else {
            Remove-Item -LiteralPath $LinkPath -Force
        }
    }
    $null = New-Item -ItemType Junction -Path $LinkPath -Target $resolvedTarget
    Write-Host "[OK] Junction updated: $LinkPath -> $resolvedTarget" -ForegroundColor Green
}

if ($VerifyOnly) {
    Assert-PortableLayout -TargetDir $currentLink
    Write-Host "[OK] Verified portable VectorCraft at $currentLink" -ForegroundColor Green
    $cliExe = Join-Path $currentLink 'vectorcraft-cli.exe'
    $helpLines = @(& $cliExe --help)
    if ($LASTEXITCODE -ne 0) {
        throw "vectorcraft-cli.exe verification failed with exit code $LASTEXITCODE."
    }
    $helpLines | Select-Object -First 3
    exit 0
}

if ((Test-Path -LiteralPath $versionDir) -and -not $Force) {
    Assert-PortableLayout -TargetDir $versionDir
    Update-CurrentJunction -LinkPath $currentLink -TargetPath $versionDir
    Write-Host "[OK] VectorCraft $tag already installed at $versionDir (use -Force to reinstall)." -ForegroundColor Green
    exit 0
}

New-Item -ItemType Directory -Force -Path $InstallRoot, $cacheDir | Out-Null

$zipPath = Join-Path $cacheDir $assetName
$sumsPath = Join-Path $cacheDir $sumsName

if ($Force -or -not (Test-Path -LiteralPath $sumsPath -PathType Leaf)) {
    if (Test-Path -LiteralPath $sumsPath) { Remove-Item -LiteralPath $sumsPath -Force }
    $ghCmd = Get-Command gh -ErrorAction SilentlyContinue
    if ($ghCmd) {
        Write-Host "[Download] Fetching $sumsName via gh release download ($tag)..."
        & $ghCmd.Source release download $tag --repo 'storytold/vectorcraft' --pattern $sumsName --dir $cacheDir --clobber
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "gh release download failed for $sumsName; falling back to Invoke-WebRequest."
            $sumsUrl = "https://github.com/storytold/vectorcraft/releases/download/$tag/$sumsName"
            Invoke-WebRequest -Uri $sumsUrl -OutFile $sumsPath -UseBasicParsing
        }
    } else {
        $sumsUrl = "https://github.com/storytold/vectorcraft/releases/download/$tag/$sumsName"
        Write-Host "[Download] Fetching $sumsUrl..."
        Invoke-WebRequest -Uri $sumsUrl -OutFile $sumsPath -UseBasicParsing
    }
}

$expectedHash = Get-ExpectedHash -SumsPath $sumsPath -FileName $assetName

$needZip = $Force -or -not (Test-Path -LiteralPath $zipPath -PathType Leaf)
if (-not $needZip) {
    $existingHash = (Get-FileHash -LiteralPath $zipPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($existingHash -ne $expectedHash) {
        Write-Warning "Cached zip checksum mismatch ($existingHash != $expectedHash). Re-downloading."
        $needZip = $true
    }
}

if ($needZip) {
    if (Test-Path -LiteralPath $zipPath) { Remove-Item -LiteralPath $zipPath -Force }
    $ghCmd = Get-Command gh -ErrorAction SilentlyContinue
    if ($ghCmd) {
        Write-Host "[Download] Fetching $assetName via gh release download ($tag)..."
        & $ghCmd.Source release download $tag --repo 'storytold/vectorcraft' --pattern $assetName --dir $cacheDir --clobber
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "gh release download failed for $assetName; falling back to Invoke-WebRequest."
            $zipUrl = "https://github.com/storytold/vectorcraft/releases/download/$tag/$assetName"
            Invoke-WebRequest -Uri $zipUrl -OutFile $zipPath -UseBasicParsing
        }
    } else {
        $zipUrl = "https://github.com/storytold/vectorcraft/releases/download/$tag/$assetName"
        Write-Host "[Download] Fetching $zipUrl..."
        Invoke-WebRequest -Uri $zipUrl -OutFile $zipPath -UseBasicParsing
    }
}

$actualHash = (Get-FileHash -LiteralPath $zipPath -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actualHash -ne $expectedHash) {
    throw "SHA-256 verification FAILED for $assetName! Expected $expectedHash, got $actualHash."
}
Write-Host "[OK] SHA-256 verified: $actualHash" -ForegroundColor Green

$tempExtract = Join-Path $InstallRoot ".extract-$Version-$PID"
if (Test-Path -LiteralPath $tempExtract) { Remove-Item -LiteralPath $tempExtract -Recurse -Force }
New-Item -ItemType Directory -Force -Path $tempExtract | Out-Null

try {
    Write-Host "[Extract] Extracting $assetName..."
    Expand-Archive -LiteralPath $zipPath -DestinationPath $tempExtract -Force

    # Portable zip may contain either top-level binaries or a single nested directory
    $sourceDir = $tempExtract
    $topExe = Join-Path $tempExtract 'vectorcraft-cli.exe'
    if (-not (Test-Path -LiteralPath $topExe -PathType Leaf)) {
        $nested = @(Get-ChildItem -LiteralPath $tempExtract -Directory)
        if ($nested.Count -eq 1 -and (Test-Path -LiteralPath (Join-Path $nested[0].FullName 'vectorcraft-cli.exe') -PathType Leaf)) {
            $sourceDir = $nested[0].FullName
        } else {
            throw "Extracted archive does not contain vectorcraft-cli.exe at root or single top-level directory."
        }
    }

    Assert-PortableLayout -TargetDir $sourceDir

    if (Test-Path -LiteralPath $versionDir) {
        Remove-Item -LiteralPath $versionDir -Recurse -Force
    }
    Move-Item -LiteralPath $sourceDir -Destination $versionDir
    New-Item -ItemType Directory -Force -Path (Join-Path $versionDir 'VectorCraftData') | Out-Null
} finally {
    if (Test-Path -LiteralPath $tempExtract) {
        Remove-Item -LiteralPath $tempExtract -Recurse -Force
    }
}

Update-CurrentJunction -LinkPath $currentLink -TargetPath $versionDir
Assert-PortableLayout -TargetDir $currentLink

Write-Host "[OK] Portable VectorCraft $tag installed cleanly to $versionDir (junction: $currentLink)." -ForegroundColor Green
Write-Host "[Note] Thumbnail handler DLL was NOT registered (per portable isolation policy)." -ForegroundColor DarkGray
