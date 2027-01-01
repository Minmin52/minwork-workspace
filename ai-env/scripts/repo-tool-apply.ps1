function Merge-ToolBlock {
    param([string]$Text, [string]$Begin, [string]$End, [string[]]$Body)
    $nl = [Environment]::NewLine
    $pattern = '(?ms)^' + [regex]::Escape($Begin) + '\r?\n.*?^' + [regex]::Escape($End) + '[ \t]*(?:\r?\n|$)'
    $matches = [regex]::Matches($Text, $pattern)
    if ($matches.Count -gt 1 -or ($matches.Count -eq 0 -and ($Text.Contains($Begin) -or $Text.Contains($End)))) {
        throw "Invalid managed block: $Begin"
    }
    $block = if ($Body.Count) { (@($Begin) + $Body + @($End, '')) -join $nl } else { '' }
    if ($matches.Count) {
        $match = $matches[0]
        return $Text.Substring(0, $match.Index) + $block + $Text.Substring($match.Index + $match.Length)
    }
    if (-not $block) { return $Text }
    if (-not $Text) { return $block }
    $Text.TrimEnd([char]13, [char]10) + $nl + $nl + $block
}

function Get-WorkspaceCodexConfig {
    param([string]$Repo, $Plugins)
    $marketplacePath = Get-ToolPath $Repo '.agents/plugins/marketplace.json'
    $configPath = Get-ToolPath $Repo '.codex/config.toml'
    $fingerprints = [ordered]@{}
    foreach ($name in ($Plugins.Keys | Sort-Object)) { $fingerprints[$name] = Get-ToolFingerprint $Plugins[$name] }
    $identity = $Repo.ToLowerInvariant() + ($fingerprints | ConvertTo-Json -Compress)
    $checkoutId = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData(
        [Text.Encoding]::UTF8.GetBytes($identity))).Substring(0, 16).ToLowerInvariant()
    $managedName = "ai-env-$checkoutId"
    $marketplace = if (Test-Path -LiteralPath $marketplacePath -PathType Leaf) { Read-ToolJson $marketplacePath }
        else { [ordered]@{ name = $managedName; plugins = @() } }
    if ($marketplace.name -cnotmatch '^[A-Za-z0-9][A-Za-z0-9._-]*$' -or $marketplace.plugins -isnot [array]) {
        throw "Invalid Codex marketplace: $marketplacePath"
    }
    $unmanaged = @($marketplace.plugins | Where-Object { $_.source.path -cnotlike './.ai-env/runtime/codex/*' })
    if ($unmanaged.Count -eq 0 -and $marketplace.name -cmatch '^ai-env-[0-9a-f]{12,16}$') { $marketplace.name = $managedName }
    $tables = @(foreach ($name in ($Plugins.Keys | Sort-Object)) {
        if ($unmanaged | Where-Object name -CEQ $name) { throw "Codex marketplace already has an unmanaged plugin named '$name'." }
        $pluginId = "$name@$($marketplace.name)"
        "[plugins.""$pluginId""]"
        'enabled = true'
        ''
    })
    $managed = @(foreach ($name in ($Plugins.Keys | Sort-Object)) {
        [ordered]@{
            name = $name
            source = @{ source = 'local'; path = "./.ai-env/runtime/codex/$name" }
            policy = @{ installation = 'AVAILABLE'; authentication = 'ON_INSTALL' }
            category = 'Productivity'
        }
    })
    $marketplace.plugins = $unmanaged + $managed
    $base = if (Test-Path -LiteralPath $configPath -PathType Leaf) { [IO.File]::ReadAllText($configPath) } else { '' }
    $begin = '# BEGIN AI-ENV REPO PLUGINS'
    $end = '# END AI-ENV REPO PLUGINS'
    $outside = Merge-ToolBlock $base $begin $end @()
    foreach ($name in $Plugins.Keys) {
        $key = [regex]::Escape("$name@$($marketplace.name)")
        if ($outside -match "(?m)^\s*\[plugins\s*\.\s*['""]$key['""]\s*\]") { throw "Codex config already sets '$name' outside its managed block." }
    }
    @{
        marketplacePath = $marketplacePath
        marketplace = ($marketplace | ConvertTo-Json -Depth 20) + [Environment]::NewLine
        configPath = $configPath
        config = Merge-ToolBlock $base $begin $end $tables
        name = $marketplace.name
        fingerprints = $fingerprints
    }
}

