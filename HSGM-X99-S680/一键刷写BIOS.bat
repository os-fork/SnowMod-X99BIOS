@echo off
setlocal
set "FLASH_BAT=%~f0"
title SnowMod Flash Kit v6.5
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "Start-Process -FilePath $env:FLASH_BAT -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:FLASH_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:FLASH_BAT"
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = (Resolve-Path -LiteralPath (Split-Path -Parent $BatPath)).Path
Set-Location -LiteralPath $WorkDir
try { [Console]::Title = 'SnowMod X99 BIOS 刷写套件 v6.5' } catch {}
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


function Get-FptCode([string]$Text, [int]$Code) {
    if ($Text -match 'Error\s+201\b|cannot be run on the current platform') { return '201' }
    if ($Text -match 'Error\s+(\d+)\b') { return $Matches[1] }
    if (!$Text.Trim() -or $Code -ne 0 -or $Text -match 'failed|unable to load') { return 'failed' }
    return 'ok'
}

function Select-Tool($Profiles, $Devices) {
    $matched = @($Profiles | Where-Object {
        $ids = $_.pch
        @($Devices | Where-Object { $ids -contains $_ }).Count -gt 0
    })
    if ($matched.Count -gt 1) { throw '多个 FPT 配置匹配，已停止' }
    if ($matched.Count -eq 1) { return $matched[0] }
    if ($Profiles[0].folder -ne '.') { throw '缺少基础工具配置' }
    return $Profiles[0]
}

function Get-Choices($Config, [bool]$Full) {
    $files = @(Get-ChildItem -LiteralPath . -File | Where-Object Extension -in '.bin','.rom')
    foreach ($file in $files) {
        if ($file.Name -match '^BACKUP_.*\.bin$|-BIOS备份\.bin$') { continue }
        if ($file.Name -notin $Config.variants.name) { Write-Host "  [跳过] 未登记文件: $($file.Name)" -ForegroundColor DarkGray }
    }
    foreach ($v in $Config.variants) {
        if ($v.name -notin $files.Name -or $v.name -match 'backup|verify|tmp|dump|diag|temp|recovery|^bak') { continue }
        if ($Full -and $Config.flash.windowsFull -eq $true -and $v.role -in 'full_rom','full_rom_default' -and $v.size -eq 16MB -and $v.name -match '\.rom$') { $v }
        if (!$Full -and $Config.flash.biosOnly -eq $true -and $v.role -in 'bios_8m_primary','bios_8m_default' -and $v.size -eq 8MB -and $v.name -match '_8M\.bin$') { $v }
    }
}

