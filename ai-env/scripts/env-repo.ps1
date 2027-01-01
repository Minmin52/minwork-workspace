#requires -Version 7.2
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('Inventory', 'Capture', 'Install', 'Apply')]
    [string]$Action,
    [Parameter(Mandatory)]
    [ValidateSet('codex', 'antigravity')]
    [string]$Client,
    [ValidatePattern('^[a-z0-9][a-z0-9-]{0,63}$')]
    [string]$Group = 'default',
    [ValidateSet('Common', 'Repo')]
    [string]$Scope,
    [string]$RepoRoot = (Get-Location).Path,
    [string[]]$Plugin,
    [string[]]$Skill,
    [string[]]$SkillRoot,
    [string[]]$PluginPath,
    [string[]]$SkillPath,
    [switch]$Publish,
    [switch]$Pull,
    [switch]$PullHome,
    [switch]$Subworkspace,
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
. (Join-Path $PSScriptRoot 'repo-tool-files.ps1')
. (Join-Path $PSScriptRoot 'repo-tool-apply.ps1')

function Invoke-ToolCommand {
    param([string]$WorkingDirectory, [string]$Command, [string[]]$Arguments, [int]$TimeoutSeconds = 0)
    if ($TimeoutSeconds -le 0) {
        Push-Location -LiteralPath $WorkingDirectory
        try {
            $output = & $Command @Arguments
            if ($LASTEXITCODE -ne 0) { throw "$Command $($Arguments -join ' ') failed with exit code $LASTEXITCODE." }
            $output
        } finally { Pop-Location }
        return
    }
    $resolved = (Get-Command $Command -ErrorAction Stop).Source
    $psi = [System.Diagnostics.ProcessStartInfo]::new()
    $psi.FileName = $resolved
    $psi.WorkingDirectory = $WorkingDirectory
    $psi.UseShellExecute = $false
    $psi.RedirectStandardInput = $true
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    foreach ($arg in $Arguments) {
        $null = $psi.ArgumentList.Add($arg)
    }
    $proc = [System.Diagnostics.Process]::Start($psi)
    try {
        $proc.StandardInput.Close()
        $stdoutTask = $proc.StandardOutput.ReadToEndAsync()
        $stderrTask = $proc.StandardError.ReadToEndAsync()
        if (-not $proc.WaitForExit($TimeoutSeconds * 1000)) {
            try { $proc.Kill($true) } catch {}
            $codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
            throw "$Command $($Arguments -join ' ') timed out after ${TimeoutSeconds}s. If running codex inside a restricted sandbox, ensure $codexHome\.tmp is writable or run outside the sandbox."
        }
        $stdout = $stdoutTask.GetAwaiter().GetResult()
        $stderr = $stderrTask.GetAwaiter().GetResult()
        if ($proc.ExitCode -ne 0) {
            $detail = if ($stderr) { " $stderr" } else { '' }
            throw "$Command $($Arguments -join ' ') failed with exit code $($proc.ExitCode).$detail"
        }
        if ($stdout) { $stdout -split "\r?\n" }
    } finally {
        $proc.Dispose()
    }
}

function Get-InstalledPlugins {
    $output = Invoke-ToolCommand $repo $app @('plugin', 'list', '--json') -TimeoutSeconds 30
    $data = ($output -join [Environment]::NewLine) | ConvertFrom-Json -AsHashtable
    if ($Client -eq 'codex') {
        foreach ($entry in $data.installed) {
            [pscustomobject]@{ id = $entry.pluginId; name = $entry.name; version = $entry.version; enabled = $entry.enabled;
                marketplace = $entry.marketplaceName; path = $entry.source.path }
        }
    } else {
        foreach ($entry in $data) {
            [pscustomobject]@{ id = $entry.name; name = $entry.name; version = $entry.version; enabled = $entry.enabled; path = $entry.path }
        }
    }
    $statePath = Get-ToolPath $repo ".ai-env/runtime/$Client.json"
    if (Test-Path -LiteralPath $statePath -PathType Leaf) {
        foreach ($relative in (Read-ToolJson $statePath).Keys) {
            $path = Get-ToolPath $repo $relative
            if (-not (Test-Path -LiteralPath $path -PathType Container)) { continue }
            $metadata = Get-PackageMetadata $path $Client
            [pscustomobject]@{ id = "repo:$($metadata.id)"; name = $metadata.id; version = $metadata.version;
                enabled = $true; path = $path; scope = 'repo' }
        }
    }
}

