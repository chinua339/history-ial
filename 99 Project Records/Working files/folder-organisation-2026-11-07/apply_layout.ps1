$ErrorActionPreference = 'Stop'
$historyRoot = (Resolve-Path -LiteralPath 'C:\Users\chinu\Documents\Codex\History IAL').Path
$historyPlanPath = Join-Path $historyRoot 'work\folder-organisation-2026-11-07\move-plan.json'
$historyPlan = Get-Content -LiteralPath $historyPlanPath -Raw | ConvertFrom-Json
$historyPrefix = $historyRoot.TrimEnd('\') + '\'

function Confirm-HistoryPath([string]$relative) {
    $resolved = [System.IO.Path]::GetFullPath((Join-Path $historyRoot $relative))
    if (-not $resolved.StartsWith($historyPrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Path outside intended History workspace: $resolved"
    }
    return $resolved
}

# Validate every resolved source and destination before moving any directory.
foreach ($item in $historyPlan.moves) {
    $source = Confirm-HistoryPath $item.source
    $destination = Confirm-HistoryPath $item.destination
    if (-not (Test-Path -LiteralPath $source)) { throw "Missing source: $source" }
    $actualSource = (Resolve-Path -LiteralPath $source).Path
    if (-not $actualSource.StartsWith($historyPrefix, [System.StringComparison]::OrdinalIgnoreCase)) { throw "Source escaped workspace: $actualSource" }
    if (Test-Path -LiteralPath $destination) { throw "Destination already exists: $destination" }
}

$completed = [System.Collections.Generic.List[object]]::new()
foreach ($item in $historyPlan.moves) {
    $source = Confirm-HistoryPath $item.source
    $destination = Confirm-HistoryPath $item.destination
    $parent = Split-Path -Parent $destination
    New-Item -ItemType Directory -Force -Path $parent | Out-Null
    Move-Item -LiteralPath $source -Destination $destination
    # Old chat/PDF links and publishing scripts retain their known paths.
    # These compatibility paths will be hidden from normal folder browsing.
    if ($item.directory) {
        New-Item -ItemType Junction -Path $source -Target $destination | Out-Null
    } else {
        New-Item -ItemType HardLink -Path $source -Target $destination | Out-Null
    }
    $completed.Add($item)
}

foreach ($name in $historyPlan.legacy_roots) {
    $path = Confirm-HistoryPath $name
    $entry = Get-Item -LiteralPath $path -Force
    $entry.Attributes = $entry.Attributes -bor [System.IO.FileAttributes]::Hidden
}

$completed | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $historyRoot '99 Project Records\Working files\folder-organisation-2026-11-07\completed-moves.json') -Encoding utf8
Write-Output ('Moved ' + $completed.Count + ' groups; preserved compatibility links; no files deleted.')
Get-ChildItem -LiteralPath $historyRoot | Select-Object Mode,Name