function Test-Image($Path, $Size, $Hash) {
    $file = Get-Item -LiteralPath $Path
    if ($file.Length -ne $Size -or ($file.Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw "文件大小或路径异常 $Path" }
    $actual = (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash
    if (!$actual -or ($Hash -and $Hash -ne $actual)) { throw "SHA256 校验失败: $Path" }
    return $actual
}

function Get-RestoreChoices {
    $uuid = [string](Get-CimInstance Win32_ComputerSystemProduct).UUID
    foreach ($dir in '.', '本机备份', '备份') {
        if (!(Test-Path -LiteralPath $dir -PathType Container)) { continue }
        if ((Get-Item -LiteralPath $dir).Attributes -band [IO.FileAttributes]::ReparsePoint) { continue }
        foreach ($file in Get-ChildItem -LiteralPath $dir -File -Filter '*.bin') {
            $legacy = $file.Name -match '^BACKUP_.+\.bin$'
            if (!$legacy -and $file.Name -notmatch '-BIOS备份\.bin$') { continue }
            $path = Join-Path $dir $file.Name
            try {
                $recorded = Test-Path -LiteralPath "$path.json"
                $expected = $null
                if ($recorded) {
                    $info = Get-Content -LiteralPath "$path.json" -Raw -Encoding UTF8 | ConvertFrom-Json
                    if ($uuid -notmatch '^[\da-f-]{36}$' -or $uuid -match '^[0-]+$|^[f-]+$' -or
                        $info.uuid -ne $uuid -or $info.board -ne $Cfg.id) { throw '主板或 UUID 不匹配' }
                    $expected = [string]$info.sha256
                    if ($expected -notmatch '^[a-f0-9]{64}$') { throw '备份记录缺少有效 SHA256' }
                } elseif (!$legacy) { throw '缺少配套 JSON 记录' }
                $hash = Test-Image $path 8MB $expected
                if (Test-Path -LiteralPath "$path.sha256") {
                    $checksum = (Get-Content -LiteralPath "$path.sha256" -Raw -Encoding ASCII).Trim()
                    if ($checksum -ne $hash) { throw 'SHA256 文件校验失败' }
                }
                # 检查首个固件卷和复位向量，不能据此证明备份来自本机。
                $raw = [IO.File]::ReadAllBytes($file.FullName)
                $length = [BitConverter]::ToUInt64($raw,32)
                $header = [BitConverter]::ToUInt16($raw,48)
                if ([Text.Encoding]::ASCII.GetString($raw,40,4) -ne '_FVH' -or
                    $header -lt 56 -or $header -gt $length -or $length -gt 8MB -or
                    @($raw[-16..-1] -ne 0 -ne 255).Count -eq 0) { throw 'BIOS 区结构异常' }
                [pscustomobject]@{name=$path;size=8MB;sha256=$hash;role='restore'
                    modified=$file.LastWriteTime;unverified=(!$recorded)}
            } catch { Write-Host "  [跳过] $path  $_" -ForegroundColor Yellow }
        }
    }
}

function Read-RestoreChoice {
    $items = @(Get-RestoreChoices | Sort-Object modified -Descending)
    if (!$items.Count) {
        Write-Host '  未找到可恢复的 8 MB BIOS 备份。已检查当前目录、“本机备份”与旧版“备份”目录，返回主菜单。' -ForegroundColor Yellow
        return
    }
    Write-Host '  编号  备份文件 | 大小 | 文件修改时间 | 验证状态'
    for ($i=0; $i -lt $items.Count; $i++) {
        $item = $items[$i]
        $row = "  [$($i+1)] $($item.name) | 8 MB | $($item.modified.ToString('yyyy-MM-dd HH:mm:ss'))"
        if ($item.unverified) { Write-Host "$row | 高风险：旧备份，来源未验证" -ForegroundColor Red }
        else { Write-Host "$row | 板号、UUID 和 SHA256 匹配" -ForegroundColor Green }
    }
    while ($true) {
        $answer = Read-Input '请输入上方备份编号，0 返回主菜单'
        if (!$answer -or $answer -eq '0') { return }
        $number = 0
        if ([int]::TryParse($answer,[ref]$number) -and $number -ge 1 -and $number -le $items.Count) {
            return $items[$number-1]
        }
        Write-Host '  编号无效，请重新选择。' -ForegroundColor Yellow
    }
}

# FPT 的路径回显可能使用本地代码页，仅在显示时用实际传入的路径替换。
function Format-FptDumpLine($Line, [string]$DumpPath) {
    if ($DumpPath -and $Line -is [string] -and $Line -match '^(\s*Writing flash contents to file\s+")[^"]*(".*)$') {
        return $Matches[1] + $DumpPath + $Matches[2]
    }
    return $Line
}

function Get-RunningKernelBlockers {
    try {
        $drivers = @(Get-CimInstance -ClassName Win32_SystemDriver -Filter "State='Running'" -ErrorAction Stop)
    } catch {
        return @()
    }
    $found = New-Object 'System.Collections.Generic.List[string]'
    foreach ($d in $drivers) {
        $name = [string]$d.Name
        if ($name -match '^(?i)(ACE-(?:BOOT|BASE|CORE|SSC|GAME|ADVT)|vgk|vgc|BEDaisy|BEService|EasyAntiCheat|EAC|xhunter1|navagio|Randgrid|npggNT|SGuard)$') {
            $tag = if ($name -match '^(?i)ACE-BOOT$') { "$name (开机常驻反作弊)" } else { "$name (反作弊)" }
            if (-not $found.Contains($tag)) { $found.Add($tag) }
        } elseif ($name -match '^(?i)(HAWK|PawnIO|RwDrv)$') {
            $tag = "$name (底层内核驱动)"
            if (-not $found.Contains($tag)) { $found.Add($tag) }
        }
    }
    return @($found)
}

function Format-Error284Hint($SecureBoot, $Blocklist, $MemoryIntegrity, $ActiveDrivers = @(), $ServiceErr = $null) {
    $sbText = if ($SecureBoot -eq $true) { '已开启 [需进 BIOS 关闭]' } elseif ($SecureBoot -eq $false) { '已关闭' } else { '未知 (非 UEFI 或不可读)' }
    $blText = if ($null -eq $Blocklist) { '未配置 (Win10/11 默认可能启用)' } elseif ([int]$Blocklist -eq 1) { '已开启 [需关闭并重启]' } elseif ([int]$Blocklist -eq 0) { '已关闭' } else { "未知 ($Blocklist)" }
    $hvciText = if ($MemoryIntegrity -eq $true -or ($null -ne $MemoryIntegrity -and "$MemoryIntegrity" -eq '1')) { '已开启 [需关闭并重启]' } elseif ($MemoryIntegrity -eq $false -or ($null -ne $MemoryIntegrity -and "$MemoryIntegrity" -eq '0')) { '已关闭' } else { '未知' }
    $drvList = @($ActiveDrivers | Where-Object { -not [string]::IsNullOrWhiteSpace([string]$_) })
    $drvText = if ($drvList.Count -gt 0) { "检测到运行中 -> $($drvList -join ', ')" } else { '未检测到常见反作弊或冲突驱动' }
    $lines = @(
        "    - Secure Boot (安全启动) : $sbText",
        "    - 易受攻击驱动阻止列表   : $blText",
        "    - 内核隔离 (内存完整性)  : $hvciText",
        "    - 冲突/反作弊驱动        : $drvText"
    )
    if ($null -ne $ServiceErr -and "$ServiceErr" -match '^\d+$') {
        $errNote = if ([int]$ServiceErr -eq 31) { 'ERROR_GEN_FAILURE，常见于反作弊/第三方内核驱动拦截或服务残留' } else { '驱动服务启动返回错误' }
        $lines += "    - 驱动服务错误码         : err $ServiceErr ($errNote)"
    }
    $lines += @(
        '  排查步骤:',
        '    1. 若安全启动已开启：进 BIOS 暂时关闭 Secure Boot；',
        '    2. 若驱动阻止列表已开启/未配置，或精简系统「安全中心」空白：',
        '       以管理员 PowerShell 执行: reg add "HKLM\SYSTEM\CurrentControlSet\Control\CI\Config" /v VulnerableDriverBlocklistEnable /t REG_DWORD /d 0 /f',
        '       执行后重启电脑再运行本脚本（刷完可改回 1）；',
        '    3. 临时退出 360 / 火绒 / Defender / FanControl / 游戏反作弊（Vanguard、ACE 等），右键以管理员身份运行；'
    )
    if ($drvList -match 'ACE-BOOT') {
        $lines += '       检测到 ACE-BOOT 开机常驻，仅退游戏无效；可暂时禁用并重启（刷完改回 start= system）:'
        $lines += '       sc.exe config ACE-BOOT start= disabled'
    }
    $lines += '    4. 备用方案：使用套件内 FreeDOS 脚本（X_DOS*.bat，免 Windows 驱动），或手动用 Aptio V 版 AFUWINx64（v5.x）刷写 *_8M.bin（刷后断电清 CMOS）。'
    return $lines
}

function Show-Error284Hint([Nullable[int]]$ServiceErr = $null) {
    $sb = try { Confirm-SecureBootUEFI } catch { $null }
    $bl = try { (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\CI\Config' -Name 'VulnerableDriverBlocklistEnable' -ErrorAction Stop).VulnerableDriverBlocklistEnable } catch { $null }
    $hvci = try { if (Get-Command Get-CompatIntegrity -ErrorAction SilentlyContinue) { Get-CompatIntegrity } else { $null } } catch { $null }
    $drivers = try { Get-RunningKernelBlockers } catch { @() }
    Write-Host '  [Error 284 诊断] 未开始刷写，主板 BIOS 没有任何改动（FPT 底层 PCI 驱动 pmxdrv.sys 加载被拦截）：' -ForegroundColor Yellow
    foreach ($line in (Format-Error284Hint $sb $bl $hvci $drivers $ServiceErr)) {
        $color = if ($line -like '*reg add*' -or $line -like '*sc.exe config*') { 'Cyan' } elseif ($line -like '*检测到运行中*') { 'Red' } else { 'Yellow' }
        Write-Host $line -ForegroundColor $color
    }
}

function Invoke-FlashTool([string[]]$Options, [switch]$Allow26, [switch]$Quiet, [switch]$PostWrite) {
    if ($profile -and $profile.folder -ne '.') {
        $Options = @($Options | ForEach-Object { if ($_ -like '-*') { $_ } else { "..\..\$_" } })
    }
    Push-Location -LiteralPath $ToolDir
    try {
        $out = & $Exe @Options 2>&1
        $rc = $LASTEXITCODE
    } finally { Pop-Location }
    $text = $out -join [Environment]::NewLine
    if ($Quiet) {
        if (Test-Path -LiteralPath '日志') {
            try { [IO.File]::WriteAllText((Join-Path $WorkDir "日志\$Run-闪存探测.log"), $text, [Text.Encoding]::UTF8) } catch {}
        }
    } else {
        if ($Options[0] -eq '-d') {
            $out | ForEach-Object { Format-FptDumpLine $_ $Options[1] } | Out-Host
        } else {
            $out | Out-Host
        }
    }
    if ($Options[0] -eq '-i') {
        if ($text -match '(?i)\b(?:ME|SPS|FW)\s+(?:Firmware\s+)?Version\s*[:=]\s*(\d+(?:\.\d+){3})') { $script:CompatMe=$Matches[1] }
        if ($text -match '(?i)\b((?:W25|MX25|GD25|EN25|XM25|FM25|N25|S25|P25|XT25)[A-Z0-9-]{2,20})\b') { $script:CompatSpi=$Matches[1] }
        if ($text -match '(?i)Size:\s*(\d+)\s*KB') { $script:ProbeChipSize="$([math]::Round([int]$Matches[1] / 1024, 0)) MB" }
        if ($text -match '(?i)BIOS\s*-\s*Base:\s*(0x[0-9A-Fa-f]+),\s*Limit:\s*(0x[0-9A-Fa-f]+)') { $script:ProbeBiosRange="$($Matches[1])-$($Matches[2])" }
    }
    $code = Get-FptCode ($out -join [Environment]::NewLine) $rc
    if ($code -match '^\d+$' -and !($Allow26 -and $code -eq '26')) { $script:CompatCode=$code }
    switch ($code) {
        'ok' { return $true }
        '201' { throw 'Error 201: 当前平台无法运行此 FPT。请核对 PCH 与工具版本，停止重试。' }
        '26' { if ($Allow26) { return $false }; throw 'Error 26: 区域读取权限不足' }
        '280' { throw 'Error 280: 检测到写保护，已停止' }
        '284' {
            if ($PostWrite) {
                throw 'Error 284: BIOS 已写入，但 FPT 驱动加载失败，未完成回读校验。切勿重启或断电！请保留备份和日志，重新回读并与目标镜像核对 SHA256。无法确认时，请联系维修人员用 SPI 编程器恢复原机整片备份。'
            }
            $svcErr = if ($text -match '(?i)Failed to start loaded service err:\s*(\d+)') { [int]$Matches[1] } else { $null }
            Show-Error284Hint $svcErr
            throw 'Error 284: FPT 驱动加载失败 (PCI access for Windows)，未开始刷写。'
        }
        default { throw "FPT 返回错误码 $code (exit $rc)" }
    }
}

function Confirm-BoardId($Path, [string]$Label, [switch]$HighRisk, [switch]$AllowCompatible) {
    if ([string]::IsNullOrWhiteSpace($Cfg.fid)) { throw '套件缺少 FID，停止刷写' }
    $bytes = [IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $Path).Path)
    $data = [Text.Encoding]::GetEncoding(28591).GetString($bytes)
    $expectedFids = @([string]$Cfg.fid)
    if ($AllowCompatible -and $Cfg.PSObject.Properties['compatibleFids'] -and $Cfg.compatibleFids) {
        foreach ($cf in @($Cfg.compatibleFids)) {
            if (![string]::IsNullOrWhiteSpace([string]$cf)) { $expectedFids += [string]$cf }
        }
    }
    foreach ($fid in $expectedFids) {
        if ($data.Contains($fid)) { return }
    }
    # 避免把全 00 或全 FF 的无效回读当作旧版固件。
    if ($data.Trim([char[]]@(0,255)).Length -eq 0) {
        throw "${Label}内容为空，停止刷写"
    }
    $fidDesc = $expectedFids -join ' / '
    if ($HighRisk) {
        Write-Host "  [高风险] ${Label}中未找到登记 FID ${fidDesc}。请核对主板型号、PCB 版本和固件来源，误刷可能导致无法启动。无法确认请按回车取消。" -ForegroundColor Red
        return
    }
    Write-Host "  [提醒] ${Label}中未找到套件 FID ${fidDesc}。同一硬件版本的新旧 BIOS 可能使用不同 FID。" -ForegroundColor Yellow
    Write-Host '  请核对主板型号、PCB 版本和批次，无法确认时请取消。' -ForegroundColor Yellow
}

function Get-SpiPrefix($Path) {
    $bytes = [IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $Path).Path)
    if ($bytes.Length -ne 16MB -or [BitConverter]::ToUInt32($bytes,16) -ne 0x0ff0a55a) { throw '无效 IFD' }
    $offset = [int]$bytes[22] * 16
    if ($offset -lt 32 -or $offset + 20 -gt 4096 -or [BitConverter]::ToUInt32($bytes,($offset+4)) -ne 0x0fff0800) { throw '非标准 BIOS 区，已拒绝' }
    $sha = [Security.Cryptography.SHA256]::Create()
    try { return [BitConverter]::ToString($sha.ComputeHash($bytes,0,8MB)).Replace('-','') }
    finally { $sha.Dispose() }
}

function Expand-BiosImage($Rom, $Config) {
    $null = Test-Image $Rom.name 16MB $Rom.sha256
    if ($Config.flash.programmerOnly -ne $false -or $Config.flash.biosOnly -ne $true) { throw '禁止提取' }
    if (!$Rom.prefixSha256 -or (Get-SpiPrefix $Rom.name) -ne $Rom.prefixSha256) { throw 'IFD/ME 校验失败' }
    $pair = @($Config.variants | Where-Object { $_.name -eq $Rom.biosName -and $_.role -in 'bios_8m_primary','bios_8m_default' })
    if ($pair.Count -ne 1 -or $pair[0].sha256 -notmatch '^[a-f0-9]{64}$') { throw '缺少配套 BIOS 校验值' }
    $path = "日志\$Run-提取BIOS.bin"
    $raw = [IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $Rom.name).Path)
    $out = [IO.File]::Open((Join-Path $pwd $path),'CreateNew','Write','None')
    try { $out.Write($raw,8MB,8MB) } finally { $out.Dispose() }
    $null = Test-Image $path 8MB $pair[0].sha256
    return [pscustomobject]@{name=$path;size=8MB;role=$pair[0].role;sha256=$pair[0].sha256}
}

function Save-Original([bool]$Full) {
    $script:CompatStage='backup'
    $base = "本机备份\$Run"
    $whole = "$base-完整SPI备份.bin"
    $bios = "$base-BIOS备份.bin"
    $canReadFull = @($Cfg.variants | Where-Object { $_.role -in 'full_rom','full_rom_default' }).Count -gt 0
    if ($Full -and !$canReadFull) { throw '该板无整片布局登记' }
    $ok = $false
    if ($canReadFull) { $ok = Invoke-FlashTool @('-d',$whole) -Allow26:(!$Full) }
    if ($ok) {
        $hash = Test-Image $whole 16MB
        Set-Content "$whole.sha256" $hash -Encoding ASCII
    }
    if ($Full) { return $whole }
    $null = Invoke-FlashTool @('-d',$bios,'-bios')
    $hash = Test-Image $bios 8MB
    Set-Content "$bios.sha256" $hash -Encoding ASCII
    $uuid = [string](Get-CimInstance Win32_ComputerSystemProduct).UUID
    if ($uuid -match '^[\da-f-]{36}$' -and $uuid -notmatch '^[0-]+$|^[f-]+$') {
        @{board=$Cfg.id; uuid=$uuid; sha256=$hash} | ConvertTo-Json | Set-Content "$bios.json" -Encoding UTF8
    }
    return $bios
}

function Invoke-VerifiedWrite($Image, [bool]$Full) {
    $region = @('-bios')
    if ($Full) { $region = @() }
    if ($Full -and ($Cfg.flash.windowsFull -ne $true -or $Cfg.flash.programmerOnly -ne $false -or !$Image.prefixSha256)) { throw '未授权整片写入' }
    if ($Image.sha256 -notmatch '^[a-f0-9]{64}$') { throw '缺少 SHA256' }
    $null = Test-Image $Image.name $Image.size $Image.sha256
    Write-Host '[2/4] 正在备份当前 BIOS...' -ForegroundColor Cyan
    $saved = Save-Original $Full
    $script:CompatStage='precheck'
    Write-Host "  本机备份已保存: $(Join-Path $pwd $saved)" -ForegroundColor Gray
    Write-Host '  提示：请妥善保存“本机备份”目录（本机专属救砖备份，切勿与仓库“原厂底包”混淆）。' -ForegroundColor DarkGray
    if ($Full) {
        Confirm-BoardId $saved '本机整片备份' -HighRisk -AllowCompatible
        Confirm-BoardId $Image.name '待刷整片镜像' -HighRisk
    } else {
        Confirm-BoardId $saved '当前 BIOS 备份' -AllowCompatible
        if ($Image.role -eq 'restore') { Confirm-BoardId $Image.name '待恢复的本机备份' -AllowCompatible }
        else { Confirm-BoardId $Image.name '待刷 BIOS 镜像' -HighRisk }
    }
    if ($Image.role -eq 'restore' -and $Image.unverified) {
        Write-Host '  [高风险] 旧备份没有本机身份记录。请确认来自这块主板，来源不明请按回车取消。' -ForegroundColor Red
    }
    if ((Read-Input "请核对 PCB 丝印 ($($Cfg.id)) 并确保供电稳定，刷写中禁止断电。输入 Y 或 YES 开始写入") -notin 'Y','YES') { throw '已取消' }
    $verify = "日志\$Run-回读校验.bin"
    $lock = [IO.File]::Open((Resolve-Path -LiteralPath $Image.name).Path,'Open','Read','Read')
    try {
        $null = Test-Image $Image.name $Image.size $Image.sha256
        if ($Full -and ((Get-SpiPrefix $saved) -ne $Image.prefixSha256 -or (Get-SpiPrefix $Image.name) -ne $Image.prefixSha256)) {
            throw '目标与本机非 BIOS 区不一致，已拒绝整片写入'
        }
        Write-Host '[3/4] 正在写入目标固件（切勿断电或重启）...' -ForegroundColor Yellow
        $script:CompatStage='write'
        $script:Writing = $true
        $null = Invoke-FlashTool (@('-f',$Image.name) + $region)
        $script:CompatStage='verify'
        Write-Host '[4/4] 正在回读校验...' -ForegroundColor Cyan
        $null = Invoke-FlashTool (@('-d',$verify) + $region) -PostWrite
        $null = Test-Image $verify $Image.size $Image.sha256
        $script:Writing = $false
        Write-Host '[通过] 回读校验与目标 SHA256 完全一致！' -ForegroundColor Green
    } finally { $lock.Dispose() }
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

$ErrorActionPreference = 'Stop'
function Read-Input([string]$Prompt) {
    $raw = Read-Host $Prompt
    if ($null -eq $raw) { return '' }
    $s = ([string]$raw).Replace([char]0x3000, ' ').Trim()
    $sb = New-Object Text.StringBuilder
    foreach ($ch in $s.ToCharArray()) {
        $code = [int]$ch
        if ($code -ge 0xFF01 -and $code -le 0xFF5E) { [void]$sb.Append([char]($code - 0xFEE0)) }
        else { [void]$sb.Append($ch) }
    }
    return $sb.ToString()
}
$Run = (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + [guid]::NewGuid().ToString('N').Substring(0,8)
$script:Writing = $false
$script:UserCancelled = $false
$ExitCode = 1
$script:CompatStage='precheck'
$script:CompatCode=$script:CompatMe=$script:CompatSpi=$null
$CompatVersion=$null
try {
    foreach ($dir in '本机备份','日志') { $null = New-Item -ItemType Directory -Path $dir -Force }
    Import-Module "$PSHOME\Modules\Microsoft.PowerShell.Utility\Microsoft.PowerShell.Utility.psd1" -ErrorAction Stop
    $null = Start-Transcript -LiteralPath "日志\$Run-运行日志.log"
    $Cfg = Get-Content board.json -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($Cfg.flash.programmerOnly -ne $false -or $Cfg.flash.biosOnly -ne $true -or !$Cfg.id) { throw '禁止 Windows 刷写' }
    Write-Host '================================================================' -ForegroundColor Cyan
    Write-Host '  SnowMod X99 BIOS 刷写套件 v6.5' -ForegroundColor White
    $fidBanner = [string]$Cfg.fid
    if ($Cfg.PSObject.Properties['compatibleFids'] -and @($Cfg.compatibleFids).Count -gt 0) {
        $fidBanner += ' (兼容: ' + (@($Cfg.compatibleFids) -join ', ') + ')'
    }
    Write-Host "  目标主板 : $($Cfg.id)    FID : $fidBanner" -ForegroundColor Cyan
    Write-Host '================================================================' -ForegroundColor Cyan
    Write-Host '  [风险与免责声明] 刷写 BIOS 存在变砖风险（刷错固件或中途断电需编程器救砖）。' -ForegroundColor Red
    Write-Host '  本工具按“现状”免费提供，请务必核对 PCB 丝印一致，继续操作即视为自行承担风险。' -ForegroundColor Red
    Write-Host ''
    $BoardPrecheck = $Cfg
    $BoardPrecheck | Add-Member -NotePropertyName ExpectedSockets -NotePropertyValue $Cfg.sockets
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
    $HwRiskReasons += "检测到当前版本信息 '$CombinedVer' 疑似为不兼容硬件批次！"
}
# 兼容单个日期和多个不兼容批次的日期列表。
if ($BiosDate -and $BiosDate -in $BoardPrecheck.DangerBiosDate) {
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


    $devices = @($pnp | ForEach-Object { if ($_.Name -match 'LPC|ISA bridge' -and $_.PNPDeviceID -match '^PCI\\VEN_8086&DEV_([0-9A-F]{4})') { $Matches[1] } })
    $profile = Select-Tool $Cfg.tools $devices
    if ($profile.folder -notmatch '^(\.|tools/[\w-]+)$') { throw '无效的 FPT 目录' }
    $ToolDir = (Resolve-Path -LiteralPath $profile.folder).Path
    foreach ($file in 'fptw64.exe','fparts.txt','idrvdll32e.dll','pmxdll32e.dll') {
        $expected = $profile.hashes.$file
        if (!$expected -or (Get-FileHash -LiteralPath (Join-Path $ToolDir $file)).Hash -ne $expected) { throw "工具校验失败: $file" }
    }
    $Exe = Join-Path $ToolDir 'fptw64.exe'
    Write-Host '── [2/3] SPI 闪存探测 ────────────────────────────────────────' -ForegroundColor Cyan
    $CompatVersion=(Get-Item $Exe).VersionInfo.FileVersion
    $pchStr = if ($devices.Count -gt 0) { $devices -join ', ' } else { '未识别' }
    Write-Host "  FPT 工具 : $CompatVersion  |  PCH: $pchStr" -ForegroundColor Gray
    $script:CompatStage='probe'
    $script:ProbeChipSize=$script:ProbeBiosRange=$null
    $null = Invoke-FlashTool @('-i') -Quiet
    $chipDesc = if ($script:CompatSpi) {
        if ($script:ProbeChipSize) { "$($script:CompatSpi) ($($script:ProbeChipSize))" } else { $script:CompatSpi }
    } else { '已识别' }
    $biosDesc = if ($script:ProbeBiosRange) { "  |  BIOS 区: $($script:ProbeBiosRange)" } else { '' }
    Write-Host "  闪存芯片 : $chipDesc$biosDesc" -ForegroundColor White
    Write-Host '  探测状态 : [通过] SPI 闪存通信正常（原始详情已记入日志）' -ForegroundColor Green
    Write-Host ''
    $script:CompatStage='menu'
    $Full = $false
    Write-Host '── [3/3] 请选择操作 ──────────────────────────────────────────' -ForegroundColor Cyan
    $choices = @(Get-Choices $Cfg $false)
    Write-Host '  兼容默认版保留 SnowMod 魔改功能；不确定显卡/引导兼容性时优先选它。' -ForegroundColor Yellow
    function Show-Menu {
        for ($i=0; $i -lt $choices.Count; $i++) {
            $v = $choices[$i]
            $isDef = ($v.role -match '_default$')
            $label = if ($isDef) { '兼容默认版 (DEF)' } else { '甜点调优版' }
            if ($Cfg.id -eq 'Huananzhi-X99-T8-V7.0') {
                if ($v.name -like 'T8V70EN*') { $label += ' · 纯英文界面' }
                elseif ($v.name -like 'T8V70ZH*') { $label += ' · 中英对照' }
            } elseif ($Cfg.id -eq 'HSGM-X99-PF7') {
                if ($v.name -like 'PF7ZH_NATIVE*') { $label += ' · 原生 ReBAR' }
                elseif ($v.name -like 'PF7ZH*') { $label += ' · ReBarDxe' }
            }
            if ($v.biosName -and !$Full) { $label += ' (提取 8 MB BIOS)' }
            $rec = ''
            if (!$Full -and $isDef -and $IsLegacyOrMbr) { $rec = ' [推荐]' }
            elseif (!$Full -and !$isDef -and $IsUefiGpt) { $rec = ' [确认显卡 GOP/ReBAR 兼容后可选]' }
            Write-Host ("  [{0}] {1}  {2,-24}  {3,2} MB" -f ($i+1), $label, $v.name, ($v.size / 1MB)) -NoNewline -ForegroundColor White
            if ($rec) { Write-Host $rec -ForegroundColor Green } else { Write-Host '' }
        }
    }
    $roms = @($Cfg.variants | Where-Object { $_.biosName -and $_.name -match '^[a-z0-9][\w.-]*\.ROM$' -and (Test-Path -LiteralPath $_.name -PathType Leaf) })
    $choices += @($roms | Where-Object { $_.biosName -notin $choices.name })
    while ($true) {
        Show-Menu
        $advanced = @($Cfg.variants | Where-Object biosName).Count -gt 0
        if ($HwRiskLevel -in 'HIGH','WARN') {
            Write-Host '  [安全锁定] 检测到主板不匹配，仅允许 [B] 备份 / [I] 查看信息 / [R] 恢复备份 / [0] 退出，禁止写入新固件。' -ForegroundColor Red
        }
        Write-Host '----------------------------------------------------------------' -ForegroundColor DarkGray
        Write-Host '  [B] 仅备份当前 BIOS    [I] 仅查看信息    [R] 恢复 BIOS 备份（含旧版）' -ForegroundColor White
        if ($advanced) {
            Write-Host '  [A] 高级操作 (16 MB SPI)                 [0] 退出' -ForegroundColor DarkYellow
        } else {
            Write-Host '  [0] 退出' -ForegroundColor Gray
        }
        Write-Host ''
        $choice = Read-Input '请输入选项并回车'
        if (!$choice) { continue }
        if ($choice -ne 'R') { break }
        $backup = Read-RestoreChoice
        if (!$backup) { continue }
        $choices = @($backup)
        $choice = '1'
        break
    }
    if ($choice -eq 'B') { Write-Host (Save-Original $false); $ExitCode=0; return }
    if ($choice -eq '0') { $script:UserCancelled=$true; $ExitCode=0; return }
    if ($choice -eq 'I') { $ExitCode=0; return }
    if ($choice -eq 'A' -and $advanced) {
        Write-Host '  [B] 仅备份完整 16 MB SPI    [E] 从 ROM 提取并仅写 BIOS    [0] 退出' -ForegroundColor White
        $canFull = $Cfg.flash.windowsFull -eq $true -and !$IsGenericProd -and $BbProd -match $Cfg.expectedProductRegex
        if ($canFull) { Write-Host '  [F] 整片写入（要求本机非 BIOS 区完全一致）' -ForegroundColor DarkYellow }
        else { Write-Host '  (提示: 此板型或当前识别结果未开放整片写入)' -ForegroundColor DarkGray }
        $mode = Read-Input '请选择高级操作'
        if ($mode -eq '0') { $script:UserCancelled=$true; $ExitCode=0; return }
        if ($mode -eq 'B') { Write-Host (Save-Original $true); $ExitCode=0; return }
        if ($mode -in 'E','F' -and $HwRiskLevel -in 'HIGH','WARN') { throw '主板不匹配，停止写入' }
        if ($mode -eq 'F' -and $canFull) {
            $Full = $true
            $choices = @(Get-Choices $Cfg $true)
            if ((Read-Input '整片写入风险高，输入 FULL 确认') -cne 'FULL') { throw '已取消' }
        } elseif ($mode -eq 'E') { $choices = $roms }
        else { throw '选择无效' }
        if (!$choices.Count) { throw '无可用完整 ROM' }
        Show-Menu
        $choice = Read-Input '请输入 ROM 编号'
    }
    if ($choice -notmatch '^[1-9]\d*$' -or [int]$choice -gt $choices.Count) { throw '选择无效' }
    $target = $choices[([int]$choice-1)]
    if ($HwRiskLevel -in 'HIGH','WARN' -and $target.role -ne 'restore') { throw '主板不匹配，停止写入' }
    if (!$Full -and $target.biosName) {
        $script:CompatStage='precheck'
        Write-Host "  仅提取 BIOS: $($target.name) -> $($target.biosName)" -ForegroundColor Cyan
        $target = Expand-BiosImage $target $Cfg
    }
    Write-Host ''
    Write-Host "  已选固件 : $($Cfg.id)  |  $($target.name)" -ForegroundColor White
    Write-Host "  SHA256   : $($target.sha256)" -ForegroundColor Gray
    $script:CompatStage='menu'
    if (!$IsUefiGpt -and $target.role -ne 'restore' -and $target.role -notmatch '_default$') {
        if ((Read-Input 'CSM 关闭可能导致无法引导，输入 GOP 确认风险') -cne 'GOP') { throw '已取消' }
    }
    $script:CompatStage='precheck'
    Invoke-VerifiedWrite $target $Full
    $ExitCode = 0
} catch {
    Write-Host $_ -ForegroundColor Red
    if ($script:Writing) { Write-Host '严重警告：写入或回读失败，切勿重启！(DO NOT REBOOT)' -ForegroundColor Red }
} finally {
    Stop-Transcript -ErrorAction SilentlyContinue | Out-Null
    try {
        if (!$script:UserCancelled -and ($script:CompatStage -ne 'menu' -or $ExitCode -eq 0)) {
            $stage = if ($script:CompatStage -eq 'menu') { 'probe' } else { $script:CompatStage }
            $result = if ($ExitCode -eq 0) { 'success' } else { 'failed' }
            $facts=@{
                board=$Cfg.id;fid=$Cfg.fid;model=$BbProd;pcb=$BbVer
                cpu=$CpuSummary;memory=$MemType;boot=$BootMode;devices=$pnp
                build=(Get-CimInstance Win32_OperatingSystem -ErrorAction SilentlyContinue).BuildNumber
                integrity=Get-CompatIntegrity;fpt=$CompatVersion;me=$script:CompatMe;spi=$script:CompatSpi
            }
            $report=New-CompatReport $facts 'windows' $stage $result $script:CompatCode
            Show-CompatReport $report (Join-Path $WorkDir "日志\$Run-兼容性报告.json")
        }
    } catch { Write-Host '报告生成失败，不影响原操作结果。' }
    Wait-KeyExit $ExitCode
}

