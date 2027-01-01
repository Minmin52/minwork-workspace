#Requires -Version 5.1
<#
.SYNOPSIS
  Blocks WPS Office ad, bubble, and background-wake executables via Windows IFEO
  (Image File Execution Options). Requires Administrator privileges.
#>
param(
  [switch]$Remove
)

$ErrorActionPreference = 'Stop'

$targets = @(
  'wpscenter.exe',
  'kwpswnsserver.exe',
  'WpsCloudWakeBootstrap.exe',
  'wpsnotify.exe',
  'wpsupdate.exe'
)

$ifeoBase = 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options'
$silentNoOp = "$env:SystemRoot\System32\systray.exe"

foreach ($exe in $targets) {
  $keyPath = Join-Path $ifeoBase $exe
  if ($Remove) {
    if (Test-Path $keyPath) {
      Remove-ItemProperty -Path $keyPath -Name 'Debugger' -ErrorAction SilentlyContinue
      # Remove key if empty
      $props = (Get-Item $keyPath -ErrorAction SilentlyContinue).Property
      if (-not $props -or $props.Count -eq 0) {
        Remove-Item -Path $keyPath -Force -ErrorAction SilentlyContinue
      }
    }
  } else {
    if (-not (Test-Path $keyPath)) {
      New-Item -Path $keyPath -Force | Out-Null
    }
    Set-ItemProperty -Path $keyPath -Name 'Debugger' -Value $silentNoOp -Type String
  }
}
