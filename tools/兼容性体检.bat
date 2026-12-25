@echo off
setlocal
set "FLASH_BAT=%~f0"
title SnowMod Compatibility Check v6.5
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:FLASH_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:FLASH_BAT"
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = (Resolve-Path -LiteralPath (Split-Path -Parent $BatPath)).Path
Set-Location -LiteralPath $WorkDir
try { [Console]::Title = 'SnowMod X99 兼容性体检 v6.5' } catch {}
Clear-Host

function Wait-KeyExit {
    param([int]$Code = 0)
    Write-Host ''
    Write-Host '操作已结束，按空格键或回车键关闭窗口...' -ForegroundColor DarkGray
    try {
        if (-not [Console]::IsInputRedirected) {
            do {
                $k = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
            } while ($k.VirtualKeyCode -notin 13, 32)
        }
    } catch {}
    exit $Code
}


# 只导出明确允许的字段。原始输出、异常、序列号及路径留在本地。
function Get-CompatValue($Value, $Pattern) {
    $s = ([string]$Value).Trim()
    if ($s -match $Pattern) { return $s }
    return $null
}

function Get-CompatPch($Devices) {
    $ids = @(foreach ($d in $Devices) {
        if ($d.Name -match 'LPC|ISA bridge' -or ($d.CompatibleID -join ' ') -match 'CC_0601') {
            if ($d.PNPDeviceID -match '^PCI\\VEN_8086&DEV_([A-F0-9]{4})(?:&SUBSYS_[A-F0-9]{8})?(?:&REV_([A-F0-9]{2}))?(?:\\|$)') {
                [ordered]@{vendor='8086';device=$Matches[1].ToUpperInvariant();revision=Get-CompatValue ([string]$Matches[2]).ToUpperInvariant() '^[A-F0-9]{2}$'}
            }
        }
    })
    if ($ids.Count -eq 1) { return $ids[0] }
    return $null
}

function Get-CompatBoolean($Value) {
    if ($Value -is [bool]) { return $Value }
    return $null
}

function New-CompatReport($Data, $Source, $Stage, $Result, $Code) {
    $cpu = $number = $os = $null
    if ($Data.cpu -match '\b(E5-\d{4}[A-Z]?\s+v[34]|i7-\d{4}[A-Z]{0,2})\b') { $cpu = $Matches[1] }
    if ([string]$Code -match '^\d{1,5}$') { $number = [int]$Code }
    $build = Get-CompatValue $Data.build '^\d{4,6}$'
    if ($build) { $os = if ([int]$build -ge 22000) {'Windows 11'} elseif ([int]$build -ge 10240) {'Windows 10'} else {'Windows'} }
    [ordered]@{
        schema=1;kitVersion='6.5';source=$Source
        board=Get-CompatValue $Data.board '^[A-Za-z0-9_.+-]{2,72}$'
        fid=Get-CompatValue $Data.fid '^[A-Za-z0-9_-]{3,16}$'
        boardModel=Get-CompatValue $Data.model '^(?=.{3,50}$)(?=.*(?:X99|C612|C610|E097))[A-Z0-9 ._()+/-]+$'
        pcb=Get-CompatValue $Data.pcb '^(?:rev\.? *|v)?\d{1,2}(?:\.\d{1,3}){0,2}[A-Z]?$'
        pch=Get-CompatPch $Data.devices
        cpu=$cpu;memory=Get-CompatValue $Data.memory '^DDR[34]$'
        os=$os;osBuild=$build
        bootMode=Get-CompatValue ([string]$Data.boot).ToUpperInvariant() '^(UEFI|LEGACY)$'
        memoryIntegrity=Get-CompatBoolean $Data.integrity
        fptVersion=Get-CompatValue $Data.fpt '^\d{1,2}(\.\d{1,5}){3}$'
        meVersion=Get-CompatValue $Data.me '^\d{1,2}(\.\d{1,5}){3}$'
        spiChip=Get-CompatValue $Data.spi '^(W25|MX25|GD25|EN25|XM25|FM25|N25|S25|P25|XT25)[A-Z0-9-]{2,20}$'
        stage=$Stage;result=$Result;errorCode=$number
    }
}

function Show-CompatReport($Report, $Path) {
    $json = $Report | ConvertTo-Json -Depth 4
    Write-Host ''
    Write-Host '── 兼容性报告 (仅本机保存，未自动上传) ──────────────────────' -ForegroundColor DarkCyan
    Write-Host $json
    try {
        [IO.File]::WriteAllText($Path,$json,(New-Object Text.UTF8Encoding($false)))
        Write-Host "兼容性报告已保存至: $Path" -ForegroundColor Gray
    } catch { Write-Host '本地保存失败，请复制上方 JSON。' -ForegroundColor Yellow }
    Write-Host '分享前请核对内容，不要公开原始日志或备份。' -ForegroundColor DarkGray
    if (![Console]::IsInputRedirected -and [Environment]::GetCommandLineArgs() -notcontains '-NonInteractive') {
        try {
            Set-Clipboard -Value $json -ErrorAction Stop
            Write-Host '已自动复制到剪贴板，可直接 Ctrl+V 粘贴。' -ForegroundColor Green
        } catch {
            Write-Host '自动复制失败，请从上方或本地报告手动复制。' -ForegroundColor Yellow
        }
    }
}

function Get-CompatIntegrity {
    try {
        $g = Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard -ErrorAction Stop
        if ($null -ne $g.SecurityServicesRunning) { return ($g.SecurityServicesRunning -contains 2) }
    } catch {}
    return $null
}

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

