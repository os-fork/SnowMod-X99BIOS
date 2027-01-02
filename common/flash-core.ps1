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
