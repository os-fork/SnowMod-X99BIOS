@echo off
setlocal
set "DIAG_BAT=%~f0"
title SnowMod-X99BIOS - Windows Read-Only Diagnostic ^& Check-in Report
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "Start-Process -FilePath $env:DIAG_BAT -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:DIAG_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:DIAG_BAT"
if errorlevel 1 pause
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = Split-Path -Parent $BatPath
Set-Location -LiteralPath $WorkDir
try { [Console]::Title = 'SnowMod X99 运行态诊断' } catch {}
Clear-Host

function Wait-KeyExit {
    param([int]$Code = 0)
    Write-Host ''
    Write-Host '操作已结束，仅按空格键关闭窗口...' -ForegroundColor DarkGray
    try {
        if (-not [Console]::IsInputRedirected) {
            do {
                $k = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
            } while ($k.VirtualKeyCode -ne 32)
        }
    } catch {}
    exit $Code
}

function Parse-MicrocodeRev {
    param([byte[]]$Bytes)
    if ($null -eq $Bytes -or $Bytes.Length -lt 4) { return $null }
    if ($Bytes.Length -ge 8) {
        $lo = [BitConverter]::ToUInt32($Bytes, 0)
        $hi = [BitConverter]::ToUInt32($Bytes, 4)
        if ($hi -ne 0) { return $hi }
        return $lo
    }
    return [BitConverter]::ToUInt32($Bytes, 0)
}

$Sep = '===================================================================='
Write-Host $Sep -ForegroundColor Cyan
Write-Host '  SnowMod-X99BIOS 只读实机诊断与打卡报告生成工具' -ForegroundColor White
Write-Host '  Read-Only Firmware Telemetry & Check-In Helper (Windows)' -ForegroundColor Gray
Write-Host $Sep -ForegroundColor Cyan
Write-Host ''

$Report = [System.Collections.Generic.List[string]]::new()
# SnowMod 快照解码开始（两个独立 BAT 同步，离线测试校验）
function Show-AfState([byte[]]$data) {
    $flags=[BitConverter]::ToUInt32($data,24)
    $stage=[BitConverter]::ToUInt32($data,20)
    foreach ($slot in 2,3) {
        if ($slot -eq 3 -and $stage -ne 2) { continue }
        $pos=32+48*$slot
        $phase=@('写后','ReadyToBoot')[$slot-2]
        if ($flags -band (8 -shl (2*($slot-2)))) { Add-Line "  $phase Ring 失配" 'Yellow' }
        if (!($flags -band 1)) { continue }
        $same=$true
        for ($j=0;$j -lt 18;$j++) { if ($data[80+$j] -ne $data[$pos+$j]) { $same=$false } }
        $reserved=(($data[103] -bxor $data[$pos+23]) -band 127)
        for ($j=18;$j -lt 23;$j++) { $reserved=$reserved -bor ($data[80+$j] -bxor $data[$pos+$j]) }
        $want=$data[103] -shr 7
        $got=$data[$pos+23] -shr 7
        if (!$same) { Add-Line "  $phase 倍率字段失配" 'Yellow' }
        if ($reserved) { Add-Line "  $phase 1AF[62:16] 保留位变化，请核查" 'Yellow' }
        if ($want -ne $got) {
            Add-Line "  $phase 1AF[63] $want -> $got，倍率字段一致=$same，控制位单独记录，实际频率需负载验证" 'Yellow'
        } else { Add-Line "  $phase 1AF[63]=$got" }
    }
}

function Fmt-Tau7([int]$code, [int]$tu) {
    if ($code -eq 0) { return '0s' }
    $sec = [Math]::Pow(2, ($code -band 31) - $tu) * (1.0 + (($code -shr 5) -band 3) / 4.0)
    return ('0x{0:X2} ({1:G4}s)' -f $code, $sec)
}