function Initialize-CodexToolCache {
    param($Config, $Plugins)
    $profileDir = if ($env:CODEX_HOME) { [IO.Path]::GetFullPath($env:CODEX_HOME) } else { Join-Path $env:USERPROFILE '.codex' }
    foreach ($name in $Plugins.Keys) {
        $source = $Plugins[$name]
        $version = (Get-PackageMetadata $source 'codex').version
        $relative = "plugins/cache/$($Config.name)/$name/$version"
        $target = Get-ToolPath $profileDir $relative
        if (Test-Path -LiteralPath $target) {
            if ((Get-ToolFingerprint $target) -cne $Config.fingerprints[$name]) { throw "A Codex cache entry differs from the reviewed plugin: $target" }
            continue
        }
        # Cache the local package without adding a user-level marketplace or enabling the plugin globally.
        Copy-ToolTree $profileDir $relative $source 'tmp/ai-env'
    }
}

function Update-WorkspaceToolExcludes {
    param([string]$Repo, $Skills)
    $gitTopRaw = & git -C $Repo rev-parse --show-toplevel 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $gitTopRaw) { return }
    $gitTop = (Get-Item -LiteralPath $gitTopRaw).FullName
    $gitDirRaw = & git -C $Repo rev-parse --git-dir 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $gitDirRaw) { return }
    $gitDir = if ([IO.Path]::IsPathRooted($gitDirRaw)) { $gitDirRaw } else { [IO.Path]::GetFullPath((Join-Path $Repo $gitDirRaw)) }
    $exclude = Join-Path $gitDir 'info\exclude'

    $rel = [IO.Path]::GetRelativePath($gitTop, $Repo).Replace('\', '/')
    $relPrefix = if ($rel -and $rel -ne '.') { "$rel/" } else { '' }
    $markerSuffix = if ($relPrefix) { ": $($relPrefix.TrimEnd('/'))" } else { '' }
    $beginMarker = "# BEGIN AI-ENV GENERATED TOOLS$markerSuffix"
    $endMarker = "# END AI-ENV GENERATED TOOLS$markerSuffix"

    $agyState = Get-ToolPath $Repo '.ai-env/runtime/antigravity.json'
    $pluginPaths = if (Test-Path -LiteralPath $agyState -PathType Leaf) { (Read-ToolJson $agyState).Keys }
    $codexFiles = @(foreach ($relFile in @('.agents/plugins/marketplace.json', '.codex/config.toml')) {
        if (Test-Path -LiteralPath (Get-ToolPath $Repo $relFile) -PathType Leaf) {
            $repoRelFile = "$relPrefix$relFile"
            $null = & git -C $gitTop ls-files --error-unmatch -- $repoRelFile 2>$null
            if ($LASTEXITCODE -ne 0) { "/$repoRelFile" }
        }
    })
    $paths = @((@("/$relPrefix.ai-env/runtime/") + @((@($Skills.Keys) + @($pluginPaths)) |
        Where-Object { $_ -cmatch '^\.agents/(skills|plugins)/[a-z0-9][a-z0-9-]*$' } |
        ForEach-Object { "/$relPrefix$_/" }) + $codexFiles) | Sort-Object -Unique)
    $text = if (Test-Path -LiteralPath $exclude -PathType Leaf) { [IO.File]::ReadAllText($exclude) } else { '' }
    Write-ToolText $exclude (Merge-ToolBlock $text $beginMarker $endMarker $paths)
}

