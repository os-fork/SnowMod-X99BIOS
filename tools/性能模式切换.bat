@echo off
setlocal
set "MODE_BAT=%~f0"
title SnowMod-X99BIOS - v5.6 Performance Mode
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "Start-Process -FilePath $env:MODE_BAT -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:MODE_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:MODE_BAT"
set "MODE_RC=%errorlevel%"
pause
exit /b %MODE_RC%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8

$ErrorActionPreference = 'Stop'
$guid = '{A134C001-0001-4C34-9A00-000000000001}'
$labels = @('全动态鸡血','游戏增强','高性能')
$CSharp = @'
using System;
using System.Runtime.InteropServices;

public static class SnowModeVar {
    [DllImport("kernel32.dll")]
    private static extern bool CloseHandle(IntPtr handle);

    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern uint GetFirmwareEnvironmentVariableW(string lpName, string lpGuid, byte[] pBuffer, uint nSize);

    [DllImport("advapi32.dll", SetLastError = true)]
    public static extern bool OpenProcessToken(IntPtr ProcessHandle, uint DesiredAccess, out IntPtr TokenHandle);

    [DllImport("advapi32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern bool LookupPrivilegeValue(string lpSystemName, string lpName, out LUID lpLuid);

    [DllImport("advapi32.dll", SetLastError = true)]
    public static extern bool AdjustTokenPrivileges(IntPtr TokenHandle, bool DisableAllPrivileges, ref TOKEN_PRIVILEGES NewState, uint BufferLength, IntPtr PreviousState, IntPtr ReturnLength);

    [DllImport("kernel32.dll")]
    public static extern IntPtr GetCurrentProcess();

    [StructLayout(LayoutKind.Sequential)]
    public struct LUID { public uint LowPart; public int HighPart; }

    [StructLayout(LayoutKind.Sequential)]
    public struct TOKEN_PRIVILEGES {
        public uint PrivilegeCount;
        public LUID Luid;
        public uint Attributes;
    }

    public static bool EnableEnvPrivilege() {
        IntPtr hTok;
        if (!OpenProcessToken(GetCurrentProcess(), 0x0028, out hTok)) return false;
        try {
            LUID luid;
            if (!LookupPrivilegeValue(null, "SeSystemEnvironmentPrivilege", out luid)) return false;
            TOKEN_PRIVILEGES tp = new TOKEN_PRIVILEGES { PrivilegeCount = 1, Luid = luid, Attributes = 0x00000002 };
            return AdjustTokenPrivileges(hTok, false, ref tp, 0, IntPtr.Zero, IntPtr.Zero)
                && Marshal.GetLastWin32Error() == 0;
        } finally { CloseHandle(hTok); }
    }

    [DllImport("kernel32.dll", EntryPoint="SetFirmwareEnvironmentVariableExW",
        ExactSpelling=true, CharSet=CharSet.Unicode, SetLastError=true)]
    public static extern bool Write(string name, string guid, byte[] value, uint length, uint attributes);
    public static byte[] ReadVar(string name, string guid, out int lastErr) {
        byte[] buf = new byte[4096];
        uint n = GetFirmwareEnvironmentVariableW(name, guid, buf, (uint)buf.Length);
        lastErr = Marshal.GetLastWin32Error();
        if (n == 0) return null;
        byte[] outb = new byte[n];
        Array.Copy(buf, outb, n);
        return outb;
    }
}
'@


function Invoke-Power([string[]]$Options) {
    $out = & "$env:SystemRoot\System32\powercfg.exe" @Options 2>&1
    if ($LASTEXITCODE -ne 0) { throw "powercfg $Options 失败 $out" }
    return ($out -join ' ')
}

function Get-CurrentPlan {
    $line = Invoke-Power @('/getactivescheme')
    $pat = '[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}'
    if ($line -notmatch $pat) { throw '无法读取当前电源计划。' }
    $active = $Matches[0]
    $base = $active
    if ($line -match "SnowMod56-(?:RC[23]-)?[12]-($pat)") { $base = $Matches[1] }
    return @{ Active=$active; Base=$base }
}

function New-ModePlan($plan,[int]$mode) {
    if (!$mode) { return $plan.Base }
    # 仅管理本工具创建的副本，原计划和电池设置保持不变。
    $name = "SnowMod56-RC3-$mode-$($plan.Base)"
    $lines = Invoke-Power @('/list')
    $pat = '[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}'
    if ($lines -match "($pat)\s+\($name\)") {
        $target = $Matches[1]
        if ($target -eq $plan.Base) { throw '电源计划名称冲突。' }
        if ($target -eq $plan.Active) { return $target }
    } else {
        $target = [guid]::NewGuid().ToString()
        $null = Invoke-Power @('/duplicatescheme',$plan.Base,$target)
        $null = Invoke-Power @('/changename',$target,$name)
    }
    $min = 100
    $settings = [ordered]@{
        PROCTHROTTLEMAX=100; PROCTHROTTLEMIN=$min
        PERFDECTHRESHOLD=1; PERFINCTHRESHOLD=5; PERFINCPOL=2; PERFBOOSTMODE=2
        PERFINCTIME=1; PERFDECTIME=20; CPMINCORES=100
    }
    if ($mode -eq 2) {
        $settings.PERFDECTHRESHOLD=2
        $settings.PERFDECTIME=10
    }
    foreach ($key in $settings.Keys) {
        $null = Invoke-Power @('/setacvalueindex',$target,'SUB_PROCESSOR',$key,$settings[$key])
    }
    return $target
}

function Read-Mode {
    $err = 0
    $raw = [SnowModeVar]::ReadVar('SmPerfMode',$guid,[ref]$err)
    if ($null -eq $raw -and $err -eq 203) { return 0 }
    if ($null -eq $raw -or $raw.Length -ne 1 -or $raw[0] -notin 0,1,2,4,5,6) {
        throw "SmPerfMode 无法读取或格式异常，已停止。Win32=$err"
    }
    return [int]$raw[0]
}

function Write-Mode([int]$value) {
    if ($value -notin 0,1,2,4,5,6) { throw '模式无效。' }
    if (![SnowModeVar]::Write('SmPerfMode',$guid,[byte[]]@($value),1,7)) {
        throw "写入失败，Win32=$([Runtime.InteropServices.Marshal]::GetLastWin32Error())"
    }
    if ((Read-Mode) -ne $value) { throw '模式回读不一致。' }
}

function Set-SnowMode($plan,[int]$old,[int]$value) {
    $target = New-ModePlan $plan ($value -band 3)
    $changed = $false
    try {
        if ($target -ne $plan.Active) {
            $null = Invoke-Power @('/setactive',$target)
            $changed = $true
            if ((Get-CurrentPlan).Active -ne $target) { throw '电源计划回读失败。' }
        }
        if ($old -ne $value) { Write-Mode $value }
    } catch {
        $failure = $_
        if ($changed) {
            try { $null = Invoke-Power @('/setactive',$plan.Active) }
            catch { Write-Warning "请恢复原计划 $($plan.Active) 。$_" }
        }
        if ($old -ne $value) {
            try { if ((Read-Mode) -ne $old) { Write-Mode $old } }
            catch { Write-Warning "固件模式恢复未确认，请重新检查。$_" }
        }
        throw $failure
    }
}

# MAIN
Add-Type -TypeDefinition $CSharp
$plan = Get-CurrentPlan
Write-Host "当前计划 $($plan.Active)    原计划 $($plan.Base)"
if ($plan.Active -ne $plan.Base -and (Read-Host '单独恢复原 Windows 计划输入 R，继续配置按回车') -eq 'R') {
    $null = Invoke-Power @('/setactive',$plan.Base)
    return
}
Write-Host 'RC3 仅调 Windows 交流电源计划可用于 v5.5，不写 UEFI。高性能可能增加温度与功耗。'
$scope = Read-Host 'W 仅 Windows，F 联动 v5.6 固件，其他退出'
if ($scope -eq 'W') {
    $pick = Read-Host '0 恢复原计划，1 游戏增强，2 高性能'
    if ($pick -notmatch '^[012]$') { return }
    if ((Read-Host '输入 YES 应用，仅切换电源计划') -ne 'YES') { return }
    Set-SnowMode $plan ([int]$pick) ([int]$pick)
    Write-Host '已应用。UEFI 和 Ring 设置未改变。'
    return
}
if ($scope -ne 'F') { return }
if (![SnowModeVar]::EnableEnvPrivilege()) { throw '需要管理员权限及 UEFI 引导。' }
$err = 0
$snap = [SnowModeVar]::ReadVar('SmPerfSnap',$guid,[ref]$err)
if ($null -eq $snap -or $snap.Length -ne 224 -or [BitConverter]::ToUInt32($snap,0) -ne 0x31504653 -or
    [BitConverter]::ToUInt32($snap,4) -ne 1 -or [BitConverter]::ToUInt32($snap,8) -ne 0x306F2) {
    throw '需要 v5.6 固件、306F2 及 UEFI 引导。未写入。'
}
$snapMode  = [BitConverter]::ToUInt32($snap,16)
$snapStage = [BitConverter]::ToUInt32($snap,20)
$snapFlags = [BitConverter]::ToUInt32($snap,24)
$snapDiag  = [BitConverter]::ToUInt32($snap,28)
if (!($snapFlags -band 128)) { throw '旧固件请使用 W 或随包 RC1 工具。' }
$old = Read-Mode
Write-Host "本次启动模式 $snapMode    已保存 $old   （加 4 表示明确使用菜单中的 12x）"
Write-Host '0 全动态鸡血（默认，恢复原计划）   1 游戏增强（Ring 下限 80%）   2 高性能（Ring 下限 90%）'
Write-Host '自动提升最高到 30x，手动下限优先。高性能交流供电时最小处理器状态为 100%，功耗和温度可能上升。'
$choice = Read-Host '输入 0/1/2，其他输入退出'
if ($choice -notmatch '^[012]$') { return }
$value = [int]$choice
if ($value -and (($snapDiag -band 0x10001) -or ($snapFlags -band 60) -or $snapStage -ne 2)) {
    throw '超频关闭、已锁定、倍率不匹配或缺少 ReadyToBoot 回读，暂不启用增强模式。'
}
if ((Read-Host '若 BIOS 最小倍率为 12，回车按自动处理，输入 12 则明确指定 12x（覆盖模式下限）') -eq '12') {
    $value += 4
    if ($snapDiag -band 0x10001) { throw "超频关闭或已锁定，无法指定 12x。" }
}
$selLabel = $labels[$value -band 3] + $(if ($value -band 4) { ' (+12x)' } else { '' })
Write-Host "已选择 $selLabel"
if ((Read-Host '将切换 Windows 电源计划，并按需保存 1 字节 UEFI 模式。输入 YES 确认') -ne 'YES') { return }
Set-SnowMode $plan $old $value
Write-Host '请使用重新启动使固件模式生效，然后运行鸡血超频检测核对写后及 ReadyToBoot 快照。'
