#Requires -Version 5.1
<#
.SYNOPSIS
  Universal WPS Office ad, popup, notification, background-wake, clipboard-hijack,
  and shell-clutter blocker for Windows (supports both Microsoft Store MSIX and
  Standalone Desktop installer editions). Safe across multi-machine Syncthing sync.
#>
$ErrorActionPreference = 'Stop'

$machineName = $env:COMPUTERNAME
$backupBase = Join-Path $PSScriptRoot "backup\$machineName"

$msixPkg = Get-AppxPackage *WPSOffice* -ErrorAction SilentlyContinue | Select-Object -First 1
$standaloneRoaming = Join-Path $env:APPDATA "Kingsoft"
$hasStandalone = (Test-Path (Join-Path $standaloneRoaming "office6")) -or (Test-Path "$env:LOCALAPPDATA\Kingsoft\WPS Office") -or (Test-Path "HKCU:\Software\kingsoft\Office\6.0")

if (-not $msixPkg -and -not $hasStandalone) {
  Write-Warning "WPS Office (Store MSIX or Standalone Desktop) was not detected on $machineName."
  return
}

# 1. Stop background WPS processes if no document window is open
$openDocs = Get-Process -ErrorAction SilentlyContinue | Where-Object {
  $_.Name -in @('wps','et','wpp','wpspdf','wpsoffice') -and $_.MainWindowTitle -ne ''
}
if ($openDocs) {
  Write-Warning "Open WPS Office document windows detected on $machineName. Please save and close them, then re-run."
  $openDocs | Select-Object Name, Id, MainWindowTitle | Format-Table -AutoSize
  return
}

Get-Process -ErrorAction SilentlyContinue | Where-Object {
  $_.Name -in @('wps','et','wpp','wpspdf','wpsoffice','wpscloudsvr','wpscenter','wpsnotify','wpsupdate','kwpswnsserver','WpsCloudWakeBootstrap','promecefpluginhost','ksomisc','ksolaunch') -or
  ($_.Path -and $_.Path -match 'Kingsoft|WPSOffice')
} | Stop-Process -Force -ErrorAction SilentlyContinue

# 2. Disable Windows Scheduled Tasks & HKCU Run entries created by WPS
Get-ScheduledTask -ErrorAction SilentlyContinue | Where-Object {
  $_.TaskName -match 'WpsExternal_|WPSOffice|Kingsoft' -or ($_.Actions.Execute -join ' ') -match 'wpscloudsvr|wpsupdate|wpsnotify|wpscenter'
} | ForEach-Object {
  Disable-ScheduledTask -TaskName $_.TaskName -TaskPath $_.TaskPath -ErrorAction SilentlyContinue | Out-Null
  Write-Host "[$machineName] Disabled ScheduledTask: $($_.TaskName)"
}

$runKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run"
if (Test-Path $runKey) {
  $runProps = Get-ItemProperty $runKey
  foreach ($prop in $runProps.PSObject.Properties) {
    if ($prop.Name -notmatch '^PS' -and ($prop.Name -match 'wps|kso|kingsoft' -or "$($prop.Value)" -match 'Kingsoft|WPS Office|wpscloudsvr|wpsnotify')) {
      Remove-ItemProperty -Path $runKey -Name $prop.Name -ErrorAction SilentlyContinue
      Write-Host "[$machineName] Removed HKCU Run startup value: $($prop.Name)"
    }
  }
}

# 3. Block File Explorer '*' Right-Click Shell Extension ({FDAF67DC-F6D8-41FD-BDAC-C594E4DC6D40})
$blockedShellKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Shell Extensions\Blocked"
if (-not (Test-Path $blockedShellKey)) { New-Item -Path $blockedShellKey -Force | Out-Null }
Set-ItemProperty -Path $blockedShellKey -Name "{FDAF67DC-F6D8-41FD-BDAC-C594E4DC6D40}" -Value "WPS Office Shell Extension" -Type String
try {
  if (-not ("ShellNotify" -as [type])) {
    Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public static class ShellNotify {
  [DllImport("shell32.dll")]
  public static extern void SHChangeNotify(int wEventId, uint uFlags, IntPtr dwItem1, IntPtr dwItem2);
}
'@
  }
  [ShellNotify]::SHChangeNotify(0x08000000, 0, [IntPtr]::Zero, [IntPtr]::Zero)
} catch {}

