@echo off
setlocal
set "FLASH_BAT=%~f0"
title SnowMod X99 Microcode Toggle
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "try { Start-Process -FilePath $env:FLASH_BAT -Verb RunAs -ErrorAction Stop } catch { Write-Host ('[ERROR] Admin elevation failed or canceled: ' + $_.Exception.Message) -ForegroundColor Red; pause; exit 1 }"
    exit /b %errorlevel%
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:FLASH_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:FLASH_BAT"
if errorlevel 1 pause
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = Split-Path -Parent $BatPath
Set-Location -LiteralPath $WorkDir
try { [Console]::Title = 'SnowMod X99 微码开关工具' } catch {}
Clear-Host

function Read-Input {
    param([string]$Prompt)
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

function Test-MicrosoftSignedFile {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return $false }
    try {
        $sig = Get-AuthenticodeSignature -LiteralPath $Path -ErrorAction Stop
        if ($sig.Status -ne 'Valid') { return $false }
        $subj = if ($null -ne $sig.SignerCertificate) { [string]$sig.SignerCertificate.Subject } else { '' }
        return ($subj -match 'Microsoft')
    } catch {
        return $false
    }
}

function Test-ValidIntelMicrocodeBackup {
    param([string]$Path, [string]$AmdHash)
    if (-not (Test-Path -LiteralPath $Path)) { return $false }
    try {
        $h = (Get-FileHash -LiteralPath $Path -Algorithm SHA256 -ErrorAction Stop).Hash
        if ($h -eq $AmdHash) { return $false }
    } catch {
        return $false
    }
    return (Test-MicrosoftSignedFile -Path $Path)
}

function Restore-SystemDllAcl {
    param([string]$Path)
    $ok = $true
    & icacls.exe $Path /setowner 'NT SERVICE\TrustedInstaller' 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ("[警告] 还原 TrustedInstaller 所有权失败 (exit=$LASTEXITCODE): $Path") -ForegroundColor Yellow
        $ok = $false
    }
    & icacls.exe $Path /grant:r 'NT SERVICE\TrustedInstaller:F' '*S-1-5-18:RX' '*S-1-5-32-544:RX' '*S-1-5-32-545:RX' 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ("[警告] 还原系统权限失败 (exit=$LASTEXITCODE): $Path") -ForegroundColor Yellow
        $ok = $false
    }
    return $ok
}

$Sys32    = Join-Path $env:SystemRoot 'System32'
$IntelDll = Join-Path $Sys32 'mcupdate_GenuineIntel.dll'
$AmdDll   = Join-Path $Sys32 'mcupdate_AuthenticAMD.dll'
$SysBak   = Join-Path $Sys32 'mcupdate_GenuineIntel.dll.intel_orig'
$BakDir   = Join-Path $WorkDir '备份'
$KitBak   = Join-Path $BakDir 'mcupdate_GenuineIntel.dll.intel_orig'
$OldBak   = Join-Path (Join-Path $WorkDir 'bak') 'mcupdate_GenuineIntel.dll.intel_orig'

$Sep = '================================================================'
Write-Host $Sep -ForegroundColor Cyan
Write-Host '  SnowMod X99 Windows 10/11 微码安全旁路开关' -ForegroundColor White
Write-Host '  原理：使用微软签名 mcupdate_AuthenticAMD.dll 原位替换' -ForegroundColor DarkCyan
Write-Host $Sep -ForegroundColor Cyan
Write-Host ''

if (-not (Test-Path -LiteralPath $IntelDll)) {
    Write-Host ('[错误] 未找到 "' + $IntelDll + '"！') -ForegroundColor Red
    Write-Host '请勿重启，直到恢复有效的微软签名微码 DLL。' -ForegroundColor Red
    Wait-KeyExit 1
}
if (-not (Test-Path -LiteralPath $AmdDll)) {
    Write-Host ('[错误] 未找到 "' + $AmdDll + '"，无法执行微软签名替换。') -ForegroundColor Red
    Wait-KeyExit 1
}

$IntelHash  = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256).Hash
$AmdHash    = (Get-FileHash -LiteralPath $AmdDll -Algorithm SHA256).Hash
$IsBypassed = ($IntelHash -eq $AmdHash)

