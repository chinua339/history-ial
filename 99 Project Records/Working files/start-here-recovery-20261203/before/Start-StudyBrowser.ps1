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
$studyAddress = Get-StudyAddress
if (-not (Test-StudyBrowser $studyAddress)) {
    $studyPython = 'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1104-2876-0_26.1104.2876.0_arm64__3k8sg7r9htsxt\dependencies\python\python.exe'
    $cachedStudyPython = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
    if (Test-Path -LiteralPath $cachedStudyPython) { $studyPython = $cachedStudyPython }
    if (-not (Test-Path -LiteralPath $studyPython)) {
        $studyRuntime = Get-AppxPackage -Name 'OpenAI.CodexPrimaryRuntime*' | Sort-Object Version -Descending | Select-Object -First 1
        $studyPython = Join-Path $studyRuntime.InstallLocation 'dependencies\python\python.exe'
    }
    $studyProcess = Start-Process -FilePath $studyPython -ArgumentList @('-B', ('"' + (Join-Path $PSScriptRoot 'serve_study.py') + '"')) -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $PSScriptRoot 'server.log') -RedirectStandardError (Join-Path $PSScriptRoot 'server-errors.log')
    $studyProcess.Id | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'server.pid')
    for ($attempt = 0; $attempt -lt 30; $attempt++) {
        Start-Sleep -Milliseconds 150
        $studyAddress = Get-StudyAddress
        if (Test-StudyBrowser $studyAddress) { break }
        if ($studyProcess.HasExited) { throw 'The study browser did not start. Check server-errors.log.' }
    }
    if (-not (Test-StudyBrowser $studyAddress)) { throw 'The study browser is not responding.' }
}
Write-Output $studyAddress