function Show-PowerSnap([byte[]]$p) {
    if (!$p) { return }
    if ($p.Length -lt 88 -or [BitConverter]::ToUInt32($p,0) -ne 0x31575053) {
        Add-Line '  SmPwrSnap 格式未知，跳过' 'Yellow'
        return
    }
    $ver=[BitConverter]::ToUInt32($p,4)
    $stage=[BitConverter]::ToUInt32($p,8)
    if ($stage -notin 1,2 -or !(($ver -eq 1 -and $p.Length -eq 88) -or ($ver -eq 2 -and $p.Length -eq 168))) {
        Add-Line '  SmPwrSnap 格式未知，跳过' 'Yellow'
        return
    }
    $ppStates=@('未请求','已锁，跳过','已写且匹配','已写但读回不符','已请求，接口不可用')
    $csrStates=@('未请求','已锁，跳过','写入字段已回读匹配','已写但读回不符','已请求，接口不可用')
    $pp=[BitConverter]::ToUInt32($p,12)
    $cs=[BitConverter]::ToUInt32($p,16)
    if ($pp -gt 4 -or $cs -gt 4) { Add-Line '  SmPwrSnap 状态异常' 'Yellow'; return }
    $unit=[BitConverter]::ToUInt64($p,48)
    $info=[BitConverter]::ToUInt64($p,56)
    $pu=[int]($unit -band 15)
    $tu=[int](($unit -shr 16) -band 15)
    $eu=[int](($unit -shr 8) -band 31)
    $pScale=[Math]::Pow(2,$pu)
    $raw=$info -band 32767
    Add-Line ('  SmPwrSnap 启动采样 606={0:X16} PU={1} TU={2} EU={3} 614={4:X16} TDP raw={5} ({6:N2} W)' -f $unit,$pu,$tu,$eu,$info,$raw,($raw/$pScale))
    if ($ver -eq 2) {
        $minW = (($info -shr 16) -band 32767) / $pScale
        $maxW = (($info -shr 32) -band 32767) / $pScale
        $ce = [BitConverter]::ToUInt64($p,144)
        $reqTau = [int][BitConverter]::ToUInt32($p,160)
        $skuTau = [int][BitConverter]::ToUInt32($p,164)
        Add-Line ('    v2 614 Min={0:N2} W Max={1:N2} W SKU Max Tau={2} | CE={3:X16} TDP_LIM_PROG={4} TURBO_LIM_PROG={5}' -f $minW,$maxW,(Fmt-Tau7 $skuTau $tu),$ce,(($ce -shr 29) -band 1),(($ce -shr 28) -band 1))
        if ($reqTau -gt 0 -and $skuTau -gt 0) {
            $reqSec = [Math]::Pow(2, ($reqTau -band 31) - $tu) * (1.0 + (($reqTau -shr 5) -band 3) / 4.0)
            $skuSec = [Math]::Pow(2, ($skuTau -band 31) - $tu) * (1.0 + (($skuTau -shr 5) -band 3) / 4.0)
            if ($reqSec -gt $skuSec) {
                Add-Line ('    注意: 请求 PL1 Tau={0} 高于 SKU 最大时间窗 {1}，硬件可能按 SKU 上限钳制' -f (Fmt-Tau7 $reqTau $tu),(Fmt-Tau7 $skuTau $tu)) 'Yellow'
            }
        }
    }
    Add-Line ('  PP0 601 {0}，请求 raw={1}' -f $ppStates[$pp],[BitConverter]::ToUInt32($p,20))
    foreach ($i in 0..2) {
        if ($i -eq 2 -and $stage -ne 2) { continue }
        $m=[BitConverter]::ToUInt64($p,(24+8*$i))
        Add-Line ('    {0} 601={1:X16} Lock={2} 限值 raw={3} ({4:N3} A)' -f @('写前','写后','ReadyToBoot')[$i],$m,(($m -shr 31) -band 1),($m -band 8191),(($m -band 8191)/8.0))
    }
    if ($ver -eq 2) {
        $stFlags=[BitConverter]::ToUInt32($p,152)
        if ($stFlags -band 1) {
            $m=[BitConverter]::ToUInt64($p,104)
            Add-Line ('    EndOfDxe 601={0:X16} Lock={1} 限值 raw={2} ({3:N3} A)' -f $m,(($m -shr 31) -band 1),($m -band 8191),(($m -band 8191)/8.0))
        }
        Add-Line '  MSR 0x610 阶段采样'
        $mRows=@(@('写前',112,$true),@('写后',120,$true),@('EndOfDxe',128,[bool]($stFlags -band 1)),@('ReadyToBoot',136,($stage -eq 2)))
        foreach ($row in $mRows) {
            if (!$row[2]) { continue }
            $m=[BitConverter]::ToUInt64($p,$row[1])
            $pl1W=($m -band 32767) / $pScale
            $pl2W=(($m -shr 32) -band 32767) / $pScale
            $tauC=[int](($m -shr 17) -band 127)
            $lk=($m -shr 63) -band 1
            Add-Line ('    {0} 610={1:X16} PL1={2:N2}W Tau={3} PL2={4:N2}W Lock={5}' -f $row[0],$m,$pl1W,(Fmt-Tau7 $tauC $tu),$pl2W,$lk)
        }
    }
    Add-Line ("  PCU CSR " + $csrStates[$cs])
    if ($p[80] -eq 1) {
        foreach ($i in 0,1) {
            $ec=[BitConverter]::ToUInt32($p,(68+8*$i))
            Add-Line ('    {0} E8={1:X8} EC={2:X8} Lock={3}' -f @('写前','处理后')[$i],[BitConverter]::ToUInt32($p,(64+8*$i)),$ec,($ec -shr 31))
        }
    } else { Add-Line '    CSR 未采到' }
    if ($ver -eq 2) {
        $stFlags=[BitConverter]::ToUInt32($p,152)
        $mis=[BitConverter]::ToUInt32($p,156)
        if ($stFlags -band 8) {
            Add-Line '    EndOfDxe 注册失败，无法采样 CSR/610' 'Yellow'
        } elseif (!($stFlags -band 1)) {
            Add-Line '    EndOfDxe 未触发'
        } elseif ($stFlags -band 2) {
            $e8=[BitConverter]::ToUInt32($p,88)
            $ec=[BitConverter]::ToUInt32($p,92)
            Add-Line ('    EndOfDxe E8={0:X8} EC={1:X8} Lock={2}' -f $e8,$ec,($ec -shr 31))
        } else {
            Add-Line '    EndOfDxe 已触发但 CSR 不可用' 'Yellow'
        }
        if ($stage -eq 2) {
            if ($stFlags -band 4) {
                $e8=[BitConverter]::ToUInt32($p,96)
                $ec=[BitConverter]::ToUInt32($p,100)
                Add-Line ('    ReadyToBoot E8={0:X8} EC={1:X8} Lock={2}' -f $e8,$ec,($ec -shr 31))
            } else {
                Add-Line '    ReadyToBoot CSR 不可用' 'Yellow'
            }
        }
        $checks=@()
        if ($p[80] -eq 1) { $checks += ,@('处理后',72,76,120) }
        if ($stFlags -band 2) { $checks += ,@('EndOfDxe',88,92,128) }
        if ($stage -eq 2 -and ($stFlags -band 4)) { $checks += ,@('ReadyToBoot',96,100,136) }
        foreach ($chk in $checks) {
            [uint32]$ce8=[BitConverter]::ToUInt32($p,$chk[1])
            [uint32]$cec=[BitConverter]::ToUInt32($p,$chk[2])
            [uint64]$m610=[BitConverter]::ToUInt64($p,$chk[3])
            [uint32]$mlo=[BitConverter]::ToUInt32($p,$chk[3])
            [uint32]$mhi=[BitConverter]::ToUInt32($p,($chk[3]+4))
            [uint32]$x8=([uint32]($ce8 -bxor $mlo))
            [uint32]$xc=([uint32]($cec -bxor $mhi))
            if ($x8 -ne 0 -or $xc -ne 0) {
                $note = if (($xc -band [uint32]0x7FFF0000) -ne 0) { '（EC 高位[30:16] 差异(PL2 Clamp/时间窗，CSR 保留原值未覆盖)）' } else { '' }
                Add-Line ('    {0} CSR 与 MSR 0x610 差异: E8^610lo={1:X8} EC^610hi={2:X8}{3}' -f $chk[0],$x8,$xc,$note) 'Yellow'
            }
        }
        if ($mis -band 0x10) { Add-Line '    漂移告警: EndOfDxe MSR 0x610 相对写后发生变化' 'Yellow' }
        if ($mis -band 0x20) { Add-Line '    漂移告警: EndOfDxe PCU CSR 相对写后发生变化' 'Yellow' }
        if ($mis -band 0x80) { Add-Line '    漂移告警: ReadyToBoot MSR 0x610 相对写后发生变化' 'Yellow' }
        if ($mis -band 0x100) { Add-Line '    漂移告警: ReadyToBoot PCU CSR 相对写后发生变化' 'Yellow' }
    }
}

