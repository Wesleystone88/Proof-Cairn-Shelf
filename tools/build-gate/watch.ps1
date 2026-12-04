# Memory watchdog for the Sernau build: logs every 30 s; kills the build if the machine is about to run out of memory.
$log = "C:\sernau\memwatch.log"
$low = 0
"start $(Get-Date -Format s)" | Out-File $log -Append
while (-not (Test-Path "C:\sernau\STOP_WATCH")) {
    $o = Get-CimInstance Win32_OperatingSystem
    $freeP = [math]::Round($o.FreePhysicalMemory / 1MB, 2)
    $freeV = [math]::Round($o.FreeVirtualMemory / 1MB, 2)
    $leans = @(Get-Process lean -ErrorAction SilentlyContinue)
    $leanGB = [math]::Round((($leans | Measure-Object WorkingSet64 -Sum).Sum) / 1GB, 2)
    $c = [math]::Round((Get-PSDrive C).Free / 1GB, 1)
    "$(Get-Date -Format s) freePhys=$freeP freeVirt=$freeV lean=$($leans.Count) leanWS=$leanGB C_free=$c" | Out-File $log -Append
    if ($freeV -lt 0.2) { $low++ } else { $low = 0 }
    if ($low -ge 3 -or $c -lt 25) {
        "KILL $(Get-Date -Format s) freeVirt=$freeV C_free=$c" | Out-File $log -Append
        Get-Process lake, lean -ErrorAction SilentlyContinue | Stop-Process -Force
        "killed" | Out-File "C:\sernau\KILLED"
        break
    }
    Start-Sleep -Seconds 30
}
"end $(Get-Date -Format s)" | Out-File $log -Append
