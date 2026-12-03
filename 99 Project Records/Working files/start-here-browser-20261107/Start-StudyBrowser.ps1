$ErrorActionPreference = 'Stop'
$studyConfigPath = Join-Path $PSScriptRoot 'browser.json'
function Get-StudyAddress {
    if (Test-Path -LiteralPath $studyConfigPath) {
        $studyConfig = Get-Content -LiteralPath $studyConfigPath -Raw | ConvertFrom-Json
        return "http://127.0.0.1:$($studyConfig.port)/study-$($studyConfig.key)/"
    }
}
function Test-StudyBrowser($address) {
    if (-not $address) { return $false }
    try {
        $health = Invoke-RestMethod -Uri ($address + 'health') -TimeoutSec 2
        return $health.service -eq 'history-study-browser'
    } catch { return $false }
}
function Select-StudyPython([string[]]$candidates) {
    foreach ($candidate in ($candidates | Select-Object -Unique)) {
        if (-not $candidate -or $candidate -like "$env:LOCALAPPDATA\Microsoft\WindowsApps\*") { continue }
        if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) { continue }
        try {
            $null = & $candidate -I -B -c "import http.server, sys; sys.exit(sys.implementation.name != 'cpython' or sys.version_info < (3, 9))" 2>$null
            if ($LASTEXITCODE -eq 0) { return $candidate }
        } catch { continue }
    }
}
function Get-StudyPython {
    $candidates = @(
        Get-Command python.exe -CommandType Application -All -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source
        Get-Item -Path "$env:LOCALAPPDATA\Programs\Python\Python*\python.exe" -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
        Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
    )
    $python = Select-StudyPython $candidates
    if ($python) { return $python }
    $candidates = Get-AppxPackage -Name 'OpenAI.CodexPrimaryRuntime*' -ErrorAction SilentlyContinue |
        Where-Object InstallLocation | Sort-Object Version -Descending |
        ForEach-Object { Join-Path $_.InstallLocation 'dependencies\python\python.exe' }
    $python = Select-StudyPython $candidates
    if ($python) { return $python }
    throw 'The study reader requires a working CPython 3.9 or newer. No usable local or Codex Python was found.'
}
$studyAddress = Get-StudyAddress
if (Test-StudyBrowser $studyAddress) {
    Write-Output $studyAddress
    return
}

# The sign-in task and a chat can both encounter a stopped reader at the same time.
$userSid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$startLock = [System.Threading.Mutex]::new($false, "Global\HistoryIalStudyReader-$userSid")
$ownsLock = $false
try {
    try { $ownsLock = $startLock.WaitOne([TimeSpan]::FromSeconds(60)) }
    catch [System.Threading.AbandonedMutexException] { $ownsLock = $true }
    if (-not $ownsLock) { throw 'Timed out waiting for another study reader launch to finish.' }
    $studyAddress = Get-StudyAddress
    if (Test-StudyBrowser $studyAddress) {
        Write-Output $studyAddress
        return
    }
    $studyPython = Get-StudyPython
    $studyProcess = Start-Process -FilePath $studyPython -ArgumentList @('-I', '-B', ('"' + (Join-Path $PSScriptRoot 'serve_study.py') + '"')) -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $PSScriptRoot 'server.log') -RedirectStandardError (Join-Path $PSScriptRoot 'server-errors.log')
    $studyProcess.Id | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'server.pid')
    for ($attempt = 0; $attempt -lt 30; $attempt++) {
        Start-Sleep -Milliseconds 150
        $studyAddress = Get-StudyAddress
        if (Test-StudyBrowser $studyAddress) { break }
        if ($studyProcess.HasExited) { throw 'The study browser did not start. Check server-errors.log.' }
    }
    if (-not (Test-StudyBrowser $studyAddress)) { throw 'The study browser is not responding.' }
} finally {
    if ($ownsLock) { $startLock.ReleaseMutex() }
    $startLock.Dispose()
}
Write-Output $studyAddress