function Show-MpSnap([byte[]]$p) {
    if (!$p -or $p.Length -ne 56 -or [BitConverter]::ToUInt32($p,0) -ne 0x31504D53 -or [BitConverter]::ToUInt32($p,4) -ne 1) { return }
    $reasons=@('已同步','配置无效或 OC 关闭','BSP 不支持','无有效覆盖请求或倍率不符','AP 型号不同','AP 微码非零','AP 已锁','ocBins 不同','核数无效或不同','AP 调度失败','AP 倍率读回不符')
    $pp=@('未请求','已锁','已写且匹配','写后不符')
    if ($p[8] -ge $reasons.Count -or $p[12] -ge $pp.Count) { return }
    Add-Line ('  SmMpSnap {0}' -f $reasons[$p[8]])
    if ($p[16] -band 1) {
        Add-Line ('    Socket {0} 处理后 1AE={1:X16} 1AF={2:X16} PP0={3}' -f $p[20],[BitConverter]::ToUInt64($p,24),[BitConverter]::ToUInt64($p,32),$pp[$p[12]])
    }
    if ($p[16] -band 2) { Add-Line ('    ReadyToBoot 1AE={0:X16} 1AF={1:X16}' -f [BitConverter]::ToUInt64($p,40),[BitConverter]::ToUInt64($p,48)) }
}
# SnowMod 快照解码结束

