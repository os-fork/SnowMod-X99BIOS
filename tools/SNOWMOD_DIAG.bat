@echo off
setlocal
set "DIAG_BAT=%~f0"
title SnowMod-X99BIOS - Windows Read-Only Diagnostic & Check-in Report
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "Start-Process -FilePath $env:DIAG_BAT -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:DIAG_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:DIAG_BAT"
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = Split-Path -Parent $BatPath
Set-Location -LiteralPath $WorkDir
Clear-Host

function Wait-KeyExit {
    param([int]$Code = 0)
    Write-Host ''
    Write-Host '已结束 / Finished. 按任意键关闭窗口...' -ForegroundColor Gray
    try {
        if (-not [Console]::IsInputRedirected) {
            $null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
        }
    } catch {}
    exit $Code
}

$Sep = '===================================================================='
Write-Host $Sep -ForegroundColor Cyan
Write-Host '  SnowMod-X99BIOS 只读实机诊断与打卡报告生成工具' -ForegroundColor White
Write-Host '  Read-Only Firmware Telemetry & Check-In Helper (Windows)' -ForegroundColor Gray
Write-Host $Sep -ForegroundColor Cyan
Write-Host ''

$Report = [System.Collections.Generic.List[string]]::new()
function Add-Line {
    param([string]$Text, [string]$Color = 'White')
    Write-Host $Text -ForegroundColor $Color
    $Report.Add($Text)
}

# 1. SMBIOS & Hardware Info
Add-Line '[1/5] 主板与 BIOS 信息 / Board & BIOS' 'Cyan'
try {
    $bb = Get-CimInstance Win32_BaseBoard -ErrorAction Stop
    $bios = Get-CimInstance Win32_BIOS -ErrorAction Stop
    $cs = Get-CimInstance Win32_ComputerSystem -ErrorAction Stop
    Add-Line ("  Board       : $($bb.Manufacturer) | $($bb.Product) | Ver=$($bb.Version)")
    Add-Line ("  System      : $($cs.Manufacturer) | $($cs.Model)")
    Add-Line ("  BIOS Vendor : $($bios.Manufacturer) | Ver=$($bios.SMBIOSBIOSVersion) | Date=$($bios.ReleaseDate)")
} catch {
    Add-Line "  (WMI SMBIOS 查询失败: $_)" 'Yellow'
}
Add-Line ''

# 2. CPU Info
Add-Line '[2/5] 处理器信息 / CPU' 'Cyan'
try {
    $cpus = @(Get-CimInstance Win32_Processor -ErrorAction Stop)
    $idx = 0
    foreach ($c in $cpus) {
        Add-Line ("  Socket #$idx   : $($c.Name.Trim()) | Cores=$($c.NumberOfCores) Threads=$($c.NumberOfLogicalProcessors) | MaxMHz=$($c.MaxClockSpeed)")
        $idx++
    }
} catch {
    Add-Line "  (CPU 查询失败: $_)" 'Yellow'
}
Add-Line ''

