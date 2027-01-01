#requires -Version 7.2
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('Check', 'VerifyMath', 'RebuildLibrary', 'Doctor')]
    [string]$Action,
    [string]$Repo = 'all',
    [switch]$Json,
    [switch]$NoTelemetry,
    [string]$WorkspaceRoot
)

$ErrorActionPreference = 'Stop'
$aiEnvRoot = Split-Path -Parent $PSScriptRoot
$cli = Join-Path $aiEnvRoot 'harness\cli.py'
$pyArgs = @('-B', '-m', 'harness.cli')
if ($WorkspaceRoot) { $pyArgs += @('--workspace-root', $WorkspaceRoot) }
if ($Json) { $pyArgs += '--json' }
if ($NoTelemetry) { $pyArgs += '--no-telemetry' }

switch ($Action) {
    'Check'          { $pyArgs += @('check', '--repo', $Repo) }
    'VerifyMath'     { $pyArgs += @('verify-math', '--repo', $Repo) }
    'RebuildLibrary' { $pyArgs += @('rebuild-library') }
    'Doctor'         { $pyArgs += @('doctor') }
}

Push-Location -LiteralPath $aiEnvRoot
try {
    & python @pyArgs
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