function Set-WorkspaceToolGroup {
    param([string]$Repo, [string]$ToolHome, [string]$GroupFile, [string]$SharedFile, [string]$Client, [switch]$DryRun)
    $layers = @(
        @{ root = $ToolHome; group = Read-ToolGroup $ToolHome $SharedFile },
        @{ root = $Repo; group = Read-ToolGroup $Repo $GroupFile }
    )
    $skills = [ordered]@{}
    $plugins = [ordered]@{}
    foreach ($layer in $layers) {
        foreach ($entry in $layer.group.skills) {
            if ($entry.name -cnotmatch '^[a-z0-9][a-z0-9-]*$') { throw "Invalid skill name: $($entry.name)" }
            $source = Get-ToolPath $layer.root $entry.path
            if ((Get-SkillName $source) -cne $entry.name) { throw "Skill name does not match its group entry: $source" }
            $skills[".agents/skills/$($entry.name)"] = $source
        }
        foreach ($entry in $layer.group.plugins) {
            if ($entry.client -notin @('portable', 'codex', 'antigravity')) { throw "Invalid plugin client: $($entry.client)" }
            if ($entry.client -notin @($Client, 'portable')) { continue }
            if (-not $entry.packagePath) { throw "Capture $($entry.id) again from its installed package before applying this older group." }
            $source = Get-ToolPath $layer.root $entry.packagePath
            $metadata = Get-PackageMetadata $source $Client
            if ($entry.id -cne $metadata.id -or $entry.version -cne $metadata.version -or $entry.client -cne $metadata.client) {
                throw "Plugin name, version or client differs from the group: $source"
            }
            $plugins[$entry.id] = $source
        }
    }
    $prefix = if ($Client -eq 'codex') { '.ai-env/runtime/codex/' } else { '.agents/plugins/' }
    $paths = [ordered]@{}
    foreach ($name in $plugins.Keys) { $paths["$prefix$name"] = $plugins[$name] }
    $skillState = Get-ToolPath $Repo '.ai-env/runtime/skills.json'
    $pluginState = Get-ToolPath $Repo ".ai-env/runtime/$Client.json"
    $instructions = Get-ToolPath $Repo 'AGENTS.md'
    $rules = Get-Content -LiteralPath (Get-ToolPath $ToolHome 'core/rules/TOOL-SCOPE.md') -Encoding utf8
    $original = if (Test-Path -LiteralPath $instructions -PathType Leaf) { [IO.File]::ReadAllText($instructions) } else { '' }
    $newInstructions = Merge-ToolBlock $original '<!-- BEGIN AI-ENV TOOL SCOPE -->' '<!-- END AI-ENV TOOL SCOPE -->' $rules

    $lock = $null
    if (-not $DryRun) {
        $lockPath = Get-ToolPath $Repo '.ai-env/runtime/.apply.lock'
        $null = New-Item -ItemType Directory -Path (Split-Path -Parent $lockPath) -Force
        $lock = [IO.FileStream]::new($lockPath, [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None, 1,
            [IO.FileOptions]::DeleteOnClose)
    }
    try {
        $oldSkills = if (Test-Path -LiteralPath $skillState -PathType Leaf) { Read-ToolJson $skillState } else { @{} }
        $oldPlugins = if (Test-Path -LiteralPath $pluginState -PathType Leaf) { Read-ToolJson $pluginState } else { @{} }
        $skillChanges = @(Get-WorkspaceChange $Repo $skills $oldSkills '.agents/skills/')
        $pluginChanges = @(Get-WorkspaceChange $Repo $paths $oldPlugins $prefix)
        $codex = if ($Client -eq 'codex') { Get-WorkspaceCodexConfig $Repo $plugins }
        if ($DryRun) {
            Write-Host "[DryRun] Would apply $Client tools in $Repo."
            ($skillChanges + $pluginChanges) | ForEach-Object { Write-Host "$($_.operation) $($_.path)" }
            return
        }
        if ($codex) { Initialize-CodexToolCache $codex $plugins }
        $nextSkills = Invoke-WorkspaceChanges $Repo $skillChanges
        Write-ToolText $skillState (($nextSkills | ConvertTo-Json) + [Environment]::NewLine)
        $nextPlugins = Invoke-WorkspaceChanges $Repo $pluginChanges
        Write-ToolText $pluginState (($nextPlugins | ConvertTo-Json) + [Environment]::NewLine)
        if ($codex) {
            Write-ToolText $codex.marketplacePath $codex.marketplace
            Write-ToolText $codex.configPath $codex.config
        }
        Write-ToolText $instructions $newInstructions
        Update-WorkspaceToolExcludes $Repo $nextSkills
        Write-Host "Applied workspace configuration for $Client. Skills: $($skills.Keys.Count). Plugins: $($plugins.Keys -join ', ')."
    } finally {
        if ($lock) { $lock.Dispose() }
    }
}
