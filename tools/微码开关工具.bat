@echo off
setlocal
set "FLASH_BAT=%~f0"
title SnowMod X99 Microcode Toggle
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
    try {
        if (-not (Test-Path -LiteralPath $BakDir)) {
            $null = New-Item -ItemType Directory -Path $BakDir -Force
        }
        if (-not (Test-Path -LiteralPath $SysBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $SysBak -Force
        }
        if (-not (Test-Path -LiteralPath $KitBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $KitBak -Force
        }
    } catch {}
    if (-not (Test-Path -LiteralPath $SysBak)) {
        Write-Host '[错误] 创建备份文件失败，已中止操作。' -ForegroundColor Red
        Wait-KeyExit 1
    }
    Write-Host ('  备份已保存: ' + $SysBak) -ForegroundColor Green

    Write-Host '[2/4] 正在临时获取管理员写入权限...' -ForegroundColor Cyan
    & takeown.exe /f $IntelDll /a | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误] 修改文件所有权失败: "' + $IntelDll + '"') -ForegroundColor Red
        Wait-KeyExit 1
    }
    & icacls.exe $IntelDll /grant '*S-1-5-32-544:F' | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误] 修改文件权限失败: "' + $IntelDll + '"') -ForegroundColor Red
        Wait-KeyExit 1
    }

    Write-Host '[3/4] 正在原位替换为微软签名 AMD 占位模块...' -ForegroundColor Cyan
    try {
        Copy-Item -LiteralPath $AmdDll -Destination $IntelDll -Force
    } catch {
        Write-Host ('[错误] 原位复制失败！重启前请务必确认 "' + $IntelDll + '" 完整！') -ForegroundColor Red
        Wait-KeyExit 1
    }
    $NewHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256).Hash
    if ($NewHash -ne $AmdHash) {
        Write-Host ('[错误] 原位复制 SHA256 校验失败！重启前请务必确认 "' + $IntelDll + '" 完整！') -ForegroundColor Red
        Wait-KeyExit 1
    }

    Write-Host '[4/4] 正在还原 TrustedInstaller 所有权与系统权限...' -ForegroundColor Cyan
    & icacls.exe $IntelDll /setowner 'NT SERVICE\TrustedInstaller' 2>&1 | Out-Null
    & icacls.exe $IntelDll /grant:r 'NT SERVICE\TrustedInstaller:F' '*S-1-5-18:RX' '*S-1-5-32-544:RX' '*S-1-5-32-545:RX' 2>&1 | Out-Null

    Write-Host ''
    Write-Host $Sep -ForegroundColor Green
    Write-Host '  [成功] 微码安全旁路已启用！' -ForegroundColor Green
    Write-Host '  请重启 Windows 使 Haswell-EP 全核鸡血正式生效。' -ForegroundColor White
    Write-Host '  提示：随时可再次运行本工具查看状态或恢复原版微码。' -ForegroundColor Yellow
    Write-Host $Sep -ForegroundColor Green
    Wait-KeyExit 0
} else {
    Write-Host '[当前状态]' -ForegroundColor Cyan
    Write-Host '  全核鸡血微码旁路已启用（已使用微软签名占位模块）' -ForegroundColor Green
    Write-Host ''
    $Choice = (Read-Input '如需恢复官方原版 Intel 微码请输入 R，直接回车保持当前状态并退出').ToUpperInvariant()
    if ($Choice -ne 'R') {
        Write-Host '保持当前旁路状态并退出。' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }

    $RestoreSrc = $null
    if (Test-Path -LiteralPath $SysBak) {
        $RestoreSrc = $SysBak
    } elseif (Test-Path -LiteralPath $KitBak) {
        $RestoreSrc = $KitBak
    } elseif (Test-Path -LiteralPath $OldBak) {
        $RestoreSrc = $OldBak
    }
    if ($null -eq $RestoreSrc) {
        Write-Host '[错误] 在 System32、备份\ 和 bak\ 中均未找到原版微码备份！' -ForegroundColor Red
        Wait-KeyExit 1
    }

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
        Wait-KeyExit 1
    }
    try {
        Copy-Item -LiteralPath $RestoreSrc -Destination $IntelDll -Force
    } catch {
        Write-Host ('[错误] 原位复制失败！重启前请务必确认 "' + $IntelDll + '" 完整！') -ForegroundColor Red
        Wait-KeyExit 1
    }
    & icacls.exe $IntelDll /setowner 'NT SERVICE\TrustedInstaller' 2>&1 | Out-Null
    & icacls.exe $IntelDll /grant:r 'NT SERVICE\TrustedInstaller:F' '*S-1-5-18:RX' '*S-1-5-32-544:RX' '*S-1-5-32-545:RX' 2>&1 | Out-Null

    Write-Host ''
    Write-Host $Sep -ForegroundColor Green
    Write-Host '  [成功] 已还原官方原版 Intel 微码，重启后生效。' -ForegroundColor Green
    Write-Host $Sep -ForegroundColor Green
    Wait-KeyExit 0
}