# Shared registry hardening script block (runs inside MSIX container and/or real HKCU)
$registryScriptText = @'
function Set-RegVal($path, $name, $val, $type = 'DWord') {
  if (-not (Test-Path $path)) { New-Item -Path $path -Force | Out-Null }
  Set-ItemProperty -Path $path -Name $name -Value $val -Type $type
}

Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\Common" "NotifySvr" "" "String"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\Common" "newGuideShow" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\FileRadar" "FileRadarGuideSwitch" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\FileRadar" "switch" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\messagepushcenter" "switch" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\messagepushcenter" "pull_switch" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\messagepushcenter" "pull_wns_switch" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\messagepushcenter\wns" "switch" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\officespace" "notifyMemberView" "false" "String"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\officespace\uploaddlgxa" "never_show" "true" "String"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\officespace\ksavepopuptip" "never_show" "true" "String"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\officespace\ksavepopuptip" "fromCommand" "false" "String"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\plugins\advancedexportpdf" "showvip" "false" "String"

$mcKey = "HKCU:\Software\kingsoft\Office\6.0\plugins\multiclipboard"
foreach ($prop in @("defaultDoubleCtrlCChecked","KClipboardGroupCommand","KxClipboardMenuCommand","AITextExtract","AITranslate","OpenInBrowser","QuickSheet","enableUserAgreement")) {
  Set-RegVal $mcKey $prop "false" "String"
}
foreach ($app in @("et","wpp","wps")) {
  Set-RegVal "$mcKey\$app" "KClipboardGroupCommand" "false" "String"
  foreach ($subProp in @("context_menu","finish_paste","right_click","start_tab")) {
    Set-RegVal "$mcKey\$app\KxClipboardMenuCommand" $subProp "false" "String"
  }
}

$pdfKey = "HKCU:\Software\kingsoft\Office\6.0\pdf\Application Settings"
$pdfZeroDwords = @(
  "FloatToolBarVisible","ShowStartUpTaskPane","ShowTaskPane","TipZoomHelper",
  "IsShowPermissionTip","IsSearchMoveTipsNeedShow","ShowSuperNoteTip",
  "ShowExitReadingModeToast","ShowFunTabTips","ShowPageTabTips","ShowTextQueryTips",
  "ShowAddBookmarkShortcutTips","ShowPrintMemberFunction","ShowBillMgrTips",
  "IsShowPdfAssociateGuide","IsShowPdfAssociateEntry","TaskModeTips",
  "TableExtractEnterIsShow","IsShowImportAnnotationTip","AppSettings_IsShowTssEnableTip",
  "ShowKeyboardInputTriggerEditEntry","IsShowImportFormDataTip",
  "AppSettings_AiSearchSwitchStatus","AppSettings_AiSearchIsShowToolTip",
  "AppSettings_PrinterPreProcessingGuide","ShowRecognizePageBubble",
  "AppSettings_ShowInkTextureUsageTip","AppSettings_DeleteWatermarkGuide",
  "AssociatePdfPropmt","CopyProIs_pop","CopyProCompelIs_pop","CopyProCompelIsShow",
  "FileProperty_NeedReport","FileName_NeedReport","FilePageCount_NeedReport",
  "FileContentProperty_NeedReport","UserSoftware_NeedReport","SystemInfo_NeedReport"
)
foreach ($k in $pdfZeroDwords) { Set-RegVal $pdfKey $k 0 "DWord" }
Set-RegVal $pdfKey "TurnOffAutomaticPop" 1 "DWord"
Set-RegVal $pdfKey "TurnoffLabelHints" 1 "DWord"

$etKey = "HKCU:\Software\kingsoft\Office\6.0\et\Application Settings"
foreach ($k in @("IsShowPicCompressDlg","EnableAtOperatorHint","AIInRightMenu","ShowInsertDashBoardGuide","ShowToolRecommendationEntry","ShowAfToolsFeedbackDlg")) {
  Set-RegVal $etKey $k 0 "DWord"
}
Set-RegVal $etKey "AICellEntryHide" 1 "DWord"

$wppKey = "HKCU:\Software\kingsoft\Office\6.0\wpp\Application Settings"
foreach ($k in @("IsShowPicCompressDlg","ShowTipDialog","ShowOnlineTemplateTaskPaneWhenInsertSlide")) {
  Set-RegVal $wppKey $k 0 "DWord"
}

$wpsKey = "HKCU:\Software\kingsoft\Office\6.0\wps\Application Settings"
Set-RegVal $wpsKey "ShowSelectionFloaties" 0 "DWord"
Set-RegVal $wpsKey "DisplayTaskPaneAtStartup" 0 "DWord"
Set-RegVal "HKCU:\Software\kingsoft\Office\6.0\wps\Tooltip" "ShowAutoNumberGuide" 0 "DWord"