function Add-Line {
    param([string]$Text, [string]$Color = 'White')
    Write-Host $Text -ForegroundColor $Color
    $Report.Add($Text)
}

Add-Line '```text' 'DarkGray'
Add-Line '=== SnowMod-X99BIOS Check-In Diagnostic (Read-Only / Anonymized) ===' 'Cyan'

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

# 2. CPU & Microcode Revision (MSR 0x8B)
Add-Line '[2/5] 处理器与微码状态 / CPU & Microcode (MSR 0x8B)' 'Cyan'
try {
    $cpus = @(Get-CimInstance Win32_Processor -ErrorAction Stop)
    $idx = 0
    $isV4 = $false
    foreach ($c in $cpus) {
        if (($c.Name -match '\bv4\b') -or ($c.Caption -match 'Family 6 Model 79\b')) {
            $isV4 = $true
        }
        Add-Line ("  Socket #$idx   : $($c.Name.Trim()) | Cores=$($c.NumberOfCores) Threads=$($c.NumberOfLogicalProcessors) | MaxMHz=$($c.MaxClockSpeed)")
        $idx++
    }
    if ($isV4) {
        Add-Line '  [E5 v4 提示] 检测到 Broadwell-EP (E5 v4)：甜点版默认关闭 CPU C6 报告，会导致单核/双核睿频卡在全核上限；请进 BIOS [高级电源管理配置 -> CPU C 状态控制] 将「CPU C6 报告」设为「启用」（封装 C 状态限制保持 C0/C1 即可；若极少数情况不稳或冻屏请改回禁用）。' 'Yellow'
    }
} catch {
    Add-Line "  (CPU 查询失败: $_)" 'Yellow'
}
try {
    $cpReg = Get-ItemProperty 'HKLM:\HARDWARE\DESCRIPTION\System\CentralProcessor\0' -ErrorAction Stop
    $curUcode = Parse-MicrocodeRev $cpReg.'Update Revision'
    $prevUcode = Parse-MicrocodeRev $cpReg.'Previous Update Revision'
    if ($null -ne $curUcode) {
        $prevText = if ($null -ne $prevUcode) { ('0x{0:X8}' -f $prevUcode) } else { 'N/A' }
        $ucodeStatus = if ($curUcode -eq 0) {
            'NO_UCODE (MSR 0x8B=0, E5 v3 鸡血前提满足)'
        } elseif ($null -ne $prevUcode -and $prevUcode -eq 0 -and $curUcode -ne 0) {
            'OS_OVERRIDDEN (BIOS 为 0 但被 Windows 加载了微码，请启用 mcupdate 旁路)'
        } else {
            'LOADED (BIOS 或系统已加载微码; E5 v4 属正常，E5 v3 请确认)'
        }
        $uColor = if ($curUcode -eq 0) { 'Green' } elseif ($null -ne $prevUcode -and $prevUcode -eq 0) { 'Yellow' } else { 'White' }
        Add-Line ("  Microcode   : Cur=0x{0:X8} | Pre-OS=$prevText | $ucodeStatus" -f $curUcode) $uColor
    } else {
        Add-Line '  Microcode   : (未读到 Update Revision)' 'Yellow'
    }
} catch {
    Add-Line "  Microcode   : (注册表查询失败: $_)" 'Yellow'
}
Add-Line ''

