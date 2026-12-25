# 独立入口只读取系统公开的硬件信息，无提权、驱动或 FPT 调用。
$ErrorActionPreference='SilentlyContinue'
$b=Get-CimInstance Win32_BaseBoard | Select-Object -First 1
$cpu=Get-CimInstance Win32_Processor | Select-Object -First 1
$ram=Get-CimInstance Win32_PhysicalMemory | Select-Object -First 1
$boot=(Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control').PEFirmwareType
$firmware = 'UNKNOWN'
if ($boot -eq 1) { $firmware='LEGACY' } elseif ($boot -eq 2) { $firmware='UEFI' }
$type = 'UNKNOWN'
if ($ram.SMBIOSMemoryType -eq 24) { $type='DDR3' } elseif ($ram.SMBIOSMemoryType -eq 26) { $type='DDR4' }
$data=@{
    model=$b.Product;pcb=$b.Version;cpu=$cpu.Name
    boot=$firmware
    memory=$type
    devices=@(Get-CimInstance Win32_PnPEntity -Filter "PNPClass='System'")
    build=(Get-CimInstance Win32_OperatingSystem).BuildNumber
    integrity=Get-CompatIntegrity
}
$ErrorActionPreference='Stop'
$report=New-CompatReport $data 'standalone' 'hardware' 'observed' $null
Show-CompatReport $report (Join-Path $WorkDir '兼容性体检报告.json')
if (![Console]::IsInputRedirected -and [Environment]::GetCommandLineArgs() -notcontains '-NonInteractive') {
    Wait-KeyExit 0
}