$photoKey = "HKCU:\Software\kingsoft\Office\6.0\plugins\photo"
Set-RegVal $photoKey "titleBarMemberTips" "" "String"
Set-RegVal $photoKey "rightTopTipsShow" "false" "String"
Set-RegVal $photoKey "recommendTipsShow" "false" "String"
Set-RegVal $photoKey "checkedCollectImage" "false" "String"
foreach ($p in @("reduceNoPrompt","ocrNoPrompt","cadNoPrompt","reduceSizeNoPrompt")) {
  Set-RegVal $photoKey $p "true" "String"
}

foreach ($cacheKey in @(
  "HKCU:\Software\kingsoft\Office\6.0\Common\SplashCache",
  "HKCU:\Software\kingsoft\Office\6.0\Common\HoneycombCache",
  "HKCU:\Software\kingsoft\Office\6.0\plugins\autopopuptip"
)) {
  if (Test-Path $cacheKey) {
    Get-ChildItem $cacheKey -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
  }
}
'@

# Helper to sanitize and NTFS ACL-lock a Kingsoft Roaming root directory
function Lock-KingsoftRoamingRoot([string]$roamingKingsoftDir, [string]$backupSubDir) {
  $office6 = Join-Path $roamingKingsoftDir "office6"
  if (-not (Test-Path $office6)) { return }
  New-Item -ItemType Directory -Path $backupSubDir -Force | Out-Null

  $cfgDir = Join-Path $office6 "cfg"
  $emergDir = Join-Path $office6 "kemergencychannel"
  $utf8NoBom = New-Object System.Text.UTF8Encoding($false)

  $overrides = @{
    "FileRadar"                        = @{ "open"="off"; "path_chrome"="off"; "path_firefox"="off"; "path_thunderbird"="off"; "tray_open"="off"; "paths"="" }
    "pc_wpsbubble"                     = @{ "open"="off"; "url"="" }
    "pc_messagepushcenter"             = @{ "switch"="off"; "pull_switch"="off"; "pull_wns_switch"="off"; "report_wns"="off" }
    "pc_boostlab"                      = @{ "switch_reactivationtask"="off"; "switch_writeregistertask"="off"; "tasksch_idle"="off"; "tasksch_interval"="off"; "tasksch_startup"="off"; "switch_infocollect"="off"; "reactive_url"="" }
    "pc_autopupup_commontip"           = @{ "switch_et"="off"; "switch_pdf"="off"; "switch_wpp"="off"; "switch_wps"="off"; "daily_max_times"="0"; "daily_max_times_vip"="0" }
    "pc_autopupup_commontip_new"       = @{ "switch"="false"; "max_times"="0"; "max_times_ai"="0" }
    "pc_autopupup_pdfeditingtip_pdf"   = @{ "switchOn"="false"; "maxPopCount"="0" }
    "pc_autopupup_pdfeditorbar_pdf"    = @{ "switch"="off"; "tipcount_max"="0" }
    "pc_startup_guidepane_autopupup"   = @{ "switchOn"="false"; "unlogin_switch"="off"; "maxDailyPopupCount"="0"; "maxPopupCount"="0"; "maxLoginedPopupCount"="0"; "unlogin_maxcount"="0" }
    "Savepopup_PDFConvert"             = @{ "popup"="off"; "loginusershow"="false"; "vipusershow"="false"; "totalcount"="0" }
    "Unvip_Save_Tip"                   = @{ "popup"="off"; "limit"="0" }
    "pc_gopremiumpopup"                = @{ "isH5"="off" }
    "pc_headerUpgradeNotice"           = @{ "new_switch"="off" }
    "prometheus_headbar_premiumguide"  = @{ "show"="off" }
    "PDF_Show_Premium_Guide"           = @{ "switch"="off" }
    "PDF_Annotation_Tips"              = @{ "display_sign_stamp_tips"="false" }
    "pc_pdf_neweditguide"              = @{ "switch"="off"; "bubbleList"="" }
    "pc_photos_ovs"                    = @{ "popup_switch"="off"; "tips_switch"="off" }
    "pc_startpage_activity"            = @{ "switch"="off" }
    "pc_startpage_banner"              = @{ "switch"="off" }
    "pc_startpage_rightpanel"          = @{ "switch"="off" }
    "pc_startpage_roaming_guide"       = @{ "switch"="false" }
    "pc_qing_tray"                     = @{ "defaultVisibleSwitch"="off"; "trayIconPromoteSwitch"="off"; "hoverMenuSwitch"="off"; "exitTrayHideIconOnlySwitch"="off"; "clickOpenWpsSwitch"="off" }
    "pc_qing_tray_hover_menu"          = @{ "switch"="off" }
    "pc_newrolepanel"                  = @{ "entry"="off" }
    "pc_newrolepanel_web"              = @{ "display_web_pay_guide"="false"; "no_login_show_pay"="false" }
    "short_vip_upgrade"                = @{ "maxPopupCount"="0"; "showUpgradeTips"="false" }
    "to_pc_activity_dialog_info"       = @{ "enable"="off" }
    "immersive_translate_tips"         = @{ "commercialize_switch"="off"; "kso_switch"="off" }
    "onlinedocer_xa"                   = @{ "keywordCheck"="off"; "keywordRecommend"="off" }
    "pdf2wordv3"                       = @{ "showcreatelinkdlg"="off"; "showspecialpaymentpage"="off" }
    "pc_force_login"                   = @{ "switch"="off" }
    "readonly_loginreminder"           = @{ "switch"="off" }
    "overseas_asso_protect"            = @{ "silent_excute_protect_switch"="off"; "startpage_settingsmenu_tip_enabled"="off" }
    "uwp_config"                       = @{ "rate_guide"="off"; "shortcut_guide"="off" }
    "pc_cmdtrigger_full_collect"       = @{ "enable"="off" }
    "pc_filecollect"                   = @{ "switch"="off" }
    "pc_locateinfo"                    = @{ "locate_document_info"="off" }
    "shellext_infocollect"             = @{ "kwpsshellext_fullc"="off"; "remixsdk_fullc"="off" }
    "pc_global_settings"               = @{ "online_dcsdk_whitelist"=""; "uninstall_detail"="off" }
    "SmartSpellCheck"                  = @{ "NPSShowByClosePane"="false" }
    "pdfrightsidetoolbar"              = @{ "enable"="off"; "guide_open"="off" }
    "pdfwspv_switch"                   = @{ "switch"="off" }
    "preview_func_switch"              = @{ "switch"="off" }
    "pc_aigc_activity"                 = @{ "aigc_switch"="off"; "chat_pdf_switch"="off" }
    "ai_settings_guidance"             = @{ "visible"="off" }
    "aiocr2pdf_switch"                 = @{ "switch"="off"; "comment_switch"="off"; "edit_switch"="off"; "tip_popup_times"="0" }
    "fillsign_tab_highlight"           = @{ "fillsign_tab_auto_change"="off"; "fillsign_tab_highlight_switch"="off" }
    "pc_kpdfquickphrase"               = @{ "pc_kpdfquickphrase_enabled"="off" }
  }

  if (Test-Path $cfgDir) {
    & icacls.exe $cfgDir /reset /T /Q | Out-Null
    foreach ($fname in @("localconfig.data", "onlineconfig.data")) {
      $fpath = Join-Path $cfgDir $fname
      if (Test-Path $fpath) {
        $dstBackup = Join-Path $backupSubDir "$fname.orig"
        if (-not (Test-Path $dstBackup)) {
          Copy-Item -LiteralPath $fpath -Destination $dstBackup -Force
        }
        attrib.exe -R $fpath
        $raw = [System.IO.File]::ReadAllText($fpath, $utf8NoBom)
        $obj = $raw | ConvertFrom-Json
        foreach ($param in $obj.params) {
          if ($overrides.ContainsKey($param.funcName)) {
            $map = $overrides[$param.funcName]
            foreach ($extra in $param.extras) {
              if ($map.ContainsKey($extra.key)) { $extra.value = $map[$extra.key] }
            }
          }
        }
        $obj.isServerDataChanged = $false
        $outJson = $obj | ConvertTo-Json -Depth 32 -Compress
        [System.IO.File]::WriteAllText($fpath, $outJson, $utf8NoBom)
        attrib.exe +R $fpath
        & icacls.exe $fpath /inheritance:r /grant:r "${env:USERNAME}:(R)" "*S-1-5-18:(R)" "*S-1-5-32-544:(R)" "*S-1-15-2-1:(R)" "*S-1-15-2-2:(R)" | Out-Null
      }
    }
    & icacls.exe $cfgDir /inheritance:r /grant:r "${env:USERNAME}:(OI)(CI)(RX)" "*S-1-5-18:(OI)(CI)(RX)" "*S-1-5-32-544:(OI)(CI)(RX)" "*S-1-15-2-1:(OI)(CI)(RX)" "*S-1-15-2-2:(OI)(CI)(RX)" | Out-Null
  }

  $disabledSaveIni = "[ovs_data]`r`npc_show_interval_max_times=0`r`nresource_show_valid_time=0`r`nresult=disabled`r`n"
  foreach ($dirName in @("operationstrategy", "operationdocstrategy")) {
    $dirPath = Join-Path $office6 $dirName
    if (Test-Path $dirPath) {
      & icacls.exe $dirPath /reset /T /Q | Out-Null
      Get-ChildItem $dirPath -Recurse -File -Filter *.ini -ErrorAction SilentlyContinue | ForEach-Object {
        attrib.exe -R $_.FullName
        [System.IO.File]::WriteAllText($_.FullName, $disabledSaveIni, $utf8NoBom)
        attrib.exe +R $_.FullName
        & icacls.exe $_.FullName /inheritance:r /grant:r "${env:USERNAME}:(R)" "*S-1-5-18:(R)" "*S-1-5-32-544:(R)" "*S-1-15-2-1:(R)" "*S-1-15-2-2:(R)" | Out-Null
      }
      & icacls.exe $dirPath /inheritance:r /grant:r "${env:USERNAME}:(OI)(CI)(RX)" "*S-1-5-18:(OI)(CI)(RX)" "*S-1-5-32-544:(OI)(CI)(RX)" "*S-1-15-2-1:(OI)(CI)(RX)" "*S-1-15-2-2:(OI)(CI)(RX)" | Out-Null
    }
  }

  foreach ($cd in @(
    $emergDir,
    "$office6\kfpccomb",
    "$office6\kccsdkbak",
    "$office6\tiance",
    (Join-Path $roamingKingsoftDir "wps\addons\data\win-x64\kconfigcenter"),
    (Join-Path $roamingKingsoftDir "wps\addons\data\win-i386\kconfigcenter"),
    (Join-Path $roamingKingsoftDir "wps\dcsdk")
  )) {
    if (Test-Path $cd) {
      & icacls.exe $cd /reset /T /Q | Out-Null
      Get-ChildItem $cd -Recurse -File -Force -ErrorAction SilentlyContinue | ForEach-Object {
        attrib.exe -R $_.FullName
        Remove-Item -LiteralPath $_.FullName -Force
      }
      Get-ChildItem $cd -Recurse -Directory -Force -ErrorAction SilentlyContinue | Sort-Object { $_.FullName.Length } -Descending | ForEach-Object {
        Remove-Item -LiteralPath $_.FullName -Force -ErrorAction SilentlyContinue
      }
      & icacls.exe $cd /inheritance:r /grant:r "${env:USERNAME}:(OI)(CI)(RX)" "*S-1-5-18:(OI)(CI)(RX)" "*S-1-5-32-544:(OI)(CI)(RX)" "*S-1-15-2-1:(OI)(CI)(RX)" "*S-1-15-2-2:(OI)(CI)(RX)" | Out-Null
    }
  }

  $msgPushIni = Join-Path $office6 "wps_msg_push.ini"
  if (Test-Path $msgPushIni) {
    & icacls.exe $msgPushIni /reset /Q | Out-Null
    attrib.exe -R $msgPushIni
  }
  [System.IO.File]::WriteAllText($msgPushIni, "[push]`r`nswitch=0`r`nenable=0`r`n", $utf8NoBom)
  attrib.exe +R $msgPushIni
  & icacls.exe $msgPushIni /inheritance:r /grant:r "${env:USERNAME}:(R)" "*S-1-5-18:(R)" "*S-1-5-32-544:(R)" "*S-1-15-2-1:(R)" "*S-1-15-2-2:(R)" | Out-Null
}