function Get-InstalledSkills {
    $roots = @($SkillRoot) + @((Get-ToolPath $repo '.agents/skills'), (Join-Path $env:USERPROFILE '.agents/skills'))
    if ($Client -eq 'codex') { $roots += Join-Path $codexDir 'skills' }
    else {
        $roots += @('antigravity-cli/skills', 'skills', 'config/skills') | ForEach-Object { Join-Path $env:USERPROFILE ".gemini/$_" }
        $agySkillsJson = Join-Path $env:USERPROFILE '.gemini/config/skills.json'
        if (Test-Path -LiteralPath $agySkillsJson -PathType Leaf) {
            $doc = Read-ToolJson $agySkillsJson
            if ($doc -and $doc.entries) {
                foreach ($entry in $doc.entries) {
                    if ($entry.path) { $roots += [System.IO.Path]::GetFullPath([string]$entry.path) }
                }
            }
        }
    }
    foreach ($root in ($roots | Where-Object { $_ } | Select-Object -Unique)) {
        if (-not (Test-Path -LiteralPath $root -PathType Container)) { continue }
        foreach ($folder in Get-ChildItem -LiteralPath $root -Directory) {
            $directories = if (Test-Path -LiteralPath (Join-Path $folder.FullName 'SKILL.md') -PathType Leaf) { @($folder) }
                else { @(Get-ChildItem -LiteralPath $folder.FullName -Directory) }
            foreach ($directory in $directories) {
                if (-not (Test-Path -LiteralPath (Join-Path $directory.FullName 'SKILL.md') -PathType Leaf)) { continue }
                [pscustomobject]@{ name = Get-SkillName $directory.FullName; path = $directory.FullName }
            }
        }
    }
}

function Resolve-InstalledPackage {
    param($Installed)
    $registry = Get-ToolPath $repo '.ai-env/plugins.json'
    if (Test-Path -LiteralPath $registry -PathType Leaf) {
        foreach ($entry in (Read-ToolJson $registry).portable) {
            $path = Get-ToolPath $repo $entry.packagePath
            $metadata = Get-PackageMetadata $path $Client
            $catalog = Read-ToolJson (Get-ToolPath $repo "$($entry.marketplacePath)/.agents/plugins/marketplace.json")
            $id = if ($Client -eq 'codex') { "$($metadata.id)@$($catalog.name)" } else { $metadata.id }
            if ($Installed.id -ceq $id -and $Installed.version -ceq $metadata.version) { return $path }
        }
    }
    $paths = @($Installed.path)
    if ($Client -eq 'codex' -and $Installed.marketplace -and $Installed.name) {
        $cache = Join-Path $codexDir "plugins/cache/$($Installed.marketplace)/$($Installed.name)"
        if (Test-Path -LiteralPath $cache -PathType Container) {
            $paths = @(Get-ChildItem -LiteralPath $cache -Directory | ForEach-Object FullName) + $paths
        }
    }
    foreach ($path in ($paths | Where-Object { $_ })) {
        if (-not (Test-Path -LiteralPath $path -PathType Container)) { continue }
        try { $metadata = Get-PackageMetadata $path $Client } catch { continue }
        if ($metadata.id -ceq $Installed.name -and $metadata.version -ceq $Installed.version) { return $path }
    }
    throw "No package files match the installed version of $($Installed.id). Use Install with the reviewed local package."
}

