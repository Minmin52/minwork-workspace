#Requires -Version 5.1
<#
.SYNOPSIS
  Unlocks NTFS ACLs on WPS Office config/cache folders for the current machine,
  restores per-machine original backups, and unblocks the Explorer shell extension.
#>
$ErrorActionPreference = 'Stop'

$machineName = $env:COMPUTERNAME
$backupBase = Join-Path $PSScriptRoot "backup\$machineName"

function Unlock-KingsoftRoamingRoot([string]$roamingKingsoftDir, [string]$backupSubDir) {
  $office6 = Join-Path $roamingKingsoftDir "office6"
  if (-not (Test-Path $office6)) { return }

  $targets = @(
    "$office6\cfg",
    "$office6\kemergencychannel",
    "$office6\operationstrategy",
    "$office6\operationdocstrategy",
    "$office6\kfpccomb",
    "$office6\kccsdkbak",
    "$office6\tiance",
    "$office6\wps_msg_push.ini",
    (Join-Path $roamingKingsoftDir "wps\addons\data\win-x64\kconfigcenter"),
    (Join-Path $roamingKingsoftDir "wps\addons\data\win-i386\kconfigcenter"),
    (Join-Path $roamingKingsoftDir "wps\dcsdk")
  )

  foreach ($target in $targets) {
    if (Test-Path $target) {
      & icacls.exe $target /reset /T /Q | Out-Null
      Get-ChildItem $target -Recurse -File -Force -ErrorAction SilentlyContinue | ForEach-Object {
        attrib.exe -R $_.FullName
      }
      attrib.exe -R $target
    }
  }

  foreach ($file in @("localconfig.data", "onlineconfig.data")) {
    $orig = Join-Path $backupSubDir "$file.orig"
    $dst = Join-Path "$office6\cfg" $file
    if (Test-Path $orig) {
      Copy-Item -LiteralPath $orig -Destination $dst -Force
    }
  }
}

$msixPkg = Get-AppxPackage *WPSOffice* -ErrorAction SilentlyContinue | Select-Object -First 1
if ($msixPkg) {
  $pkgData = Join-Path $env:LOCALAPPDATA "Packages\$($msixPkg.PackageFamilyName)"
  Unlock-KingsoftRoamingRoot -roamingKingsoftDir (Join-Path $pkgData "LocalCache\Roaming\Kingsoft") -backupSubDir (Join-Path $backupBase "msix")
}

$standaloneRoaming = Join-Path $env:APPDATA "Kingsoft"
if (Test-Path $standaloneRoaming) {
  Unlock-KingsoftRoamingRoot -roamingKingsoftDir $standaloneRoaming -backupSubDir (Join-Path $backupBase "standalone")
}

$blockedShellKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Shell Extensions\Blocked"
if (Test-Path $blockedShellKey) {
  Remove-ItemProperty -Path $blockedShellKey -Name "{FDAF67DC-F6D8-41FD-BDAC-C594E4DC6D40}" -ErrorAction SilentlyContinue
}

$ifeoScript = Join-Path $PSScriptRoot "apply-ifeo-admin.ps1"
$ifeoCheck = (Get-ItemProperty "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\wpscenter.exe" -ErrorAction SilentlyContinue).Debugger
if ((Test-Path $ifeoScript) -and $ifeoCheck) {
  $isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
  if ($isAdmin) {
    & $ifeoScript -Remove
  } else {
    Start-Process -FilePath "powershell.exe" -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "`"$ifeoScript`"", "-Remove") -Verb RunAs -Wait
  }
}

Write-Host "[$machineName] WPS Office ACL locks removed and original configuration restored."
