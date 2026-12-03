$ErrorActionPreference = 'Stop'
$launcher = Join-Path $PSScriptRoot 'Start-StudyBrowser.ps1'
$readerScript = Join-Path $PSScriptRoot 'serve_study.py'
$pidFile = Join-Path $PSScriptRoot 'server.pid'

while ($true) {
    & $launcher | Out-Null
    $readerId = [int](Get-Content -LiteralPath $pidFile -Raw)
    $reader = Get-Process -Id $readerId -ErrorAction SilentlyContinue
    if ($reader) {
        try {
            # Hold this process handle while checking its command line to avoid PID reuse.
            $null = $reader.Handle
            $owner = Get-CimInstance Win32_Process -Filter ("ProcessId=" + $readerId)
            if ($owner.Name -eq 'python.exe' -and $owner.CommandLine -like ('*"' + $readerScript + '"*')) {
                $reader.WaitForExit()
            } else {
                throw 'Reader PID does not identify the project reader. Task Scheduler will retry.'
            }
        } finally {
            $reader.Dispose()
        }
    }
    Start-Sleep -Milliseconds 250
}
