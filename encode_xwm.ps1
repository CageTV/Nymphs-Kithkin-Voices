# Encodes audio\wav\*\*.wav to audio\xwm\*\*.xwm with the Creation Kit's own xwmaencode.exe
$enc = 'E:\Modlists\NSW\Game Root\Tools\Audio\xwmaencode.exe'
$root = $PSScriptRoot
if (-not (Test-Path $enc)) { Write-Host "Encoder not found: $enc"; exit 1 }
$ok = 0; $bad = @()
foreach ($w in Get-ChildItem (Join-Path $root 'audio\wav') -Recurse -Filter *.wav) {
    $dir = Join-Path $root ('audio\xwm\' + $w.Directory.Name)
    New-Item -ItemType Directory -Force $dir | Out-Null
    $out = Join-Path $dir ($w.BaseName + '.xwm')
    & $enc -b 48000 $w.FullName $out | Out-Null
    if ((Test-Path $out) -and (Get-Item $out).Length -gt 0) { $ok++ } else { $bad += $w.BaseName }
}
Write-Host "Encoded $ok, failed $($bad.Count). $($bad -join ', ')"