# Native P/Invoke Helpers (UEFI Variables + PCIe BAR Probe)
$CSharp = @'
using System;
using System.Collections.Generic;
using System.Runtime.InteropServices;

public static class UefiDiag {
    [DllImport("kernel32.dll", SetLastError = true)]
    public static extern bool GetFirmwareType(out uint FirmwareType);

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

    [DllImport("kernel32.dll", SetLastError = true)]
    public static extern bool CloseHandle(IntPtr hObject);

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
            return AdjustTokenPrivileges(hTok, false, ref tp, 0, IntPtr.Zero, IntPtr.Zero) && Marshal.GetLastWin32Error() == 0;
        } finally {
            CloseHandle(hTok);
        }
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

public static class PciBarProbe {
    [DllImport("cfgmgr32.dll", CharSet = CharSet.Unicode)]
    public static extern uint CM_Locate_DevNodeW(out uint pdnDevInst, string pDeviceID, uint ulFlags);

    [DllImport("cfgmgr32.dll")]
    public static extern uint CM_Get_First_Log_Conf(out IntPtr plcLogConf, uint dnDevInst, uint ulFlags);

    [DllImport("cfgmgr32.dll")]
    public static extern uint CM_Get_Next_Res_Des(out IntPtr prdResDes, IntPtr rdResDes, uint ForResource, out uint pResourceID, uint ulFlags);

    [DllImport("cfgmgr32.dll")]
    public static extern uint CM_Get_Res_Des_Data_Size(out uint pulSize, IntPtr rdResDes, uint ulFlags);

    [DllImport("cfgmgr32.dll")]
    public static extern uint CM_Get_Res_Des_Data(IntPtr rdResDes, byte[] Buffer, uint BufferLen, uint ulFlags);

    [DllImport("cfgmgr32.dll")]
    public static extern uint CM_Free_Log_Conf_Handle(IntPtr lcLogConf);

    [DllImport("cfgmgr32.dll")]
    public static extern uint CM_Free_Res_Des_Handle(IntPtr rdResDes);

    public static string InspectDeviceBars(string pnpId) {
        uint devInst;
        if (CM_Locate_DevNodeW(out devInst, pnpId, 0) != 0) return null;
        IntPtr lc;
        if (CM_Get_First_Log_Conf(out lc, devInst, 2) != 0) return null; // ALLOC_LOG_CONF = 2
        ulong maxBytes = 0;
        bool hasAbove4G = false;
        try {
            IntPtr cur = lc;
            IntPtr next;
            uint resType;
            while (CM_Get_Next_Res_Des(out next, cur, 0, out resType, 0) == 0) {
                if (cur != lc) CM_Free_Res_Des_Handle(cur);
                cur = next;
                uint rBase = resType & 0x1FU;
                if (rBase != 1U && rBase != 7U) continue; // ResType_Mem (1) or ResType_MemLarge (7)
                uint sz;
                if (CM_Get_Res_Des_Data_Size(out sz, cur, 0) == 0 && sz >= 24) {
                    byte[] buf = new byte[sz];
                    if (CM_Get_Res_Des_Data(cur, buf, sz, 0) == 0) {
                        ulong start = BitConverter.ToUInt64(buf, 8);
                        ulong end = BitConverter.ToUInt64(buf, 16);
                        if (end >= start) {
                            ulong len = (end - start) + 1UL;
                            if (len > maxBytes) maxBytes = len;
                            if (start >= 0x100000000UL) hasAbove4G = true;
                        }
                    }
                }
            }
            if (cur != lc) CM_Free_Res_Des_Handle(cur);
        } finally {
            CM_Free_Log_Conf_Handle(lc);
        }
        if (maxBytes == 0) return null;
        ulong maxMb = maxBytes / (1024UL * 1024UL);
        string status = maxMb >= 512UL
            ? "ReBAR_ACTIVE"
            : (hasAbove4G ? "Above4G_ON (MaxBAR<=256MB, ReBAR 未开启或显卡未启用)" : "32bit_MMIO (Above4G/ReBAR 未开启)");
        return string.Format("MaxBAR={0}MB | Above4G={1} | {2}", maxMb, hasAbove4G ? "Yes" : "No", status);
    }
}
'@
$NativeLoaded = $false
try {
    Add-Type -TypeDefinition $CSharp -ErrorAction Stop
    $NativeLoaded = $true
} catch {
    Add-Line "  (底层探针加载失败: $_)" 'Yellow'
}

