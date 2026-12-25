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

function Invoke-FlashTool([string[]]$Options, [switch]$Allow26, [switch]$Quiet) {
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
        $out | Out-Host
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
        default { throw "FPT 返回错误码 $code (exit $rc)" }
    }
}

function Confirm-BoardId($Path) {
    $data = [Text.Encoding]::ASCII.GetString([IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $Path).Path))
    if (!$Cfg.fid -or !$data.Contains([string]$Cfg.fid)) { throw "未找到目标 FID $($Cfg.fid)，停止刷写" }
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
    $base = "备份\$Run"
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
    Write-Host "  备份已保存: $saved" -ForegroundColor Gray
    Confirm-BoardId $saved
    Confirm-BoardId $Image.name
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
        $null = Invoke-FlashTool (@('-d',$verify) + $region)
        $null = Test-Image $verify $Image.size $Image.sha256
        $script:Writing = $false
        Write-Host '[通过] 回读校验与目标 SHA256 完全一致！' -ForegroundColor Green
    } finally { $lock.Dispose() }
}
