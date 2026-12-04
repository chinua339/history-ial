$ErrorActionPreference = 'Stop'
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Media.SpeechSynthesis.SpeechSynthesizer,Windows.Media.SpeechSynthesis,ContentType=WindowsRuntime]
$null = [Windows.Storage.Streams.DataReader,Windows.Storage.Streams,ContentType=WindowsRuntime]
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | ? { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Await($op, [Type]$t) { $task = $asTask.MakeGenericMethod($t).Invoke($null, @($op)); $task.Wait(-1) | Out-Null; $task.Result }
$all = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices
"Voices: " + (($all | % DisplayName) -join ', ')
$synth = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
foreach ($pair in @(@('lesson','George'), @('question','Susan'), @('answer','Susan'))) {
  $v = $all | ? { $_.DisplayName -like "*$($pair[1])*" } | select -First 1
  if (-not $v) { throw "Voice $($pair[1]) not installed" }
  $synth.Voice = $v
  $text = [IO.File]::ReadAllText((Join-Path $dir "$($pair[0]).txt"))
  $stream = Await ($synth.SynthesizeTextToStreamAsync($text)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
  $reader = New-Object Windows.Storage.Streams.DataReader($stream.GetInputStreamAt(0))
  $n = [uint32]$stream.Size
  $null = Await ($reader.LoadAsync($n)) ([uint32])
  $bytes = New-Object byte[] $n
  $reader.ReadBytes($bytes)
  [IO.File]::WriteAllBytes((Join-Path $dir "$($pair[0]).wav"), $bytes)
  "$($pair[0]): $($v.DisplayName) $n bytes"
}
