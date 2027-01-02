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
    # HARDWARE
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
            $label = if ($isDef) { '兼容默认版 (DEF)' } else { '甜点预设版' }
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
