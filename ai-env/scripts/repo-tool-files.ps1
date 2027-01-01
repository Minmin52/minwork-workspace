function Get-ToolPath {
    param([string]$Root, [string]$RelativePath)
    $path = $Root
    if (-not $RelativePath -or [IO.Path]::IsPathRooted($RelativePath)) { throw "Expected a relative tool path: $RelativePath" }
    foreach ($part in ($RelativePath -split '[\\/]' | Where-Object { $_ -and $_ -ne '.' })) {
        if ($part -eq '..' -or $part.Contains(':') -or $part.TrimEnd(' ', '.') -ne $part) {
            throw "Tool path escapes its root or contains an invalid component: $RelativePath"
        }
        $path = Join-Path $path $part
        $item = Get-Item -LiteralPath $path -Force -ErrorAction SilentlyContinue
        if ($item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw "Tool path crosses a link: $path" }
    }
    $path
}

function Read-ToolJson {
    param([string]$Path)
    Get-Content -LiteralPath $Path -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable
}

function Write-ToolText {
    param([string]$Path, [string]$Text)
    if ((Test-Path -LiteralPath $Path -PathType Leaf) -and [IO.File]::ReadAllText($Path) -ceq $Text) { return }
    $null = New-Item -ItemType Directory -Path (Split-Path -Parent $Path) -Force
    $temp = "$Path.$([guid]::NewGuid().ToString('N')).tmp"
    try {
        [IO.File]::WriteAllText($temp, $Text)
        [IO.File]::Move($temp, $Path, $true)
    } finally {
        if (Test-Path -LiteralPath $temp -PathType Leaf) { Remove-Item -LiteralPath $temp -Force }
    }
}

function Get-ToolFiles {
    param([string]$Path)
    $root = Get-Item -LiteralPath $Path -Force
    if (-not $root.PSIsContainer -or ($root.Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw "Expected a regular tool folder: $Path" }
    foreach ($item in Get-ChildItem -LiteralPath $Path -Recurse -Force) {
        if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -or
            $item.Name -match '^(\.git|\.env($|\.)|auth\.json|credentials\.json|keys\.txt|id_(rsa|ed25519|ecdsa)$)' -or
            $item.Extension -in @('.key', '.pem', '.pfx', '.p12')) {
            throw "Review and remove the link or credential file before sharing this tool: $($item.FullName)"
        }
        if (-not $item.PSIsContainer -and
            $item.Name -notin @('desktop.ini', 'Thumbs.db', '.DS_Store') -and
            $item.Extension -notin @('.pyc', '.pyo') -and
            $item.FullName -notmatch '[\\/]__pycache__([\\/]|$)') { $item }
    }
}

function Get-ToolFingerprint {
    param([string]$Path)
    $lines = Get-ToolFiles $Path | Sort-Object FullName | ForEach-Object {
        "$([IO.Path]::GetRelativePath($Path, $_.FullName)) $((Get-FileHash -LiteralPath $_.FullName).Hash)"
    }
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($lines -join "`n")))
}

function Copy-ToolTree {
    param([string]$Root, [string]$RelativePath, [string]$Source, [string]$StagingRoot = '.ai-env/runtime')
    $destination = Get-ToolPath $Root $RelativePath
    if ($destination -eq $Source) { return }
    $token = [guid]::NewGuid().ToString('N')
    $stagingPath = "$StagingRoot/stage-$token"
    $backupPath = "$StagingRoot/backup-$token"
    $staging = Get-ToolPath $Root $stagingPath
    $backup = Get-ToolPath $Root $backupPath
    try {
        foreach ($file in Get-ToolFiles $Source) {
            $target = Join-Path $staging ([IO.Path]::GetRelativePath($Source, $file.FullName))
            $null = New-Item -ItemType Directory -Path (Split-Path -Parent $target) -Force
            Copy-Item -LiteralPath $file.FullName -Destination $target
        }
        $null = New-Item -ItemType Directory -Path (Split-Path -Parent $destination) -Force
        if (Test-Path -LiteralPath $destination) { [IO.Directory]::Move($destination, $backup) }
        try { [IO.Directory]::Move($staging, $destination) } catch {
            if (Test-Path -LiteralPath $backup) { [IO.Directory]::Move($backup, $destination) }
            throw
        }
        if (Test-Path -LiteralPath $backup) { Remove-Item -LiteralPath (Get-ToolPath $Root $backupPath) -Recurse -Force }
    } finally {
        if (Test-Path -LiteralPath $staging) { Remove-Item -LiteralPath (Get-ToolPath $Root $stagingPath) -Recurse -Force }
    }
}

