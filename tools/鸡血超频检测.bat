@echo off
setlocal
set "OC_BAT=%~f0"
title SnowMod-X99BIOS - OC Settings Inspector (SmOcSnap Read-Only)
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "Start-Process -FilePath $env:OC_BAT -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:OC_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:OC_BAT"
if errorlevel 1 pause
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = Split-Path -Parent $BatPath
Set-Location -LiteralPath $WorkDir
try { [Console]::Title = 'SnowMod X99 鸡血超频检测' } catch {}
Clear-Host

function Wait-KeyExit {
    param([int]$Code = 0)
    Write-Host ''
    Write-Host '已完成，报告已保存并自动复制到剪贴板，仅按空格键关闭窗口...' -ForegroundColor DarkGray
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

function Get-U8  ([byte[]]$b, [int]$off) { return [int]$b[$off] }
function Get-U16 ([byte[]]$b, [int]$off) { return [int][BitConverter]::ToUInt16($b, $off) }
function Get-U32 ([byte[]]$b, [int]$off) { return [uint32][BitConverter]::ToUInt32($b, $off) }
function Fmt-OnOff ([int]$v) { if ($v -eq 1) { return '启用 (1)' } elseif ($v -eq 0) { return '禁用 (0)' } else { return "未知 ($v)" } }
function Fmt-SignMv ([int]$mv, [int]$neg) {
    if ($mv -eq 0) { return '0 mV (默认)' }
    $sign = if ($neg -eq 1) { '-' } else { '+' }
    return "$sign$mv mV (raw=$mv, prefix=$neg)"
}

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

$CSharp = @'
using System;
using System.Runtime.InteropServices;

public static class UefiNvram {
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

$Sep = '===================================================================='
Write-Host $Sep -ForegroundColor Cyan
Write-Host '  SnowMod-X99BIOS 超频设置只读检测工具 (SmOcSnap / 免驱动)' -ForegroundColor White
Write-Host '  Read-Only UEFI SmOcSnap & A134 Diag Inspector (支持全主板布局)' -ForegroundColor Gray
Write-Host $Sep -ForegroundColor Cyan
Write-Host ''

Add-Line '=== SnowMod-X99BIOS OC Settings Dump (Read-Only) ===' 'Cyan'
Add-Line ("检测时间 : " + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')) 'Gray'

# 1. Board / BIOS / CPU / Microcode
Add-Line ''
Add-Line '[1/4] 硬件、BIOS 与微码' 'Cyan'
try {
    $bb   = Get-CimInstance Win32_BaseBoard -ErrorAction Stop
    $bios = Get-CimInstance Win32_BIOS -ErrorAction Stop
    Add-Line ("  主板     : $($bb.Manufacturer) | $($bb.Product) | Ver=$($bb.Version)")
    Add-Line ("  BIOS     : $($bios.SMBIOSBIOSVersion) | Date=$($bios.ReleaseDate)")
} catch {
    Add-Line "  (主板/BIOS 信息读取失败: $_)" 'Yellow'
}
$IsV4 = $false
try {
    $cpus = @(Get-CimInstance Win32_Processor -ErrorAction Stop)
    foreach ($c in $cpus) {
        if (($c.Name -match '\bv4\b') -or ($c.Caption -match 'Family 6 Model 79\b')) {
            $IsV4 = $true
        }
        Add-Line ("  CPU      : $($c.Name.Trim()) | $($c.NumberOfCores)C/$($c.NumberOfLogicalProcessors)T | Base=$($c.MaxClockSpeed)MHz")
    }
} catch {
    Add-Line "  (CPU 信息读取失败: $_)" 'Yellow'
}
$NativeOk = $false
try {
    Add-Type -TypeDefinition $CSharp -ErrorAction Stop
    $NativeOk = $true
} catch {
    Add-Line "  [错误] 底层接口初始化失败: $_" 'Red'
}

$FwType = 'Unknown'
if ($NativeOk) {
    [uint32]$ft = 0
    if ([UefiNvram]::GetFirmwareType([ref]$ft)) {
        if ($ft -eq 2) { $FwType = 'UEFI' }
        elseif ($ft -eq 1) { $FwType = 'Legacy/CSM' }
    }
}

$GuidA134 = '{A134C001-0001-4C34-9A00-000000000001}'
$privOk = $false
$perfErr = 0
$perfPre = $null
if ($NativeOk -and $FwType -eq 'UEFI') {
    $privOk = [UefiNvram]::EnableEnvPrivilege()
    $perfPre = [UefiNvram]::ReadVar('SmPerfSnap', $GuidA134, [ref]$perfErr)
}

$bootMc = $null
if ($null -ne $perfPre -and $perfPre.Length -eq 224 -and (Get-U32 $perfPre 0) -eq 0x31504653 -and (Get-U32 $perfPre 4) -eq 1) {
    $bootMc = Get-U32 $perfPre 12
}

try {
    $cpReg = Get-ItemProperty 'HKLM:\HARDWARE\DESCRIPTION\System\CentralProcessor\0' -ErrorAction Stop
    $curMc  = Parse-MicrocodeRev $cpReg.'Update Revision'
    $prevMc = Parse-MicrocodeRev $cpReg.'Previous Update Revision'
    $curTxt  = if ($null -ne $curMc)  { '0x{0:X8}' -f $curMc }  else { 'N/A' }
    $prevTxt = if ($null -ne $prevMc) { '0x{0:X8}' -f $prevMc } else { 'N/A' }
    if ($null -ne $bootMc) {
        $bootTxt = '0x{0:X8}' -f $bootMc
        if ($null -ne $prevMc -and $prevMc -ne $bootMc) {
            Add-Line ("  微码     : 当前=$curTxt | BIOS启动(SmPerfSnap)=$bootTxt (注册表Previous=$prevTxt)")
        } else {
            Add-Line ("  微码     : 当前=$curTxt | BIOS启动(SmPerfSnap)=$bootTxt")
        }
    } else {
        Add-Line ("  微码     : 当前=$curTxt | BIOS移交(注册表Previous)=$prevTxt")
    }
} catch {
    if ($null -ne $bootMc) {
        Add-Line ("  微码     : 当前=(读取失败) | BIOS启动(SmPerfSnap)=0x{0:X8}" -f $bootMc) 'Yellow'
    } else {
        Add-Line "  微码     : (读取失败)" 'Yellow'
    }
}
Add-Line ("  引导模式 : $FwType")

if (-not $NativeOk -or $FwType -ne 'UEFI') {
    Add-Line ''
    Add-Line '[中止] 当前不是 UEFI 引导或接口不可用，Windows 无法读取 UEFI 运行时变量。' 'Red'
    $ReportText = ($Report -join "`r`n")
    [IO.File]::WriteAllText((Join-Path $WorkDir '鸡血超频检测报告.txt'), $ReportText, [Text.UTF8Encoding]::new($false))
    try { Set-Clipboard -Value $ReportText } catch {}
    Wait-KeyExit 1
}

if (-not $privOk) {
    Add-Line '  [警告] SeSystemEnvironmentPrivilege 提权失败，请确认已右键“以管理员身份运行”。' 'Yellow'
}

# 2. A134C001 Live Diag Variable
Add-Line ''
Add-Line '[2/4] SnowMod A134 驱动运行态诊断变量' 'Cyan'
$A134Tags = @(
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
$A134Val = $null
$A134Name = $null
foreach ($tag in $A134Tags) {
    $err = 0
    $raw = [UefiNvram]::ReadVar($tag, $GuidA134, [ref]$err)
    if ($null -ne $raw -and $raw.Length -ge 4) {
        $A134Val = [BitConverter]::ToUInt32($raw, 0)
        $A134Name = $tag
        break
    }
}
if ($null -ne $A134Val) {
    $fl = @()
    if ([int64]$A134Val -band 0x80000000L) { $fl += 'INTEL_SETUP_SIZE_MISMATCH' }
    if ($A134Val -band 0x40000000) { $fl += 'NO_V3_GATE(v4/有微码)' }
    if ($A134Val -band 0x00000001) { $fl += 'OC_FEATURE_OFF' }
    if ($A134Val -band 0x00000002) { $fl += 'MC_GATE_OK' }
    if ($A134Val -band 0x00000004) { $fl += 'IA_UV' }
    if ($A134Val -band 0x00000008) { $fl += 'CLR_UV' }
    if ($A134Val -band 0x00000010) { $fl += 'SA_UV' }
    if ($A134Val -band 0x00000020) { $fl += 'PL610_WRITTEN' }
    if ($A134Val -band 0x00000040) { $fl += 'PL610_LOCKED_SKIP' }
    if ($A134Val -band 0x00000080) { $fl += 'OC_LOCK_SET(0x194已锁!)' }
    if ($A134Val -band 0x00000100) { $fl += 'TURBO_APPLIED(启动阶段标志)' }
    if ($A134Val -band 0x00010000) { $fl += 'OC_LOCK_SKIPPED' }
    if ($A134Val -band 0x00020000) { $fl += 'DIAG_VERIFY_FAIL(旧版含控制位差，见快照)' }
    if ($A134Val -band 0x00040000) { $fl += 'SVID_WARM_RESET_DONE(已自动热复位)' }
    if ($A134Val -band 0x00000200) { $fl += 'CSR0_MIRRORED' }
    if ($A134Val -band 0x00000400) { $fl += 'CSR0_LOCKED_SKIP' }
    if ($A134Val -band 0x00000800) { $fl += 'TAU610_WRITTEN' }
    if ($A134Val -band 0x00001000) { $fl += 'SVID_DISABLED' }
    if ($A134Val -band 0x00002000) { $fl += 'SVID_VR_OVERRIDE' }
    if ($A134Val -band 0x00004000) { $fl += 'CUR601_WRITTEN' }
    if ($A134Val -band 0x00008000) { $fl += 'XE_BYPASS(已识别不锁倍频XE放行)' }
    Add-Line ("  $A134Name = 0x{0:X8} [{1}]" -f $A134Val, ($fl -join ', ')) 'Green'
} else {
    Add-Line '  未读到 A134 诊断变量 (可能是未带 A134 的经典版或非 SnowMod 固件)' 'Yellow'
}

# 3. Read SmOcSnap (BS|RT volatile snapshot exported by A134C001)
Add-Line ''
Add-Line '[3/4] BIOS 超频设置启动快照 (SmOcSnap)' 'Cyan'
$snapErr = 0
$Snap = [UefiNvram]::ReadVar('SmOcSnap', $GuidA134, [ref]$snapErr)

$Issues = [System.Collections.Generic.List[string]]::new()
$SnapValid = $false

if ($null -eq $Snap) {
    Add-Line ("  未读到 SmOcSnap 快照 (Win32Error=$snapErr)") 'Yellow'
    Add-Line '  说明: 仅带 SmOcSnap 支持的新版 SnowMod A134 固件会导出此快照；旧版 BIOS 仍可参考上方 A134 标志位。' 'Gray'
} elseif ($Snap.Length -lt 56 -or (Get-U32 $Snap 0) -ne 0x314F4D53) {
    Add-Line ("  [警告] SmOcSnap 格式异常 (Len=$($Snap.Length), Magic=0x{0:X8})" -f (Get-U32 $Snap 0)) 'Red'
} else {
    $SnapValid      = $true
    $ver            = Get-U16 $Snap 0x04
    $setupSz        = Get-U16 $Snap 0x08
    $eist           = Get-U8  $Snap 0x0A
    $turboMode      = Get-U8  $Snap 0x0B
    $xeSupport      = Get-U8  $Snap 0x0C
    $ocLock         = Get-U8  $Snap 0x0D
    $ocFeat         = Get-U8  $Snap 0x0E
    $coreMax        = Get-U8  $Snap 0x0F
    $coreVMode      = Get-U8  $Snap 0x10
    $coreVNeg       = Get-U8  $Snap 0x11
    $coreVOvrd      = Get-U16 $Snap 0x12
    $coreVExt       = Get-U16 $Snap 0x14
    $coreVOff       = Get-U16 $Snap 0x16
    $clrMax         = Get-U8  $Snap 0x18
    $clrMin         = Get-U8  $Snap 0x19
    $clrVOff        = Get-U16 $Snap 0x1A
    $clrVNeg        = Get-U8  $Snap 0x1C
    $saVNeg         = Get-U8  $Snap 0x1D
    $saVOff         = Get-U16 $Snap 0x1E
    $svidSup        = Get-U8  $Snap 0x20
    $pwrLock        = Get-U8  $Snap 0x21
    $svidOvrd       = Get-U16 $Snap 0x22
    $pl1En          = Get-U8  $Snap 0x24
    $pl2En          = Get-U8  $Snap 0x25
    $pl1W           = Get-U16 $Snap 0x26
    $pl1Tau         = Get-U16 $Snap 0x28
    $pl2W           = Get-U16 $Snap 0x2A
    $pp0CurEn       = Get-U8  $Snap 0x2C
    $ocBins         = Get-U8  $Snap 0x2D
    $pp0CurLim      = Get-U16 $Snap 0x2E
    $xeRatios       = @()
    $xeStrParts     = @()
    for ($i = 0; $i -lt 8; $i++) {
        $r = Get-U8 $Snap (0x30 + $i)
        $xeRatios += $r
        $xeStrParts += ("{0}C={1}" -f ($i + 1), $r)
    }

    $ocBinsTxt = if ($ocBins -eq 7) { '7 (不锁倍频 XE / 16xx v3)' } else { "$ocBins (锁倍频 CPU)" }
    $ocLockTxt = if ($ocLock -eq 0) { '启用/已锁定! (raw=0, 默认锁定)' } elseif ($ocLock -eq 1) { '禁用/已解锁 (raw=1)' } else { "未知 ($ocLock)" }
    $coreVModeTxt = if ($coreVMode -eq 0) { 'Adaptive 自适应 (0)' } elseif ($coreVMode -eq 1) { 'Override 固定覆盖 (1)' } else { "未知 ($coreVMode)" }
    $curLimAmp = [Math]::Round($pp0CurLim / 8.0, 1)

    Add-Line ("  快照版本     : v$ver | IntelSetup=0x{0:X} | CPU OC_BINS=$ocBinsTxt" -f $setupSz) 'Green'
    Add-Line '  --- CPU P-State 与 XE 倍频限制 ---' 'DarkCyan'
    Add-Line ("  EIST (P-states)      : " + (Fmt-OnOff $eist))
    Add-Line ("  Turbo Mode (睿频)    : " + (Fmt-OnOff $turboMode))
    Add-Line ("  至尊版 XE 支持       : " + (Fmt-OnOff $xeSupport))
    Add-Line ("  超频锁定 (OC Lock)   : $ocLockTxt") $(if ($ocLock -eq 0) { 'Yellow' } else { 'Green' })
    Add-Line ("  XE 1~8 核倍频限制    : " + ($xeStrParts -join ' | '))

    Add-Line '  --- 超频设置 -> 处理器核心 (Core) ---' 'DarkCyan'
    Add-Line ("  超频功能总开关       : " + (Fmt-OnOff $ocFeat)) $(if ($ocFeat -eq 1) { 'Green' } else { 'Red' })
    Add-Line ("  核心最大超频倍频     : $coreMax" + $(if ($coreMax -eq 0) { ' (0=自动/不覆盖)' } else { " (${coreMax}x = $([Math]::Round($coreMax * 0.1, 1)) GHz)" }))
    Add-Line ("  核心电压模式         : $coreVModeTxt")
    Add-Line ("  核心固定电压 Ovrd    : $coreVOvrd mV" + $(if ($coreVOvrd -gt 0) { " (" + ('{0:F3}' -f ($coreVOvrd / 1000.0)) + ' V)' } else { ' (0=未设)' }))
    Add-Line ("  核心额外睿频电压     : $coreVExt mV")
    Add-Line ("  核心电压偏移 Offset  : " + (Fmt-SignMv $coreVOff $coreVNeg))

    Add-Line '  --- Ring / Uncore / SVID ---' 'DarkCyan'
    Add-Line ("  CLR/Ring 倍频        : Max=$clrMax | Min=$clrMin")
    Add-Line ("  CLR 电压偏移         : " + (Fmt-SignMv $clrVOff $clrVNeg))
    Add-Line ("  Uncore/SA 电压偏移   : " + (Fmt-SignMv $saVOff $saVNeg))
    Add-Line ("  SVID 支持 / VCCIN    : SVID=" + (Fmt-OnOff $svidSup) + " | Ovrd=${svidOvrd}mV")

    Add-Line '  --- 功耗墙与电流限制 (RAPL / PP0) ---' 'DarkCyan'
    Add-Line ("  功耗墙锁定 (PL Lock) : " + (Fmt-OnOff $pwrLock))
    $pl1AutoNote = if ($pl1En -eq 1) { '0=默认120%TDP(PL1开启)' } else { '0=默认100%TDP' }
    Add-Line ("  PL1 长时功耗墙       : " + (Fmt-OnOff $pl1En) + " | ${pl1W} W ($pl1AutoNote) | Tau=${pl1Tau}s")
    $pl2AutoNote = if ($pl1En -eq 1) { '0=默认140%TDP(PL1开启)' } else { '0=默认120%TDP' }
    Add-Line ("  PL2 短时功耗墙       : " + (Fmt-OnOff $pl2En) + " | ${pl2W} W ($pl2AutoNote)")
    Add-Line ("  PP0 电流限制         : 开关=" + (Fmt-OnOff $pp0CurEn) + " | 限流 raw=$pp0CurLim (= ${curLimAmp} A; 上限2040=255A, 切勿填2048会卡POST 92)")

    # --- Automated Diagnosis ---
    if ($ocFeat -ne 1) {
        $Issues.Add('【关键】超频功能总开关未开启！需在“超频设置”里改为 [启用]。')
    }
    if ($turboMode -ne 1) {
        $Issues.Add('【关键】Turbo Mode 被关闭，CPU 无法睿频或超倍频。')
    }
    if ($ocBins -eq 7) {
        if ($xeSupport -ne 1) {
            $Issues.Add('【关键】至尊版 XE 支持未开启，各核倍频限制不会生效。')
        }
        if ($ocLock -eq 0) {
            $Issues.Add('【关键】Overclocking Lock (超频锁定) 为 raw=0 (启用/已锁定)！必须改为 [禁用] 否则拉倍频会被锁死。')
        }
        if ($xeRatios[0] -eq 0 -and $xeRatios[5] -eq 0) {
            $Issues.Add('【关键】XE 1~6 核倍频限制全为 0！1650v3 若没改这里，全核最高只能跑默认 38x。')
        } elseif ($xeRatios[5] -gt 0 -and $xeRatios[5] -le 38) {
            $Issues.Add("【注意】XE 6核倍频限制仅设为 $($xeRatios[5])x (<=38x)，满载最高只能到 $($xeRatios[5])x。")
        }
        if ($coreMax -eq 0) {
            $Issues.Add('【注意】核心最大超频倍频 (Core Max OC Ratio) 为 0；建议与 XE 目标倍频同步（例如 42 或 44）。')
        } elseif ($coreMax -le 38) {
            $Issues.Add("【关键】核心最大超频倍频仅设为 ${coreMax}x，会直接把最高倍频卡死在 ${coreMax}x！")
        }
        if ($coreVOvrd -eq 0 -and $coreVExt -eq 0 -and $coreVOff -eq 0) {
            $Issues.Add('【提示】核心电压 (Override/Extra/Offset) 全为 0 (默认电压)，超 4.0GHz+ 通常需适当加压。')
        }
        if (($pl1En -eq 1 -and $pl1W -gt 0 -and $pl1W -lt 180) -or ($pl1W -eq 0)) {
            $Issues.Add("【提示】PL1 功耗墙为 ${pl1W}W (0=自动TDP)，16xx v3 超频满载易撞功耗墙降频，建议设 250~300W。")
        }
        if ($pp0CurEn -eq 0 -or ($pp0CurLim -gt 0 -and $pp0CurLim -le 1080)) {
            $Issues.Add("【提示】PP0 电流限制未放开或仅为 ${curLimAmp}A (raw=$pp0CurLim)，高频满载易撞电流墙降频，建议开启并设 2000（上限 2040 / 255A，切勿填 2048，会溢出卡 POST 92）。")
        }
    }
}

$extraErr=0
Show-PowerSnap ([UefiNvram]::ReadVar('SmPwrSnap',$GuidA134,[ref]$extraErr))
$guidMp='{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}'
Show-MpSnap ([UefiNvram]::ReadVar('SmMpSnap',$guidMp,[ref]$extraErr))
foreach ($prefix in 'SmX10','Dd41','Dd31','F8dv2','J8d3','Js8d3') {
    foreach ($suffix in 'Dig','Log') {
        $mpName=$prefix+$suffix
        $mpData=[UefiNvram]::ReadVar($mpName,$guidMp,[ref]$extraErr)
        if ($mpData) { Add-Line ("  MpAll $mpName 历史 NV 记录，长度=$($mpData.Length)") }
    }
}
# v5.6 PERF
$perf = $perfPre
if ($null -ne $perf) {
    if ($perf.Length -ne 224 -or (Get-U32 $perf 0) -ne 0x31504653 -or (Get-U32 $perf 4) -ne 1) {
        $Issues.Add('SmPerfSnap 大小、签名或版本异常。')
    } else {
        Show-AfState $perf
        $pf = Get-U32 $perf 24
        $pd = Get-U32 $perf 28
        $stage = Get-U32 $perf 20
        $pm = Get-U32 $perf 16
        $label = @('全动态鸡血','游戏增强','高性能','未知')[$pm -band 3]
        if ($pm -band 4) { $label += '+12x' }
        Add-Line ("  v5.6 BSP 启动快照  {0} (raw={1}) CPUID={2:X} 微码={3:X} 标志={4:X} 诊断={5:X}" -f $label,$pm,(Get-U32 $perf 8),(Get-U32 $perf 12),$pf,$pd)
        Add-Line '  以下为启动阶段寄存器，不代表 Windows 游戏实时频率。目标行仅显示请求的项目。'
        for ($i=0; $i -lt 4; $i++) {
            if ($i -eq 3 -and $stage -ne 2) { continue }
            $title = @('原始','目标','写后','ReadyToBoot')[$i]
            $off = 32 + $i*48
            $row = "    $title"
            if ($i -ne 1 -or ($pf -band 1)) {
                foreach ($reg in 0..2) {
                    $row += (' {0}={1:X16}' -f @('1AD','1AE','1AF')[$reg],[BitConverter]::ToUInt64($perf,($off+8*$reg)))
                }
            }
            if ($i -ne 1 -or ($pf -band 2)) {
                $ring = Get-U16 $perf ($off+24)
                $row += (' Ring={0}..{1}x' -f (($ring -shr 8) -band 127),($ring -band 127))
            }
            if ($i -ne 1) {
                $row += (' 610={0:X16} 194={1:X16}' -f [BitConverter]::ToUInt64($perf,($off+32)),[BitConverter]::ToUInt64($perf,($off+40)))
            }
            Add-Line $row
        }
        if ($pf -band 256) {
            $prior601 = Get-U32 $perf 112
            $want601 = Get-U32 $perf 116
            $after601 = Get-U32 $perf 120
            $line601 = ('  PP0 601 原始={0:X8} 目标低13位={1:X4} 处理后={2:X8}' -f $prior601,$want601,$after601)
            if ($prior601 -ge 2147483648) { $line601 += ' 原始已锁，未写入' }
            elseif (($after601 -band 8191) -ne $want601) { $Issues.Add('PP0 电流限制写后与目标不同。') }
            if ($stage -eq 2) {
                $ready601 = Get-U32 $perf 124
                $line601 += (' ReadyToBoot={0:X8}' -f $ready601)
                if (($ready601 -band 8191) -ne ($after601 -band 8191)) { $Issues.Add('PP0 电流限制在启动后段变化。') }
            }
            Add-Line $line601
        }
        if (($pf -band 2) -and $stage -eq 2 -and !($pf -band 40)) {
            Add-Line '  Ring 写后及 ReadyToBoot 均与请求一致，系统运行期需另行采样。'
        }
        if ($pd -band 0x10000) { $Issues.Add('OC_LOCK 已锁，驱动跳过调节。') }
        elseif (!($pf -band 1)) { $Issues.Add('本次未请求统一睿频倍率，检查总开关、微码及 XE 设置。') }

        if ($pf -band 8) { $Issues.Add('Ring 写后回读与请求不同。') }
        if ($stage -ne 2) { $Issues.Add('缺少 ReadyToBoot 快照，不能确认后续状态。') }
        if ($pf -band 512) {
            if ($pf -band 1024) { Add-Line '  EndOfDxe 注册失败，无法定位中间状态。' }
            elseif (!($pf -band 2048)) { Add-Line '  EndOfDxe 未采到，不能推断控制位状态。' }
            else {
                $bit = [int][bool]($pf -band 4096)
                $same = !($pf -band 8192)
                Add-Line "  EndOfDxe 1AF[63]=$bit 倍率字段与目标一致=$same"
            }
        }
        # 旧固件将控制位差计入倍率差。按原始字节区分，保留真正的失配。
        foreach ($i in 2,3) {
            if ($i -eq 3 -and $stage -ne 2) { continue }
            if (!($pf -band (4 -shl (2*($i-2))))) { continue }
            $base=32+48*$i
            $same=$true
            foreach ($j in 0..17) { if ($perf[80+$j] -ne $perf[$base+$j]) { $same=$false } }
            if (!$same -or !(($perf[103] -bxor $perf[$base+23]) -band 128)) {
                $Issues.Add((@('写后','ReadyToBoot')[$i-2] + ' 睿频表与目标不同。'))
            }
        }
        if ($pf -band 32) { $Issues.Add('ReadyToBoot Ring 与目标不同。') }
    }
} else {
    Add-Line '  未提供 v5.6 BSP 快照，仅可检查配置与旧版诊断标志。' 'Gray'
}
# 4. Summary
Add-Line ''
Add-Line '[4/4] 自动排查提示' 'Cyan'
if (-not $SnapValid) {
    Add-Line '  未读到 SmOcSnap 快照（当前 BIOS 可能尚未集成 SmOcSnap）；请先确认 [2/4] 的 A134 标志位。' 'Yellow'
}
if ($Issues.Count -gt 0) {
    foreach ($msg in $Issues) {
        $col = if ($msg -like '【关键】*') { 'Red' } elseif ($msg -like '【注意】*') { 'Yellow' } else { 'Cyan' }
        Add-Line ("  * $msg") $col
    }
} elseif ($SnapValid) {
    Add-Line '  已读取启动配置，未发现上述异常。运行时限频仍需另测。' 'Green'
}
if ($IsV4) {
    Add-Line '  * 【E5 v4 提示】检测到 Broadwell-EP (E5 v4)：E5 v4 无鸡血且甜点版默认关闭 CPU C6 报告，若单核/双核睿频卡在全核上限，请进 BIOS [高级电源管理配置 -> CPU C 状态控制] 将「CPU C6 报告」设为「启用」（封装 C 状态限制保持 C0/C1 即可；若极少数情况不稳或冻屏请改回禁用）。' 'Yellow'
}
Add-Line '=== END ===' 'Cyan'

$OutFile = Join-Path $WorkDir '鸡血超频检测报告.txt'
$ReportText = ($Report -join "`r`n")
try {
    [IO.File]::WriteAllText($OutFile, $ReportText, [Text.UTF8Encoding]::new($false))
    Write-Host ''
    Write-Host ("报告已保存 : $OutFile") -ForegroundColor Green
} catch {
    Write-Host ("保存报告失败: $_") -ForegroundColor Yellow
}
try {
    Set-Clipboard -Value $ReportText
    Write-Host '已自动复制到剪贴板，可直接 Ctrl+V 发回群里。' -ForegroundColor Green
} catch {}

Wait-KeyExit 0