# 4A. Apply Microsoft Store MSIX locks if installed
if ($msixPkg) {
  $pfn = $msixPkg.PackageFamilyName
  $aumid = "$pfn!WPSOffice2019"
  $pkgData = Join-Path $env:LOCALAPPDATA "Packages\$pfn"
  Write-Host "[$machineName] Locking Microsoft Store MSIX edition ($($msixPkg.Version))..."

  $startupKey = "HKCU:\Software\Classes\Local Settings\Software\Microsoft\Windows\CurrentVersion\AppModel\SystemAppData\$pfn\WpsCloudWakeLogin"
  if (-not (Test-Path $startupKey)) { New-Item -Path $startupKey -Force | Out-Null }
  Set-ItemProperty -Path $startupKey -Name "State" -Value 1 -Type DWord
  Set-ItemProperty -Path $startupKey -Name "UserEnabledStartupOnce" -Value 1 -Type DWord

  $bgKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\BackgroundAccessApplications\$pfn"
  if (-not (Test-Path $bgKey)) { New-Item -Path $bgKey -Force | Out-Null }
  Set-ItemProperty -Path $bgKey -Name "Disabled" -Value 1 -Type DWord
  Set-ItemProperty -Path $bgKey -Name "DisabledByUser" -Value 1 -Type DWord
  Set-ItemProperty -Path $bgKey -Name "SleepDisabled" -Value 1 -Type DWord
  Set-ItemProperty -Path $bgKey -Name "IgnoreBatterySaver" -Value 0 -Type DWord

  foreach ($notifId in @($aumid, $pfn)) {
    $notifKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Notifications\Settings\$notifId"
    if (-not (Test-Path $notifKey)) { New-Item -Path $notifKey -Force | Out-Null }
    Set-ItemProperty -Path $notifKey -Name "Enabled" -Value 0 -Type DWord
    Set-ItemProperty -Path $notifKey -Name "ShowInActionCenter" -Value 0 -Type DWord
    Set-ItemProperty -Path $notifKey -Name "AllowContentAboveLock" -Value 0 -Type DWord
  }

  $msixInner = @"
try {
  `$null = [Windows.Storage.ApplicationData, Windows.Storage, ContentType=WindowsRuntime]
  `$ls = [Windows.Storage.ApplicationData]::Current.LocalSettings
  `$ls.Values.set_Item("cloudWakeEnabled", `$false)
} catch {}
try {
  `$null = [Windows.ApplicationModel.Background.BackgroundTaskRegistration, Windows.ApplicationModel, ContentType=WindowsRuntime]
  foreach (`$kv in [Windows.ApplicationModel.Background.BackgroundTaskRegistration]::AllTasks) {
    `$kv.Value.Unregister(`$true)
  }
} catch {}
$registryScriptText
"@
  $b64 = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($msixInner))
  Invoke-CommandInDesktopPackage -PackageFamilyName $pfn -AppId "WPSOffice2019" -Command "powershell.exe" -Args "-NoProfile -WindowStyle Hidden -EncodedCommand $b64" -PreventBreakaway
  Start-Sleep -Seconds 3

  Lock-KingsoftRoamingRoot -roamingKingsoftDir (Join-Path $pkgData "LocalCache\Roaming\Kingsoft") -backupSubDir (Join-Path $backupBase "msix")
  Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "*$($msixPkg.Name)*" } | Stop-Process -Force -ErrorAction SilentlyContinue
}