# 3. Boot Mode & Partition Style (GPT/UEFI Check)
Add-Line '[3/5] 引导模式与系统盘分区 / Boot Mode & Disk (ReBAR 前置)' 'Cyan'
$FirmwareType = 'Unknown'
try {
    $peType = (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control' -Name 'PEFirmwareType' -ErrorAction SilentlyContinue).PEFirmwareType
    if ($peType -eq 2) { $FirmwareType = 'UEFI' }
    elseif ($peType -eq 1) { $FirmwareType = 'Legacy BIOS (MBR/CSM)' }
} catch {}
try {
    if ($FirmwareType -eq 'Unknown') {
        $bcd = (& bcdedit /enum '{current}' 2>$null) -join "`n"
        if ($bcd -match 'winload\.efi') { $FirmwareType = 'UEFI' }
        elseif ($bcd -match 'winload\.exe') { $FirmwareType = 'Legacy BIOS (CSM)' }
    }
} catch {}
Add-Line ("  Boot Mode   : $FirmwareType")
try {
    $sysDrive = $env:SystemDrive.TrimEnd(':')
    $part = Get-Partition -DriveLetter $sysDrive -ErrorAction Stop
    $disk = Get-Disk -Number $part.DiskNumber -ErrorAction Stop
    Add-Line ("  OS Disk     : Disk #$($disk.Number) | PartitionStyle=$($disk.PartitionStyle) | Model=$($disk.Model)")
} catch {
    Add-Line "  (磁盘分区查询失败: $_)" 'Yellow'
}
Add-Line ''

# 4. Win11 Microcode Bypass Status
Add-Line '[4/5] Windows Intel 微码旁路状态 / mcupdate_GenuineIntel.dll' 'Cyan'
$Sys32 = Join-Path $env:SystemRoot 'System32'
$IntelDll = Join-Path $Sys32 'mcupdate_GenuineIntel.dll'
$AmdDll   = Join-Path $Sys32 'mcupdate_AuthenticAMD.dll'
$SysBak   = Join-Path $Sys32 'mcupdate_GenuineIntel.dll.intel_orig'
if (Test-Path -LiteralPath $IntelDll) {
    $hIntel = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256).Hash
    $hAmd = if (Test-Path -LiteralPath $AmdDll) { (Get-FileHash -LiteralPath $AmdDll -Algorithm SHA256).Hash } else { '' }
    if ($hAmd -and $hIntel -eq $hAmd) {
        Add-Line ('  mcupdate    : BYPASSED (已启用 AMD 签名占位旁路, orig backup=' + (Test-Path -LiteralPath $SysBak) + ')') 'Green'
    } else {
        Add-Line ('  mcupdate    : STOCK ACTIVE (原版 Intel 微码加载器启用中; E5 v3 鸡血需运行 WIN11_MCUPDATE_TOGGLE.bat)') 'Yellow'
    }
} else {
    Add-Line '  mcupdate    : MISSING (mcupdate_GenuineIntel.dll 不存在，Win11 24H2/25H2 存在修复循环风险!)' 'Red'
}
Add-Line ''

# 5. Live UEFI Runtime Diagnostic Variables
Add-Line '[5/5] UEFI 固件运行态诊断变量 / Live UEFI Diag Variables' 'Cyan'
$CSharp = @'
using System;
using System.Runtime.InteropServices;
using System.Text;

public static class UefiDiag {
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
        LUID luid;
        if (!LookupPrivilegeValue(null, "SeSystemEnvironmentPrivilege", out luid)) return false;
        TOKEN_PRIVILEGES tp = new TOKEN_PRIVILEGES { PrivilegeCount = 1, Luid = luid, Attributes = 0x00000002 };
        return AdjustTokenPrivileges(hTok, false, ref tp, 0, IntPtr.Zero, IntPtr.Zero);
    }

    public static byte[] ReadVar(string name, string guid) {
        byte[] buf = new byte[512];
        uint n = GetFirmwareEnvironmentVariableW(name, guid, buf, (uint)buf.Length);
        if (n == 0) return null;
        byte[] outb = new byte[n];
        Array.Copy(buf, outb, n);
        return outb;
    }
}
'@