function Save-SelectedTools {
    param([string]$Root, [string]$Manifest, [string[]]$Skills, [string[]]$Packages)
    $selected = Read-ToolGroup $Root $Manifest
    $copies = @(
        foreach ($source in ($Skills | Sort-Object -Unique)) {
            $id = Get-SkillName $source
            $path = ".ai-env/skills/$id"
            [pscustomobject]@{ path = $path; source = $source; type = 'skill' }
            $selected.skills = @($selected.skills | Where-Object { $_.name -cne $id }) + @([ordered]@{ name = $id; path = $path })
        }
        foreach ($source in ($Packages | Sort-Object -Unique)) {
            $metadata = Get-PackageMetadata $source $Client
            $path = ".ai-env/packages/$($metadata.client)/$($metadata.id)/$($metadata.version)"
            [pscustomobject]@{ path = $path; source = $source; type = 'plugin' }
            $selected.plugins = @($selected.plugins | Where-Object {
                $sameName = $_.id -ceq $metadata.id -or $_.id -clike "$($metadata.id)@*"
                -not ($sameName -and ($metadata.client -eq 'portable' -or $_.client -in @($metadata.client, 'portable')))
            }) + @([ordered]@{ id = $metadata.id; version = $metadata.version; client = $metadata.client; packagePath = $path })
        }
    )
    if (@($copies | Group-Object path | Where-Object Count -gt 1).Count) { throw 'Select one source per tool name and version.' }
    foreach ($copy in $copies) {
        $copy | Add-Member -NotePropertyName fingerprint -NotePropertyValue (Get-ToolFingerprint $copy.source)
        $destination = Get-ToolPath $Root $copy.path
        if ($copy.type -eq 'plugin' -and (Test-Path -LiteralPath $destination) -and
            (Get-ToolFingerprint $destination) -cne $copy.fingerprint) { throw "Plugin package changed at the same version: $destination" }
    }
    if ($DryRun) {
        $selected | ConvertTo-Json -Depth 12 | Out-Host
        Write-Host "[DryRun] Would record $Manifest in $Root."
    } else {
        foreach ($copy in $copies) {
            $destination = Get-ToolPath $Root $copy.path
            if ((Test-Path -LiteralPath $destination) -and (Get-ToolFingerprint $destination) -ceq $copy.fingerprint) { continue }
            Copy-ToolTree $Root $copy.path $copy.source
        }
        Write-ToolText (Get-ToolPath $Root $Manifest) (($selected | ConvertTo-Json -Depth 12) + [Environment]::NewLine)
        Write-Host "Recorded $Manifest in $Root."
    }
    @($Manifest) + @($copies.path)
}

function Resolve-WorkspaceTarget {
    param([string]$Directory, [string]$GitTop, [switch]$Subworkspace)
    if ($Subworkspace) { return $Directory }
    if ($GitTop -and $Directory -ne $GitTop) {
        $cursor = $Directory
        while ($cursor -and $cursor -ne $GitTop) {
            if ((Test-Path -LiteralPath (Join-Path $cursor '.ai-env\groups') -PathType Container) -or
                (Test-Path -LiteralPath (Join-Path $cursor '.ai-env-subworkspace') -PathType Leaf)) {
                return $cursor
            }
            $parent = Split-Path -Parent $cursor
            if (-not $parent -or $parent -eq $cursor) { break }
            $cursor = $parent
        }
        return $GitTop
    }
    if ($GitTop) { return $GitTop }
    return $Directory
}

function Get-GitTopLevel {
    param([string]$Root)
    $top = & git -C $Root rev-parse --show-toplevel 2>$null
    if ($LASTEXITCODE -eq 0 -and $top) { return (Get-Item -LiteralPath $top).FullName }
    return $null
}

