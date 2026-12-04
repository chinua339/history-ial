# Automatic GitHub sync for the History IAL folder.
# Run by the Windows scheduled task "History IAL GitHub sync" (every 30 minutes and at sign-in).
# Order: save local changes as a commit, fetch GitHub's latest on top (rebase), upload.
# It never force-pushes. On any conflict or error it stops, undoes the half-done step,
# and writes a note to sync-log.txt (next to this script; not uploaded).

$ErrorActionPreference = 'Continue'
$Repo   = 'C:\Users\chinu\Documents\Codex\History IAL'
$Here   = Split-Path -Parent $MyInvocation.MyCommand.Path
$Log    = Join-Path $Here 'sync-log.txt'
$Lock   = Join-Path $Here 'sync.lock'
$Branch = 'main'
$MaxMB  = 95   # GitHub refuses files over 100 MB
$MaxFiles = 400  # more changed files than this in one go needs a look first
# Note: the old-name folder aliases (work, 07 Shared Handover, etc.) were removed from GitHub on
# 4 December 2026. Any left on the laptop are hidden Windows junctions marked skip-worktree and
# listed in .git/info/exclude, so git never reads them as thousands of duplicate files.

$env:GIT_TERMINAL_PROMPT = '0'
$env:GCM_INTERACTIVE     = 'never'

function Write-Log([string]$msg) {
    $line = '{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $msg
    Add-Content -Path $Log -Value $line -Encoding utf8
    $all = Get-Content $Log
    if ($all.Count -gt 500) { $all | Select-Object -Last 400 | Set-Content $Log -Encoding utf8 }
}
function Invoke-Git {
    $out = & git -C $Repo @args 2>&1
    $script:GitOut = ($out | Out-String).Trim()
    return $LASTEXITCODE
}

# One run at a time (a lock older than 20 minutes is treated as stale).
if ((Test-Path $Lock) -and (((Get-Date) - (Get-Item $Lock).LastWriteTime).TotalMinutes -lt 20)) { exit 0 }
Set-Content $Lock $PID
try {
    $gitDir = Join-Path $Repo '.git'
    if ((Test-Path "$gitDir\rebase-merge") -or (Test-Path "$gitDir\rebase-apply") -or (Test-Path "$gitDir\MERGE_HEAD")) {
        Write-Log 'STOPPED: the folder is in the middle of an unfinished merge or rebase. Nothing changed.'
        exit 1
    }
    $null = Invoke-Git symbolic-ref --short HEAD
    if ($GitOut -ne $Branch) { Write-Log "STOPPED: folder is on branch '$GitOut', not '$Branch'. Nothing changed."; exit 1 }

    # 1. Save local changes as a commit.
    if ((Invoke-Git add -A) -ne 0) { Write-Log "STOPPED: could not stage changes. $GitOut"; exit 1 }
    $null = Invoke-Git diff --cached --name-only
    foreach ($f in ($GitOut -split "`r?`n" | Where-Object { $_ })) {
        $p = Join-Path $Repo $f
        if ((Test-Path -LiteralPath $p -PathType Leaf) -and ((Get-Item -LiteralPath $p).Length -gt $MaxMB * 1MB)) {
            $null = Invoke-Git reset -q -- $f
            Write-Log "SKIPPED large file (over $MaxMB MB, GitHub would refuse it): $f"
        }
    }
    if ((Invoke-Git diff --cached --quiet) -ne 0) {
        $null = Invoke-Git diff --cached --name-only
        $count = ($GitOut -split "`r?`n" | Where-Object { $_ }).Count
        # Guard: a huge change usually means a folder alias (junction) was read as real files.
        if ($count -gt $MaxFiles) {
            $null = Invoke-Git reset -q
            Write-Log "STOPPED: $count files changed at once (limit $MaxFiles). Nothing saved or uploaded; an agent should check what happened."
            exit 1
        }
        if ((Invoke-Git commit -q -m "Automatic sync from laptop: $count file(s) changed") -ne 0) {
            Write-Log "STOPPED: commit failed. $GitOut"; exit 1
        }
        Write-Log "Saved $count changed file(s) as a commit."
    }

    # 2. Bring in GitHub's latest on top. Never overwrite: abort on conflict.
    if ((Invoke-Git pull --rebase origin $Branch) -ne 0) {
        $detail = $GitOut
        $null = Invoke-Git rebase --abort
        Write-Log "STOPPED: could not combine with GitHub (same thing changed in both places, or GitHub unreachable). Nothing was overwritten; laptop work is kept. Details: $detail"
        exit 1
    }

    # 3. Upload (never forced).
    $null = Invoke-Git rev-list --count "origin/$Branch..HEAD"
    $ahead = [int]$GitOut
    if ($ahead -gt 0) {
        if ((Invoke-Git push origin $Branch) -ne 0) { Write-Log "STOPPED: upload to GitHub failed; will retry next run. $GitOut"; exit 1 }
        Write-Log "Uploaded $ahead commit(s) to GitHub."
    }
    exit 0
}
finally {
    # 4. Rebuild the START HERE page from the folder (local file only; not tracked in git).
    try {
        $build = Join-Path $Repo '99 Project Records\Working files\start-here-browser-20261107\build_start_page.py'
        $py = @(
            (Get-Command python.exe -CommandType Application -All -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source)
            (Get-Item -Path "$env:LOCALAPPDATA\Programs\Python\Python*\python.exe" -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName)
            (Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe')
        ) | Where-Object { $_ -and ($_ -notmatch 'WindowsApps') -and (Test-Path $_) } | Select-Object -First 1
        if ($py -and (Test-Path $build)) {
            $null = & $py -B $build 2>&1
            if ($LASTEXITCODE -ne 0) { Write-Log 'NOTE: START HERE page rebuild failed; the reader still builds it live.' }
        }
    } catch { Write-Log "NOTE: START HERE page rebuild skipped. $_" }
    Remove-Item $Lock -ErrorAction SilentlyContinue
}
