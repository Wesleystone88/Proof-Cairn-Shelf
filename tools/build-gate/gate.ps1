# Memory gate for the Sernau build. Lake starts many lean.exe at once and this machine has about 6 GB of
# commit to spare, while one lean.exe that imports Mathlib takes about 5.5 GB. The gate suspends every new
# lean.exe that would not fit, and resumes it when memory allows. Nothing is killed. Stop it by creating
# C:\sernau\STOP_GATE. It changes no system setting.
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class Gate {
    [DllImport("ntdll.dll")] public static extern int NtSuspendProcess(IntPtr h);
    [DllImport("ntdll.dll")] public static extern int NtResumeProcess(IntPtr h);
    [StructLayout(LayoutKind.Sequential)]
    public struct MEMORYSTATUSEX {
        public uint dwLength; public uint dwMemoryLoad;
        public ulong ullTotalPhys; public ulong ullAvailPhys;
        public ulong ullTotalPageFile; public ulong ullAvailPageFile;
        public ulong ullTotalVirtual; public ulong ullAvailVirtual; public ulong ullAvailExtendedVirtual;
    }
    [DllImport("kernel32.dll")] public static extern bool GlobalMemoryStatusEx(ref MEMORYSTATUSEX s);
    public static double FreeCommitGB() {
        MEMORYSTATUSEX s = new MEMORYSTATUSEX(); s.dwLength = (uint)Marshal.SizeOf(typeof(MEMORYSTATUSEX));
        GlobalMemoryStatusEx(ref s); return s.ullAvailPageFile / 1073741824.0;
    }
}
"@
$log = "C:\sernau\gate.log"
$need = 9.0            # free commit (GB) wanted before another lean.exe is let go
$active = @{}          # pid -> $true, running
$held = @{}            # pid -> start time, suspended
$lastRelease = Get-Date "2000-01-01"
"gate start $(Get-Date -Format s)" | Out-File $log -Append
while (-not (Test-Path "C:\sernau\STOP_GATE")) {
    $procs = @{}
    foreach ($p in [System.Diagnostics.Process]::GetProcessesByName("lean")) { $procs[$p.Id] = $p }
    foreach ($id in @($active.Keys)) { if (-not $procs.ContainsKey($id)) { $active.Remove($id) } }
    foreach ($id in @($held.Keys)) { if (-not $procs.ContainsKey($id)) { $held.Remove($id) } }
    foreach ($id in $procs.Keys) {
        if ($active.ContainsKey($id) -or $held.ContainsKey($id)) { continue }
        $free = [Gate]::FreeCommitGB()
        $sinceRelease = ((Get-Date) - $lastRelease).TotalSeconds
        if ($active.Count -eq 0 -or ($free -gt $need -and $sinceRelease -gt 4)) {
            $active[$id] = $true; $lastRelease = Get-Date
            "$(Get-Date -Format T) let go pid $id (free commit $([math]::Round($free,1)) GB, active $($active.Count))" | Out-File $log -Append
        } else {
            [void][Gate]::NtSuspendProcess($procs[$id].Handle)
            $held[$id] = Get-Date
            "$(Get-Date -Format T) held pid $id (free commit $([math]::Round($free,1)) GB, active $($active.Count), held $($held.Count))" | Out-File $log -Append
        }
    }
    if ($held.Count -gt 0) {
        $free = [Gate]::FreeCommitGB()
        $sinceRelease = ((Get-Date) - $lastRelease).TotalSeconds
        if ($active.Count -eq 0 -or ($free -gt $need -and $sinceRelease -gt 4)) {
            $oldest = ($held.GetEnumerator() | Sort-Object Value | Select-Object -First 1).Key
            [void][Gate]::NtResumeProcess($procs[$oldest].Handle)
            $held.Remove($oldest); $active[$oldest] = $true; $lastRelease = Get-Date
            "$(Get-Date -Format T) resumed pid $oldest (free commit $([math]::Round($free,1)) GB, active $($active.Count), held $($held.Count))" | Out-File $log -Append
        }
    }
    Start-Sleep -Milliseconds 100
}
# on stop, never leave a process suspended
foreach ($id in @($held.Keys)) { try { [void][Gate]::NtResumeProcess(([System.Diagnostics.Process]::GetProcessById($id)).Handle) } catch {} }
"gate end $(Get-Date -Format s)" | Out-File $log -Append
