Write-Host '── [1/3] 本机硬件体检 ────────────────────────────────────────' -ForegroundColor Cyan
$BootMode = 'Unknown'
try {
    $peType = (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control' -Name 'PEFirmwareType' -ErrorAction SilentlyContinue).PEFirmwareType
    if ($peType -eq 2) { $BootMode = 'UEFI' }
    elseif ($peType -eq 1) { $BootMode = 'Legacy' }
} catch {}
if ($BootMode -eq 'Unknown') {
    try {
        $bcd = (& bcdedit /enum '{current}' 2>$null) -join "`n"
        if ($bcd -match 'winload\.efi') { $BootMode = 'UEFI' }
        elseif ($bcd -match 'winload\.exe') { $BootMode = 'Legacy' }
    } catch {}
}

$DiskStyle = 'Unknown'
$DiskInfoStr = 'Unknown'
try {
    $sysDrive = $env:SystemDrive.TrimEnd(':')
    $part = Get-Partition -DriveLetter $sysDrive -ErrorAction Stop
    $disk = Get-Disk -Number $part.DiskNumber -ErrorAction Stop
    $DiskStyle = [string]$disk.PartitionStyle
    $DiskInfoStr = "Disk #$($disk.Number) ($DiskStyle) - $($disk.Model)"
} catch {
    try {
        $ld = Get-CimInstance -Query "ASSOCIATORS OF {Win32_LogicalDisk.DeviceID='$($env:SystemDrive)'} WHERE AssocClass=Win32_LogicalDiskToPartition" -ErrorAction Stop | Select-Object -First 1
        if ($ld) {
            if ($ld.Type -match 'GPT') { $DiskStyle = 'GPT' } else { $DiskStyle = 'MBR' }
            $DiskInfoStr = "Disk #$($ld.DiskIndex) ($DiskStyle)"
        }
    } catch {}
}
$IsUefiGpt = ($BootMode -eq 'UEFI' -and $DiskStyle -eq 'GPT')
$IsLegacyOrMbr = ($BootMode -eq 'Legacy' -or $DiskStyle -eq 'MBR')

$BbManuf = ''; $BbProd = ''; $BbVer = ''; $BiosVer = ''; $BiosDate = ''
try {
    $b = Get-CimInstance Win32_BaseBoard -ErrorAction Stop
    $s = Get-CimInstance Win32_BIOS -ErrorAction Stop
    $BbManuf = [string]$b.Manufacturer; $BbProd = [string]$b.Product; $BbVer = [string]$b.Version
    $BiosVer = [string]$s.SMBIOSBIOSVersion
    if ($s.ReleaseDate) { $BiosDate = $s.ReleaseDate.ToString('yyyy-MM-dd') }
    Write-Host ('  主板型号   : ' + $BbManuf + ' ' + $BbProd + '  Rev. ' + $BbVer) -ForegroundColor White
    Write-Host ('  当前 BIOS  : ' + $BiosVer + '  (' + $(if ($BiosDate) { $BiosDate } else { '未知日期' }) + ')') -ForegroundColor White
} catch {
    Write-Host '  主板型号   : (无法读取 WMI SMBIOS 信息)' -ForegroundColor DarkGray
}

$SocketCount = 0; $CpuSummary = 'Unknown'
try {
    $cpus = @(Get-CimInstance Win32_Processor -ErrorAction Stop)
    $SocketCount = $cpus.Count
    if ($SocketCount -gt 0) { $CpuSummary = "$SocketCount x $($cpus[0].Name.Trim())" }
} catch {}
$MemType = 'Unknown'; $MemSummary = 'Unknown'
try {
    $mems = @(Get-CimInstance Win32_PhysicalMemory -ErrorAction Stop)
    if ($mems.Count -gt 0) {
        $totalGb = [math]::Round((($mems | Measure-Object -Property Capacity -Sum).Sum) / 1GB, 0)
        $types = @($mems | ForEach-Object { if ($_.SMBIOSMemoryType -eq 26) { 'DDR4' } elseif ($_.SMBIOSMemoryType -eq 24) { 'DDR3' } elseif ($_.MemoryType -eq 24) { 'DDR3' } elseif ($_.MemoryType -eq 26) { 'DDR4' } else { '' } } | Where-Object { $_ } | Select-Object -Unique)
        if ($types.Count -eq 1) { $MemType = $types[0] } elseif ($types.Count -gt 1) { $MemType = ($types -join '/') }
        $MemSummary = "$MemType ${totalGb}GB ($($mems.Count) DIMMs)"
    }
} catch {}
Write-Host ('  处理器     : ' + $CpuSummary) -ForegroundColor White
Write-Host ('  内存配置   : ' + $MemSummary) -ForegroundColor White

$GpuNames = @()
try {
    $gpus = @(Get-CimInstance Win32_VideoController -ErrorAction Stop)
    foreach ($g in $gpus) { if ($g.Name) { $GpuNames += $g.Name.Trim() } }
} catch {}
Write-Host ('  显卡设备   : ' + $(if ($GpuNames.Count -gt 0) { $GpuNames -join ' + ' } else { '未识别' })) -ForegroundColor White

$BootColor = if ($IsUefiGpt) { 'Green' } elseif ($IsLegacyOrMbr) { 'Red' } else { 'Yellow' }
Write-Host ('  引导/磁盘  : ' + $BootMode + '  |  ' + $DiskInfoStr) -ForegroundColor $BootColor

$HwIds = @()
try {
    $pnp = @(Get-CimInstance Win32_PnPEntity -Filter "PNPClass='System' OR PNPClass='Net'" -ErrorAction Stop)
    foreach ($dev in $pnp) {
        if ($dev.PNPDeviceID -match '^PCI\\VEN_(8086|10EC)&DEV_([0-9A-F]{4})') {
            $vid = $Matches[1]; $did = $Matches[2]
            if ($dev.Name -notmatch 'Root Port' -and ($did -match '^8D4' -or $dev.Name -match 'LPC|ISA bridge|Realtek|Intel\(R\) Ethernet|2\.5GbE|GBE')) {
                $HwIds += "$($dev.Name) [$vid`:$did]"
            }
        }
    }
} catch {}
if ($HwIds.Count -gt 0) {
    Write-Host ('  芯片组/网卡: ' + (($HwIds | Select-Object -Unique | Select-Object -First 2) -join ' ; ')) -ForegroundColor DarkCyan
}
Write-Host ''

if ($IsLegacyOrMbr) {
    Write-Host '  [!] 引导预警: 当前系统为 ' -NoNewline -ForegroundColor Red
    Write-Host "$BootMode + $DiskStyle" -NoNewline -ForegroundColor Yellow
    Write-Host ' 模式' -ForegroundColor Red
    Write-Host '      若选调优版（默认关闭 CSM），重启后可能找不到系统引导，无 GOP 老显卡会黑屏。' -ForegroundColor Red
    Write-Host '      => 建议优先选择 _DEF 原版默认版（保持 CSM 开启），或先转换 GPT/UEFI 再切调优版。' -ForegroundColor Green
    Write-Host ''
} elseif ($IsUefiGpt) {
    Write-Host '  [通过] 当前为 UEFI + GPT 引导，满足调优版纯 UEFI 与原生 ReBAR 条件（需显卡支持 GOP）。' -ForegroundColor Green
    Write-Host ''
} else {
    Write-Host '  [提示] 未能确认引导模式/分区表；若不确定显卡 GOP 或 GPT 状态，建议先选 _DEF 保底亮机。' -ForegroundColor Yellow
    Write-Host ''
}

# ---------- WMI/SMBIOS & Hardware Cross-Check ----------
$HwRiskLevel = 'OK'
$HwRiskReasons = @()
$CombinedVer = "$BbVer $BiosVer".Trim()
$IsGenericProd = ($BbProd -eq '' -or $BbProd -match 'Default string|To be filled|^INTEL$|^X99$|^X99M$')
if ($BoardPrecheck.SharedFidSiblings.Count -gt 0) {
    Write-Host ('  [共 $FID 提示] 本板 $FID (' + $BoardPrecheck.Fid + ') 与以下主板共用：' + ($BoardPrecheck.SharedFidSiblings -join '、')) -ForegroundColor Yellow
    Write-Host '                 刷写前请务必确认 PCB 丝印型号完全一致，切勿混刷！' -ForegroundColor Yellow
}
if ($BoardPrecheck.DangerProductRegex -and $BbProd -and ($BbProd -match $BoardPrecheck.DangerProductRegex)) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到 SMBIOS 主板型号 '$BbProd' 属于不兼容的同族/共 FID 型号！"
}
if ($BoardPrecheck.DangerVersionRegex -and $CombinedVer -and ($CombinedVer -match $BoardPrecheck.DangerVersionRegex)) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前版本信息 '$CombinedVer' 疑似为不兼容硬件批次（如 V1/V2/V3 与 V6.0 互刷风险）！"
}
if ($BoardPrecheck.DangerBiosDate -and $BiosDate -eq $BoardPrecheck.DangerBiosDate) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前 BIOS 日期 '$BiosDate' 疑似属于不兼容批次固件！"
}
if ($BoardPrecheck.ExpectedMemory -in @('DDR3','DDR4') -and $MemType -in @('DDR3','DDR4') -and $MemType -ne $BoardPrecheck.ExpectedMemory) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前系统内存为 $MemType，但本固件适用 $($BoardPrecheck.ExpectedMemory) 主板！"
}
if ($BoardPrecheck.ExpectedSockets -eq 1 -and $SocketCount -gt 1) {
    $HwRiskLevel = 'HIGH'
    $HwRiskReasons += "检测到当前为 $SocketCount 路多处理器系统，而本固件为单路主板固件！"
}
if ($HwRiskLevel -eq 'OK' -and $BoardPrecheck.ExpectedProductRegex -and -not $IsGenericProd -and ($BbProd -notmatch $BoardPrecheck.ExpectedProductRegex)) {
    $HwRiskLevel = 'WARN'
    $HwRiskReasons += "当前 SMBIOS 型号 '$BbProd' 与目标主板预期不完全一致（若原厂底包或其它魔改固件修改过 DMI 请人工核对 PCB 丝印）。"
}
if ($BoardPrecheck.PcbCheckNote) {
    $noteColor = if ($HwRiskLevel -eq 'HIGH') { 'Red' } else { 'Yellow' }
    Write-Host ('  [PCB 核对] ' + $BoardPrecheck.PcbCheckNote) -ForegroundColor $noteColor
}
if ($HwRiskLevel -eq 'HIGH') {
    Write-Host '  [高危冲突] 硬件交叉检测发现高危不匹配:' -ForegroundColor Red
    foreach ($r in $HwRiskReasons) { Write-Host ('    - ' + $r) -ForegroundColor Red }
} elseif ($HwRiskLevel -eq 'WARN') {
    Write-Host '  [型号核对提示]' -ForegroundColor Yellow
    foreach ($r in $HwRiskReasons) { Write-Host ('    - ' + $r) -ForegroundColor Yellow }
}
Write-Host ''