if ($FirmwareType -ne 'UEFI') {
    Add-Line '  (当前为 Legacy/CSM 引导，Windows 无法读取 UEFI 运行时变量)' 'Yellow'
} else {
    try {
        Add-Type -TypeDefinition $CSharp -ErrorAction Stop
        $privOk = [UefiDiag]::EnableEnvPrivilege()
        if (-not $privOk) {
            Add-Line '  (无法启用 SeSystemEnvironmentPrivilege，请确认以管理员运行)' 'Yellow'
        }
        $guidA134 = '{A134C001-0001-4C34-9A00-000000000001}'
        $a134Names = @(
            'TFV3RA134Dg','Sm17ECA134D','Sm17A4A134D','Sm17CBA134D','Sm17CAA134D','Sm17C5A134D',
            'Dd41A134Dig','Js8d3A134Dig','F8V50A134Dg','F8dv2A134Dig','A3v1A134Dig','Zxd3A134Dig',
            'Md3A134Dig','Mhd3A134Dig','X9Ud4A134Dig','SoyoA134Dig','P8d3A134Dig','Bd3A134Dig',
            'D8iA134Dig','D3m4A134Dig','Ev3vA134Dig'
        )
        $foundA134 = $false
        foreach ($vn in $a134Names) {
            $raw = [UefiDiag]::ReadVar($vn, $guidA134)
            if ($null -ne $raw -and $raw.Length -ge 4) {
                $foundA134 = $true
                $val = [BitConverter]::ToUInt32($raw, 0)
                $flags = @()
                if ($val -eq 0x80000000) { $flags += 'INTEL_SETUP_SIZE_MISMATCH' }
                if ($val -band 0x00000001) { $flags += 'OC_FEATURE_OFF' }
                if ($val -band 0x00000002) { $flags += 'MC_GATE_OK' }
                if ($val -band 0x00000004) { $flags += 'IA_UV' }
                if ($val -band 0x00000008) { $flags += 'CLR_UV' }
                if ($val -band 0x00000010) { $flags += 'SA_UV' }
                if ($val -band 0x00000020) { $flags += 'PL610_WRITTEN' }
                if ($val -band 0x00000040) { $flags += 'PL610_LOCKED_SKIP' }
                if ($val -band 0x00000080) { $flags += 'OC_LOCK_SET' }
                if ($val -band 0x00000100) { $flags += 'TURBO_APPLIED' }
                if ($val -band 0x00000200) { $flags += 'CSR0_MIRRORED' }
                if ($val -band 0x00000400) { $flags += 'CSR0_LOCKED_SKIP' }
                if ($val -band 0x40000000) { $flags += 'NO_V3_GATE(v4/ucode)' }
                Add-Line ("  A134 Diag ($vn) : 0x{0:X8} [{1}]" -f $val, ($flags -join ', ')) 'Green'
            }
        }
        if (-not $foundA134) {
            Add-Line '  A134 Diag   : 未找到 v5 诊断变量 (可能为经典版 / 早期无 Dig 版 / 非 SnowMod 固件)' 'Gray'
        }

        $guidMp = '{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}'
        foreach ($pfx in @('Dd41','Dd31','F8dv2','J8d3','Js8d3')) {
            $dig = [UefiDiag]::ReadVar("${pfx}Dig", $guidMp)
            if ($null -ne $dig -and $dig.Length -ge 1) {
                Add-Line ("  MpAll (${pfx}Dig) : 0x{0:X2}" -f $dig[0]) 'Green'
            }
            $log = [UefiDiag]::ReadVar("${pfx}Log", $guidMp)
            if ($null -ne $log -and $log.Length -ge 96) {
                $phase = $log[0]; $dval = $log[1]; $lskip = $log[2]; $apunl = $log[3]
                $bsp1ad = [BitConverter]::ToUInt64($log, 16)
                $bsp610 = [BitConverter]::ToUInt64($log, 24)
                $bsp194 = [BitConverter]::ToUInt64($log, 32)
                $rtb1ad = [BitConverter]::ToUInt64($log, 80)
                $rtb610 = [BitConverter]::ToUInt64($log, 88)
                $rtb194 = [BitConverter]::ToUInt64($log, 96)
                Add-Line ("  MpAll (${pfx}Log) : Phase=$phase Diag=0x{0:X2} LockedSkip=$lskip ApUnlocked=$apunl" -f $dval)
                Add-Line ("    BSP   1AD=0x{0:X16} 610=0x{1:X16} 194=0x{2:X16}" -f $bsp1ad, $bsp610, $bsp194)
                if ($log.Length -ge 104) {
                    Add-Line ("    RTB-S1 1AD=0x{0:X16} 610=0x{1:X16} 194=0x{2:X16}" -f $rtb1ad, $rtb610, $rtb194)
                }
                if ($log.Length -ge 112) {
                    $csrEc = [BitConverter]::ToUInt32($log, 104)
                    $csrE8 = [BitConverter]::ToUInt32($log, 108)
                    $csrOk = if ($log.Length -ge 116) { [BitConverter]::ToUInt32($log, 112) } else { 0 }
                    Add-Line ("    S1-CSR EC=0x{0:X8} E8=0x{1:X8} Applied=$csrOk" -f $csrEc, $csrE8)
                }
            }
        }
    } catch {
        Add-Line "  (UEFI 变量读取异常: $_)" 'Yellow'
    }
}

$OutFile = Join-Path $WorkDir 'SNOWMOD_DIAG_REPORT.txt'
try {
    [IO.File]::WriteAllLines($OutFile, $Report, [Text.Encoding]::UTF8)
    Write-Host ''
    Write-Host "报告已保存至 / Report saved: $OutFile" -ForegroundColor Green
} catch {}

Wait-KeyExit 0