# 3. Boot Mode, Partition Style & GPU ReBAR Status
Add-Line '[3/5] 引导模式、系统盘分区与 ReBAR 状态 / Boot, GPT & ReBAR' 'Cyan'
$FirmwareType = 'Unknown'
if ($NativeLoaded) {
    try {
        [uint32]$fwType = 0
        if ([UefiDiag]::GetFirmwareType([ref]$fwType)) {
            if ($fwType -eq 2) { $FirmwareType = 'UEFI' }
            elseif ($fwType -eq 1) { $FirmwareType = 'Legacy BIOS (MBR/CSM)' }
        }
    } catch {}
}
if ($FirmwareType -eq 'Unknown') {
    try {
        $peType = (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control' -Name 'PEFirmwareType' -ErrorAction SilentlyContinue).PEFirmwareType
        if ($peType -eq 2) { $FirmwareType = 'UEFI' }
        elseif ($peType -eq 1) { $FirmwareType = 'Legacy BIOS (MBR/CSM)' }
    } catch {}
}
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

if ($NativeLoaded) {
    try {
        $dispMap = @{}
        Get-ChildItem 'HKLM:\SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}' -ErrorAction SilentlyContinue |
            Where-Object { $_.PSChildName -match '^\d{4}$' } | ForEach-Object {
                $dp = Get-ItemProperty $_.PSPath -ErrorAction SilentlyContinue
                if ($dp.DriverDesc -and $dp.MatchingDeviceId) {
                    $dispMap[$dp.MatchingDeviceId.ToUpper()] = $dp.DriverDesc
                }
            }
        $gpuIdx = 0
        Get-ChildItem 'HKLM:\SYSTEM\CurrentControlSet\Enum\PCI' -ErrorAction SilentlyContinue | ForEach-Object {
            Get-ChildItem $_.PSPath -ErrorAction SilentlyContinue | ForEach-Object {
                $p = Get-ItemProperty $_.PSPath -ErrorAction SilentlyContinue
                if ($p.ClassGUID -eq '{4d36e968-e325-11ce-bfc1-08002be10318}') {
                    $pnpId = $_.PSPath -replace '^.*\\Enum\\', ''
                    $barInfo = [PciBarProbe]::InspectDeviceBars($pnpId)
                    if ($barInfo) {
                        $gpuName = $null
                        foreach ($hw in @($p.HardwareID)) {
                            if ($hw -and $dispMap.ContainsKey($hw.ToUpper())) { $gpuName = $dispMap[$hw.ToUpper()]; break }
                        }
                        if (-not $gpuName) {
                            $gpuName = if ($p.FriendlyName) { $p.FriendlyName } elseif ($p.DeviceDesc -match ';(.+)$') { $matches[1] } else { $p.DeviceDesc }
                        }
                        $gColor = if ($barInfo -match 'ReBAR_ACTIVE') { 'Green' } elseif ($barInfo -match 'Above4G=Yes') { 'Cyan' } else { 'Yellow' }
                        Add-Line ("  GPU #$gpuIdx      : $gpuName | $barInfo") $gColor
                        $gpuIdx++
                    }
                }
            }
        }
        if ($gpuIdx -eq 0) {
            Add-Line '  GPU ReBAR   : (未检测到已分配 PCIe BAR 的显卡设备)' 'Gray'
        }
    } catch {
        Add-Line "  (GPU BAR 检测失败: $_)" 'Yellow'
    }
}
Add-Line ''

# 4. Win10/11 Microcode Bypass Status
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
        Add-Line ('  mcupdate    : STOCK ACTIVE (原版 Intel 微码加载器启用中; 若 E5 v3 鸡血已生效则无需旁路，仅未生效时运行 微码开关工具.bat)') 'Yellow'
    }
} else {
    Add-Line '  mcupdate    : MISSING (mcupdate_GenuineIntel.dll 不存在，Win10/11 存在修复循环风险!)' 'Red'
}
Add-Line ''

