param([string]$exe, [string]$arguments, [string]$out)
$t0 = Get-Date
$p = Start-Process -FilePath $exe -ArgumentList $arguments -RedirectStandardOutput "$out.out" -RedirectStandardError "$out.err" -NoNewWindow -PassThru
$peakWS = 0; $peakPF = 0; $minFree = 1e9
while (-not $p.HasExited) {
    try { $p.Refresh(); if ($p.PeakWorkingSet64 -gt $peakWS) { $peakWS = $p.PeakWorkingSet64 }; if ($p.PeakPagedMemorySize64 -gt $peakPF) { $peakPF = $p.PeakPagedMemorySize64 } } catch {}
    $f = (Get-PSDrive C).Free / 1GB; if ($f -lt $minFree) { $minFree = $f }
    if ($f -lt 20) { Stop-Process -Id $p.Id -Force; "STOPPED: C: under 20 GB" | Out-File "$out.res"; break }
    Start-Sleep -Seconds 5
}
$p.WaitForExit()
$secs = [math]::Round(((Get-Date) - $t0).TotalSeconds)
"exit=$($p.ExitCode) seconds=$secs peakWS_GB=$([math]::Round($peakWS/1GB,2)) peakCommit_GB=$([math]::Round($peakPF/1GB,2)) minCfree_GB=$([math]::Round($minFree,1))" | Out-File "$out.res" -Append