function Get-PublishTarget {
    param([string]$Root)
    $gitRoot = Get-GitTopLevel $Root
    if (-not $gitRoot) { throw "Not inside a Git repository: $Root" }
    $head = Invoke-ToolCommand $gitRoot 'git' @('rev-parse', 'HEAD')
    $upstream = Invoke-ToolCommand $gitRoot 'git' @('rev-parse', '@{u}')
    if ($head -ne $upstream) { throw 'Sync existing commits with the upstream before using -Publish.' }
    $branch = Invoke-ToolCommand $gitRoot 'git' @('symbolic-ref', 'HEAD')
    $remote = Invoke-ToolCommand $gitRoot 'git' @('for-each-ref', '--format=%(upstream:remotename)', $branch)
    $ref = Invoke-ToolCommand $gitRoot 'git' @('for-each-ref', '--format=%(upstream:remoteref)', $branch)
    if (-not $remote -or $remote -eq '.' -or $ref -notlike 'refs/heads/*') { throw 'Configure a remote upstream before using -Publish.' }
    @{ head = $head; remote = $remote; ref = $ref; gitRoot = $gitRoot }
}

function Publish-SelectedTools {
    param([string]$Root, $Target, [string[]]$Paths)
    $gitRoot = $Target.gitRoot
    if ((Invoke-ToolCommand $gitRoot 'git' @('rev-parse', 'HEAD')) -ne $Target.head) { throw 'Git HEAD changed during capture.' }
    $prefix = ''
    if ($Root -ne $gitRoot) {
        $rel = [IO.Path]::GetRelativePath($gitRoot, $Root).Replace('\', '/')
        if ($rel -and $rel -ne '.') { $prefix = "$rel/" }
    }
    $gitPaths = @($Paths | ForEach-Object { "$prefix$_" })
    Invoke-ToolCommand $gitRoot 'git' (@('add', '--') + $gitPaths) | Out-Null
    & git -C $gitRoot diff --cached --quiet -- @gitPaths
    if ($LASTEXITCODE -eq 0) { Write-Host 'No tool changes to publish.'; return }
    if ($LASTEXITCODE -ne 1) { throw 'Git could not check the selected paths.' }
    Invoke-ToolCommand $gitRoot 'git' (@('commit', '--only', '-m', 'chore(ai-env): update tool group', '--') + $gitPaths) | Out-Host
    Invoke-ToolCommand $gitRoot 'git' @('push', '--no-follow-tags', '--', $Target.remote, "HEAD:$($Target.ref)") | Out-Host
    Write-Host "Published to $($Target.remote)/$($Target.ref)."
}

function Update-ToolCheckout {
    param([string]$Root)
    if ($DryRun) { Write-Host "[DryRun] Would pull $Root with --ff-only." }
    else { Invoke-ToolCommand $Root 'git' @('pull', '--ff-only') | Out-Host }
}

if (($Pull -or $PullHome) -and $Action -ne 'Apply') { throw 'Pull options are for Apply.' }
if ($Publish -and $Action -notin @('Capture', 'Install')) { throw '-Publish is for Capture or Install.' }
if (($Plugin -or $Skill) -and $Action -ne 'Capture') { throw '-Plugin and -Skill are for Capture.' }
if (($PluginPath -or $SkillPath) -and $Action -ne 'Install') { throw '-PluginPath and -SkillPath are for Install.' }
$toolHome = (Get-Item -LiteralPath (Split-Path -Parent $PSScriptRoot)).FullName
$directory = (Get-Item -LiteralPath $RepoRoot).FullName
$gitTop = Get-GitTopLevel $directory
$repo = Resolve-WorkspaceTarget -Directory $directory -GitTop $gitTop -Subworkspace:$Subworkspace
$repoGitTop = if ($gitTop) { $gitTop } else { $repo }
$app = if ($Client -eq 'codex') { 'codex' } else { 'agy' }
$codexDir = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
$groupFile = ".ai-env/groups/$Group.json"
$sharedFile = '.ai-env/shared.json'

if ($Action -eq 'Inventory') {
    [pscustomobject]@{ repo = $repo; client = $Client; plugins = @(Get-InstalledPlugins); skills = @(Get-InstalledSkills) }
    return
}
if ($Action -eq 'Apply') {
    if ($PullHome) { Update-ToolCheckout $toolHome }
    if ($Pull -and (-not $PullHome -or $repoGitTop -ne $toolHome)) { Update-ToolCheckout $repoGitTop }
    if ($Group -ne 'default' -and -not (Test-Path -LiteralPath (Get-ToolPath $repo $groupFile))) {
        throw "Group '$Group' is missing from $repo."
    }
    Set-WorkspaceToolGroup -Repo $repo -ToolHome $toolHome -GroupFile $groupFile -SharedFile $sharedFile -Client $Client -DryRun:$DryRun
    return
}

if ($Action -eq 'Capture' -and -not ($Plugin -or $Skill)) { throw 'Select installed tools with -Plugin or -Skill.' }
if ($Action -eq 'Install' -and -not ($PluginPath -or $SkillPath)) { throw 'Supply a local package with -PluginPath or -SkillPath.' }
if (-not $Scope) {
    if ([Console]::IsInputRedirected) { throw 'Choose the scope before continuing: -Scope Common or -Scope Repo.' }
    $Scope = Read-Host 'Share across all projects (Common) or keep private to this repo (Repo)? [Common/Repo]'
    if ($Scope -notin @('Common', 'Repo')) { throw 'Choose Common or Repo. No tools were recorded.' }
}
$storeRoot = if ($Scope -eq 'Common') { $toolHome } else { $repo }
$manifest = if ($Scope -eq 'Common') { $sharedFile } else { $groupFile }
$publishTarget = if ($Publish) { Get-PublishTarget $storeRoot }
if ($Action -eq 'Capture') {
    $inventory = if ($Plugin) { @(Get-InstalledPlugins) }
    $skills = if ($Skill) { @(Get-InstalledSkills) }
    $PluginPath = @(foreach ($id in $Plugin) {
        $found = @($inventory | Where-Object { $_.id -ceq $id -or $_.name -ceq $id })
        if ($found.Count -ne 1) { throw "Select a unique installed plugin ID: $id" }
        Resolve-InstalledPackage $found[0]
    })
    $SkillPath = @(foreach ($id in $Skill) {
        $found = $skills | Where-Object name -CEQ $id | Select-Object -First 1
        if (-not $found) { throw "Standalone skill not found: $id" }
        $found.path
    })
}
$packages = @($PluginPath | Where-Object { $_ } | ForEach-Object { (Get-Item -LiteralPath $_).FullName })
$skills = @($SkillPath | Where-Object { $_ } | ForEach-Object { (Get-Item -LiteralPath $_).FullName })
$captureLock = $null
if (-not $DryRun) {
    $lockPath = Get-ToolPath $storeRoot '.ai-env/runtime/.capture.lock'
    $null = New-Item -ItemType Directory -Path (Split-Path -Parent $lockPath) -Force
    $captureLock = [IO.FileStream]::new($lockPath, [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::ReadWrite,
        [IO.FileShare]::None, 1, [IO.FileOptions]::DeleteOnClose)
}
try {
    $changes = @(Save-SelectedTools $storeRoot $manifest $skills $packages)
    if ($Publish -and -not $DryRun) { Publish-SelectedTools $storeRoot $publishTarget $changes }
} finally {
    if ($captureLock) { $captureLock.Dispose() }
}
if ($Action -eq 'Install' -and -not $DryRun) {
    Set-WorkspaceToolGroup -Repo $repo -ToolHome $toolHome -GroupFile $groupFile -SharedFile $sharedFile -Client $Client
}