# 4B. Apply Standalone Desktop (.exe) locks if installed
if ($hasStandalone) {
  Write-Host "[$machineName] Locking Standalone Desktop edition..."
  & ([ScriptBlock]::Create($registryScriptText))
  foreach ($notifId in @("Kingsoft.WPS.Office", "WPS Office")) {
    $notifKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Notifications\Settings\$notifId"
    if (Test-Path $notifKey) {
      Set-ItemProperty -Path $notifKey -Name "Enabled" -Value 0 -Type DWord
      Set-ItemProperty -Path $notifKey -Name "ShowInActionCenter" -Value 0 -Type DWord
    }
  }
  Lock-KingsoftRoamingRoot -roamingKingsoftDir $standaloneRoaming -backupSubDir (Join-Path $backupBase "standalone")
}

# 5. Apply Windows IFEO kernel-level block on ad/bubble/wake executables (prompts UAC once if needed)
$ifeoScript = Join-Path $PSScriptRoot "apply-ifeo-admin.ps1"
$ifeoCheck = (Get-ItemProperty "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\wpscenter.exe" -ErrorAction SilentlyContinue).Debugger
if ((Test-Path $ifeoScript) -and -not $ifeoCheck) {
  Write-Host "[$machineName] Requesting UAC elevation to apply IFEO block on wpscenter.exe and push servers..."
  $isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
  if ($isAdmin) {
    & $ifeoScript
  } else {
    Start-Process -FilePath "powershell.exe" -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "`"$ifeoScript`"") -Verb RunAs -Wait
  }
}

Write-Host "[$machineName] WPS Office full ad, popup, notification, and background lock completed successfully."