if (-not $IsBypassed) {
    Write-Host '[当前状态]' -ForegroundColor Cyan
    Write-Host '  官方 Intel 微码生效中（部分系统会阻止 0x306F2 全核鸡血解锁）' -ForegroundColor Yellow
    Write-Host ''
    Write-Host '  [建议] 请先用 CPU-Z / HWiNFO 确认全核鸡血是否已生效：' -ForegroundColor Cyan
    Write-Host '         已生效则无需运行本开关（开启旁路可能导致内存延迟增加约 11~12 ns）；' -ForegroundColor Cyan
    Write-Host '         仅当进系统后鸡血未生效时，再输入 Y 或 YES 启用微码旁路。' -ForegroundColor Cyan
    Write-Host ''
    $Choice = (Read-Input '仅在鸡血未生效时输入 Y 或 YES 启用旁路，其他输入取消退出').ToUpperInvariant()
    if ($Choice -notin 'Y', 'YES') {
        Write-Host '已取消操作。' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }

    Write-Host ''
    Write-Host '[1/4] 正在备份原版 Intel 微码 DLL...' -ForegroundColor Cyan
    if (-not (Test-MicrosoftSignedFile -Path $AmdDll)) {
        Write-Host ('[错误] "' + $AmdDll + '" 未通过微软有效签名校验，已中止操作。') -ForegroundColor Red
        Wait-KeyExit 1
    }
    try {
        if (-not (Test-Path -LiteralPath $BakDir)) {
            $null = New-Item -ItemType Directory -Path $BakDir -Force
        }
        if (-not (Test-Path -LiteralPath $SysBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $SysBak -Force -ErrorAction Stop
        }
    } catch {
        Write-Host ('[警告] 创建 System32 备份失败: ' + $_.Exception.Message) -ForegroundColor Yellow
    }
    try {
        if (-not (Test-Path -LiteralPath $KitBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $KitBak -Force -ErrorAction Stop
        }
    } catch {
        Write-Host ('[警告] 写入本地备份目录失败（不影响 System32 备份）: ' + $_.Exception.Message) -ForegroundColor Yellow
    }
    if (-not (Test-ValidIntelMicrocodeBackup -Path $SysBak -AmdHash $AmdHash)) {
        Write-Host '[错误] System32 备份缺失或未通过微软签名/非 AMD 校验，已中止操作。' -ForegroundColor Red
        Wait-KeyExit 1
    }
    Write-Host ('  备份已保存并校验: ' + $SysBak) -ForegroundColor Green

    Write-Host '[2/4] 正在临时获取管理员写入权限...' -ForegroundColor Cyan
    & takeown.exe /f $IntelDll /a | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误] 修改文件所有权失败: "' + $IntelDll + '"') -ForegroundColor Red
        Wait-KeyExit 1
    }
    & icacls.exe $IntelDll /grant '*S-1-5-32-544:F' | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误] 修改文件权限失败: "' + $IntelDll + '"') -ForegroundColor Red
        $null = Restore-SystemDllAcl -Path $IntelDll
        Wait-KeyExit 1
    }

    Write-Host '[3/4] 正在原位替换为微软签名 AMD 占位模块...' -ForegroundColor Cyan
    $CopyOk = $false
    try {
        Copy-Item -LiteralPath $AmdDll -Destination $IntelDll -Force -ErrorAction Stop
        $NewHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256 -ErrorAction Stop).Hash
        if ($NewHash -ne $AmdHash) {
            throw "SHA256 mismatch after copy ($NewHash != $AmdHash)"
        }
        $CopyOk = $true
    } catch {
        Write-Host ('[错误] 原位替换或校验失败: ' + $_.Exception.Message) -ForegroundColor Red
        Write-Host '  正在尝试从 System32 备份回滚...' -ForegroundColor Yellow
        try {
            Copy-Item -LiteralPath $SysBak -Destination $IntelDll -Force -ErrorAction Stop
            $RbHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256 -ErrorAction Stop).Hash
            if ($RbHash -eq $IntelHash) {
                Write-Host '  [已回滚] 原版 Intel 微码 DLL 已恢复一致。' -ForegroundColor Green
            } else {
                Write-Host '  [严重警告] 回滚后哈希不一致！请勿重启并手动检查 System32。' -ForegroundColor Red
            }
        } catch {
            Write-Host ('  [严重警告] 回滚失败！请勿重启并手动恢复 "' + $SysBak + '": ' + $_.Exception.Message) -ForegroundColor Red
        }
    } finally {
        Write-Host '[4/4] 正在还原 TrustedInstaller 所有权与系统权限...' -ForegroundColor Cyan
        $AclOk = Restore-SystemDllAcl -Path $IntelDll
    }
    if (-not $CopyOk) {
        Wait-KeyExit 1
    }

    Write-Host ''
    Write-Host $Sep -ForegroundColor Green
    Write-Host '  [成功] 微码安全旁路已启用！' -ForegroundColor Green
    if (-not $AclOk) {
        Write-Host '  [提示] 文件替换成功但部分 ACL 还原返回非零，请确认上文警告。' -ForegroundColor Yellow
    }
    Write-Host '  请重启 Windows 使 Haswell-EP 全核鸡血正式生效。' -ForegroundColor White
    Write-Host '  提示：随时可再次运行本工具查看状态或恢复原版微码。' -ForegroundColor Yellow
    Write-Host $Sep -ForegroundColor Green
    Wait-KeyExit 0
} else {
    Write-Host '[当前状态]' -ForegroundColor Cyan
    Write-Host '  全核鸡血微码旁路已启用（已使用微软签名占位模块）' -ForegroundColor Green
    Write-Host ''
    $Choice = (Read-Input '如需恢复官方原版 Intel 微码请输入 R，直接回车保持当前状态').ToUpperInvariant()
    if ($Choice -ne 'R') {
        Write-Host '保持当前旁路状态并退出。' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }

    $RestoreSrc = $null
    if (Test-Path -LiteralPath $SysBak) {
        $RestoreSrc = $SysBak
    } elseif (Test-Path -LiteralPath $KitBak) {
        $RestoreSrc = $KitBak
        Write-Host '[提示] 未找到 System32 备份，将使用本地 备份\ 目录副本（请确认与当前系统版本匹配）。' -ForegroundColor Yellow
    } elseif (Test-Path -LiteralPath $OldBak) {
        $RestoreSrc = $OldBak
        Write-Host '[提示] 未找到 System32/备份\ 副本，将使用 bak\ 目录旧副本（请确认与当前系统版本匹配）。' -ForegroundColor Yellow
    }
    if ($null -eq $RestoreSrc) {
        Write-Host '[错误] 在 System32、备份\ 和 bak\ 中均未找到原版微码备份！' -ForegroundColor Red
        Wait-KeyExit 1
    }
    if (-not (Test-ValidIntelMicrocodeBackup -Path $RestoreSrc -AmdHash $AmdHash)) {
        Write-Host ('[错误] 备份文件未通过完整性校验（微软有效签名且非 AMD 占位）: "' + $RestoreSrc + '"') -ForegroundColor Red
        Write-Host '  已拒绝覆写 System32\mcupdate_GenuineIntel.dll，请先获取匹配当前系统的原版 DLL。' -ForegroundColor Red
        Wait-KeyExit 1
    }
    $SrcHash = (Get-FileHash -LiteralPath $RestoreSrc -Algorithm SHA256 -ErrorAction Stop).Hash

    Write-Host ''
    Write-Host '正在恢复原版 Intel 微码...' -ForegroundColor Cyan
    Write-Host ('  备份来源: "' + $RestoreSrc + '"') -ForegroundColor Gray
    & takeown.exe /f $IntelDll /a | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误] 修改文件所有权失败: "' + $IntelDll + '"') -ForegroundColor Red
        Wait-KeyExit 1
    }
    & icacls.exe $IntelDll /grant '*S-1-5-32-544:F' | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误] 修改文件权限失败: "' + $IntelDll + '"') -ForegroundColor Red
        $null = Restore-SystemDllAcl -Path $IntelDll
        Wait-KeyExit 1
    }
    $RestoreOk = $false
    try {
        Copy-Item -LiteralPath $RestoreSrc -Destination $IntelDll -Force -ErrorAction Stop
        $NewHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256 -ErrorAction Stop).Hash
        if ($NewHash -ne $SrcHash) {
            throw "SHA256 mismatch after restore ($NewHash != $SrcHash)"
        }
        $RestoreOk = $true
    } catch {
        Write-Host ('[错误] 恢复或回读校验失败: ' + $_.Exception.Message) -ForegroundColor Red
        Write-Host '  正在尝试回滚为微软签名 AMD 占位模块以防留下损坏 DLL...' -ForegroundColor Yellow
        try {
            Copy-Item -LiteralPath $AmdDll -Destination $IntelDll -Force -ErrorAction Stop
            $RbHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256 -ErrorAction Stop).Hash
            if ($RbHash -eq $AmdHash) {
                Write-Host '  [已回滚] 保持原旁路占位模块完整。' -ForegroundColor Green
            } else {
                Write-Host '  [严重警告] 回滚后哈希不一致！请勿重启并手动检查 System32。' -ForegroundColor Red
            }
        } catch {
            Write-Host ('  [严重警告] 回滚失败！请勿重启并手动恢复: ' + $_.Exception.Message) -ForegroundColor Red
        }
    } finally {
        $AclOk = Restore-SystemDllAcl -Path $IntelDll
    }
    if (-not $RestoreOk) {
        Wait-KeyExit 1
    }

    Write-Host ''
    Write-Host $Sep -ForegroundColor Green
    Write-Host '  [成功] 已还原官方原版 Intel 微码（已通过签名与 SHA256 校验），重启后生效。' -ForegroundColor Green
    if (-not $AclOk) {
        Write-Host '  [提示] 文件恢复成功但部分 ACL 还原返回非零，请确认上文警告。' -ForegroundColor Yellow
    }
    Write-Host $Sep -ForegroundColor Green
    Wait-KeyExit 0
}