# 5. Live UEFI Runtime Diagnostic Variables
Add-Line '[5/5] UEFI 固件运行态诊断变量 / Live UEFI Diag Variables' 'Cyan'
if ($FirmwareType -ne 'UEFI') {
    Add-Line '  (当前为 Legacy/CSM 引导，Windows 无法读取 UEFI 运行时变量)' 'Yellow'
} elseif ($NativeLoaded) {
    try {
        $privOk = [UefiDiag]::EnableEnvPrivilege()
        if (-not $privOk) {
            Add-Line '  (无法启用 SeSystemEnvironmentPrivilege，请确认以管理员运行)' 'Yellow'
        }
        $guidA134 = '{A134C001-0001-4C34-9A00-000000000001}'
        $a134Names = @(
            'A3v1A134Dig','AgldA134Dig','AngxuA134Dig','Bd3A134Dig','Bd4A134Dig','Cd3A134Dig','Cf4A134Dig','Ch8A134Dig',
            'D3m4A134Dig','D3mA134Dig','D4mA134Dig','D8iA134Dig','Dd41A134Dig','Ev3vA134Dig','F8V50A134Dg','F8dpA134Dig',
            'F8dv2A134Dig','Gm9A134Dig','H8mtA134Dig','HnT8v70A134Dig','HuanaA134Dig','JingyA134Dig','Js8d3A134Dig',
            'JxV9sA134Dig','Jy8d4A134Dig','Kl115A134Dg','Md3A134Dig','Mgv23A134Dig','Mhd3A134Dig','Mr9A134Dig',
            'P8d3A134Dig','Pf4A134Dig','Pf7A134Dig','Sm17A4A134D','Sm17C5A134D','Sm17CAA134D','Sm17CBA134D',
            'Sm17ECA134D','SoyoA134Dig','TFV30A134Dg','TFV3RA134Dg','Tf7A134Dig','Tid3A134Dig','Tid4A134Dig',
            'X99E3A134Dg','X9Ud4A134Dig','Xd4A134Dig','XisA134Dig','XmdA134Dig','Yf3A134Dig','Yj3mA134Dig',
            'Zd15A134Dig','Zxd3A134Dig','SmX10A134Dig','Qd3A134Dig','V9sMvA134Dig','D4m411A134D','PasnI9tA134Dig','I9tA134Dig','SnowA134Dig',
            'D3m121A134Dg','Du99A134Dig','E097A134Dig','G581A134Dig','Gm8d3A134Dg','Kl114A134Dg','Mg3v2A134Dig','Mgd304A134D','P316A134Dig','P390A134Dig','Qd32A134Dig','Tb131A134Dg','X94MFA134Dg'
        )
        $foundA134 = $false
        foreach ($vn in $a134Names) {
            $raw = [UefiDiag]::ReadVar($vn, $guidA134)
            if ($null -ne $raw -and $raw.Length -ge 4) {
                $foundA134 = $true
                $val = [BitConverter]::ToUInt32($raw, 0)
                $flags = @()
                if ([int64]$val -eq 0x80000000L) { $flags += 'INTEL_SETUP_SIZE_MISMATCH' }
                if ($val -band 0x00000001) { $flags += 'OC_FEATURE_OFF' }
                if ($val -band 0x00000002) { $flags += 'MC_GATE_OK' }
                if ($val -band 0x00000004) { $flags += 'IA_UV' }
                if ($val -band 0x00000008) { $flags += 'CLR_UV' }
                if ($val -band 0x00000010) { $flags += 'SA_UV' }
                if ($val -band 0x00000020) { $flags += 'PL610_WRITTEN' }
                if ($val -band 0x00000040) { $flags += 'PL610_LOCKED_SKIP' }
                if ($val -band 0x00000080) { $flags += 'OC_LOCK_SET' }
                if ($val -band 0x00000100) { $flags += 'TURBO_APPLIED(启动阶段标志)' }
                if ($val -band 0x00010000) { $flags += 'OC_LOCK_SKIPPED' }
                if ($val -band 0x00020000) { $flags += 'DIAG_VERIFY_FAIL(旧版含控制位差，见快照)' }
                if ($val -band 0x00040000) { $flags += 'SVID_WARM_RESET_DONE(已自动热复位)' }
                if ($val -band 0x00000200) { $flags += 'CSR0_MIRRORED' }
                if ($val -band 0x00000400) { $flags += 'CSR0_LOCKED_SKIP' }
                if ($val -band 0x00000800) { $flags += 'TAU610_WRITTEN' }
                if ($val -band 0x00001000) { $flags += 'SVID_DISABLED' }
                if ($val -band 0x00002000) { $flags += 'SVID_VR_OVERRIDE' }
                if ($val -band 0x00004000) { $flags += 'CUR601_WRITTEN' }
                if ($val -band 0x00008000) { $flags += 'XE_BYPASS' }
                if ($val -band 0x40000000) { $flags += 'NO_V3_GATE(v4/ucode)' }
                Add-Line ("  A134 Diag ($vn) : 0x{0:X8} [{1}]" -f $val, ($flags -join ', ')) 'Green'
            }
        }
        if (-not $foundA134) {
            Add-Line '  A134 Diag   : 未找到 v5 诊断变量 (可能为经典版 / 早期无 Dig 版 / 非 SnowMod 固件)' 'Gray'
        }

        Show-PowerSnap ([UefiDiag]::ReadVar('SmPwrSnap',$guidA134))
        $perf = [UefiDiag]::ReadVar('SmPerfSnap',$guidA134)
        if ($perf -and $perf.Length -eq 224 -and [BitConverter]::ToUInt32($perf,0) -eq 0x31504653 -and [BitConverter]::ToUInt32($perf,4) -eq 1) {
            Show-AfState $perf
            Add-Line ("  v5.6 BSP    : Mode={0}, Stage={1}, Flags=0x{2:X}, Diag=0x{3:X}，详细倍率请看鸡血超频检测" -f [BitConverter]::ToUInt32($perf,16),[BitConverter]::ToUInt32($perf,20),[BitConverter]::ToUInt32($perf,24),[BitConverter]::ToUInt32($perf,28))
        }
        $guidMp = '{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}'
        Show-MpSnap ([UefiDiag]::ReadVar('SmMpSnap',$guidMp))
        foreach ($pfx in @('SmX10','Dd41','Dd31','F8dv2','J8d3','Js8d3')) {
            $dig = [UefiDiag]::ReadVar("${pfx}Dig", $guidMp)
            if ($null -ne $dig -and $dig.Length -ge 1) {
                Add-Line ("  MpAll (${pfx}Dig) : 0x{0:X2}" -f $dig[0]) 'Green'
            }
            $log = [UefiDiag]::ReadVar("${pfx}Log", $guidMp)
            if ($null -ne $log -and $log.Length -ge 40) {
                $phase = $log[0]; $dval = $log[1]; $lskip = $log[2]; $apunl = $log[3]
                $bsp1ad = [BitConverter]::ToUInt64($log, 16)
                $bsp610 = [BitConverter]::ToUInt64($log, 24)
                $bsp194 = [BitConverter]::ToUInt64($log, 32)
                Add-Line ("  MpAll (${pfx}Log) : Phase=$phase Diag=0x{0:X2} LockedSkip=$lskip ApUnlocked=$apunl" -f $dval)
                Add-Line ("    BSP   1AD=0x{0:X16} 610=0x{1:X16} 194=0x{2:X16}" -f $bsp1ad, $bsp610, $bsp194)
                if ($log.Length -ge 104) {
                    $rtb1ad = [BitConverter]::ToUInt64($log, 80)
                    $rtb610 = [BitConverter]::ToUInt64($log, 88)
                    $rtb194 = [BitConverter]::ToUInt64($log, 96)
                    Add-Line ("    RTB-S1 1AD=0x{0:X16} 610=0x{1:X16} 194=0x{2:X16}" -f $rtb1ad, $rtb610, $rtb194)
                }
                if ($log.Length -ge 116) {
                    $csrEc = [BitConverter]::ToUInt32($log, 104)
                    $csrE8 = [BitConverter]::ToUInt32($log, 108)
                    $csrOk = [BitConverter]::ToUInt32($log, 112)
                    Add-Line ("    S1-CSR EC=0x{0:X8} E8=0x{1:X8} Applied=$csrOk" -f $csrEc, $csrE8)
                }
            }
        }
    } catch {
        Add-Line "  (UEFI 变量读取异常: $_)" 'Yellow'
    }
}
Add-Line '```' 'DarkGray'

$OutFile = Join-Path $WorkDir '运行态诊断报告.txt'
try {
    [IO.File]::WriteAllLines($OutFile, $Report, [Text.UTF8Encoding]::new($false))
    Write-Host ''
    Write-Host "报告已保存至 / Report saved: $OutFile" -ForegroundColor Green
} catch {}

try {
    Set-Clipboard -Value ($Report -join [Environment]::NewLine) -ErrorAction Stop
    Write-Host '已自动复制到剪贴板，可直接粘贴到官网打卡墙或 GitHub Issue / Copied to clipboard!' -ForegroundColor Cyan
} catch {}

Wait-KeyExit 0