function Get-SkillName {
    param([string]$Path)
    $text = Get-Content -LiteralPath (Join-Path $Path 'SKILL.md') -Raw -Encoding utf8
    if ($text -match '(?ms)\A---\r?\n(?<metadata>.*?)^---[ \t]*\r?\n' -and
        $Matches.metadata -cmatch '(?m)^name:[ \t]*["'']?(?<id>[a-z0-9][a-z0-9-]*)["'']?[ \t]*\r?$') { return $Matches.id }
    throw "Cannot read a valid skill name from $Path/SKILL.md."
}

function Get-PackageMetadata {
    param([string]$Path, [string]$ForClient)
    $rootManifest = Join-Path $Path 'plugin.json'
    $rootMetadata = if (Test-Path -LiteralPath $rootManifest -PathType Leaf) { Read-ToolJson $rootManifest }
    if ($rootMetadata -and $rootMetadata['$schema'] -ceq 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json') {
        $entry = $rootMetadata
        $target = 'portable'
    } else {
        $target = $ForClient
        $manifest = if ($ForClient -eq 'codex') { '.codex-plugin/plugin.json' } else { '.antigravity-plugin/plugin.json' }
        $specific = Join-Path $Path $manifest
        $entry = if (Test-Path -LiteralPath $specific -PathType Leaf) { Read-ToolJson $specific } else { $rootMetadata }
    }
    if ($entry.name -cnotmatch '^[a-z0-9][a-z0-9-]*$' -or $entry.version -cnotmatch '^[0-9][a-zA-Z0-9.+_-]*$') {
        throw "Plugin manifest needs a valid name and version: $Path"
    }
    [pscustomobject]@{ id = $entry.name; version = $entry.version; client = $target }
}

function Read-ToolGroup {
    param([string]$Root, [string]$RelativePath)
    $path = Get-ToolPath $Root $RelativePath
    $group = if (Test-Path -LiteralPath $path -PathType Leaf) { Read-ToolJson $path } else { @{ schemaVersion = 2; skills = @(); plugins = @() } }
    if ($group.schemaVersion -notin @(1, 2) -or $group.skills -isnot [array] -or $group.plugins -isnot [array]) {
        throw "Invalid group: $path"
    }
    $group.skills = @($group.skills | ForEach-Object {
        if ($_ -is [string]) { @{ name = $_; path = ".agents/skills/$_" } } else { $_ }
    })
    $group.schemaVersion = 2
    $group
}

function Get-WorkspaceChange {
    param([string]$Root, $Desired, $Previous, [string]$Prefix)
    foreach ($relative in (@($Desired.Keys) + @($Previous.Keys) | Sort-Object -Unique)) {
        if (-not $relative.StartsWith($Prefix, [StringComparison]::Ordinal) -or
            $relative.Substring($Prefix.Length) -cnotmatch '^[a-z0-9][a-z0-9-]*$') {
            throw "Invalid path in workspace tool state: $relative"
        }
        $destination = Get-ToolPath $Root $relative
        $source = $Desired[$relative]
        $wantedHash = if ($source) { Get-ToolFingerprint $source }
        $exists = Test-Path -LiteralPath $destination
        $actualHash = if ($exists) { Get-ToolFingerprint $destination }
        $owned = $Previous.Contains($relative)
        if ($exists -and $source -and $actualHash -eq $wantedHash) {
            if ($owned) { [pscustomobject]@{ path = $relative; hash = $wantedHash; operation = 'keep' } }
            continue
        }
        if ($exists -and (-not $owned -or $Previous[$relative] -ne $actualHash)) {
            throw "A local tool differs from the managed copy: $destination. Review it before applying the group."
        }
        if ($source) { [pscustomobject]@{ path = $relative; hash = $wantedHash; operation = 'copy'; source = $source } }
        elseif ($exists) { [pscustomobject]@{ path = $relative; operation = 'remove' } }
    }
}

function Invoke-WorkspaceChanges {
    param([string]$Root, $Changes)
    $state = [ordered]@{}
    foreach ($change in $Changes) {
        switch ($change.operation) {
            'copy' { Copy-ToolTree $Root $change.path $change.source }
            'remove' { Remove-Item -LiteralPath (Get-ToolPath $Root $change.path) -Recurse -Force }
        }
        if ($change.hash) { $state[$change.path] = $change.hash }
    }
    $state
}
