# 在临时目录中使用内存模拟器，不调用任何外部刷写工具。
$ErrorActionPreference='Stop'
Import-Module "$PSHOME\Modules\Microsoft.PowerShell.Utility\Microsoft.PowerShell.Utility.psd1" -ErrorAction Stop
$repo=Split-Path $PSScriptRoot
$src=Get-Content "$repo\Aigo-X99-D3MAX\一键刷写BIOS.bat" -Raw -Encoding UTF8
$body=($src -split '#===PS===')[1]
$null=[scriptblock]::Create($body)
. ([scriptblock]::Create((Get-Content "$repo\common\flash-core.ps1" -Raw -Encoding UTF8)))
function Assert-Result($ok,$msg) { if (!$ok) { throw $msg } }
foreach ($path in '备份\123-BIOS备份.bin','..\..\备份\123-完整SPI备份.bin') {
    $line='Writing flash contents to file "����\123.bin"...'
    Assert-Result ((Format-FptDumpLine $line $path) -ceq ('Writing flash contents to file "' + $path + '"...')) 'FPT dump path'
    Assert-Result ((Format-FptDumpLine 'Error 26: denied' $path) -ceq 'Error 26: denied') 'FPT error preserved'
}
# 只执行退出等待函数，用模拟按键检查连续回车、Esc 和字母均不会关闭窗口。
foreach ($bat in 'Aigo-X99-D3MAX/一键刷写BIOS.bat','tools/兼容性体检.bat','tools/微码开关工具.bat','tools/运行态诊断.bat','tools/鸡血超频检测.bat') {
    $source=Get-Content -LiteralPath (Join-Path $repo $bat) -Raw -Encoding UTF8
    $wait=[regex]::Match($source,'(?ms)^function Wait-KeyExit .*?^}').Value
    Assert-Result ($wait.Contains('仅按空格键关闭窗口')) "$bat exit prompt"
    $wait=$wait.Replace('[Console]::IsInputRedirected','$false').Replace('exit $Code','return $Code')
    $wait=$wait.Replace('$Host.UI.RawUI.ReadKey(''NoEcho,IncludeKeyDown'')','[pscustomobject]@{VirtualKeyCode=$keys.Dequeue()}')
    $keys=New-Object System.Collections.Queue
    foreach ($key in 13,13,27,65,32,13) { $keys.Enqueue($key) }
    . ([scriptblock]::Create($wait))
    Assert-Result ((Wait-KeyExit 7) -eq 7 -and $keys.Count -eq 1) "$bat space only"
}
function Get-CimInstance { @{UUID='aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'} }
function Write-Host($Object, $ForegroundColor) {
    if ($ForegroundColor -eq 'Red' -and $Object -match 'FID') { $script:redWarnings++ }
    Microsoft.PowerShell.Utility\Write-Host $Object
}
function Read-Input($Prompt) {
    if ($answers) { return $answers.Dequeue() }
    $script:prompts++
    $script:redBeforeConfirm=$redWarnings
    if ($failure -in 'cancel','cancelTarget','cancelFull') { return '' }
    return 'Y'
}
function Invoke-FlashTool([string[]]$Options,[switch]$Allow26) {
    $script:calls += ($Options -join ' ')
    if ($isFull) {
        if ($Options[0] -eq '-d') {
            Copy-Item $rom.name $Options[1]
            if ($failure -eq 'prefix') {
                $stream=[IO.File]::OpenWrite((Join-Path $pwd $Options[1]))
                $stream.WriteByte(0x32)
                $stream.Dispose()
            }
        }
        return $true
    }
    if ($Options[0] -eq '-f') { return $true }
    if ($Options.Count -eq 2 -and $Allow26) { return $false }
    $length=if ($Options.Count -eq 2) {16MB} else {8MB}
    if ($script:failure -eq 'short' -or ($script:failure -eq 'verify' -and $Options[1] -like '日志*')) { $length=1 }
    if ($length -eq 8MB -and ($Options[1] -like '日志*' -or $failure -eq 'match')) {
        Copy-Item $img.name $Options[1]
    } else {
        $dump=New-Object byte[] $length
        if ($length -eq 8MB -and $failure -ne 'blank') { ([Text.Encoding]::ASCII.GetBytes('OLDFID')).CopyTo($dump,0) }
        [IO.File]::WriteAllBytes((Join-Path $pwd $Options[1]),$dump)
    }
    return $true
}
$root=New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid()))
Push-Location $root
try {
    $null=mkdir 日志
    $null=mkdir 备份
    Assert-Result ((Get-FptCode 'Error 201: [FPTw64.exe] cannot be run' 1) -eq '201') '201'
    $basic=@{folder='.';pch=@()}
    $alt=@{folder='tools/test';pch=@('ABCD')}
    Assert-Result ((Select-Tool @($basic,$alt) @('ABCD')).folder -eq 'tools/test') 'PCH'
    Assert-Result ((Select-Tool @($basic,$alt) @('1234')).folder -eq '.') 'fallback'
    $cfg=Get-Content "$repo\Aigo-X99-D3MAX\board.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $Run='extract'
    $rom=$cfg.variants[2]
    Copy-Item (Join-Path "$repo\Aigo-X99-D3MAX" $rom.name) $rom.name
    $derived=Expand-BiosImage $rom $cfg
    Assert-Result ((Get-FileHash $derived.name).Hash -eq $cfg.variants[0].sha256) 'extract'
    $bad=[IO.File]::ReadAllBytes((Resolve-Path $rom.name).Path)
    $bad[16]=0
    [IO.File]::WriteAllBytes((Join-Path $pwd 'invalid.rom'),$bad)
    $rejected=$false
    try { Get-SpiPrefix invalid.rom } catch { $rejected=$true }
    Assert-Result $rejected 'invalid IFD'
    $img=$cfg.variants[0]
    Copy-Item $derived.name $img.name
    $null=New-Item BACKUP_INITIAL_BIOS_8M.BIN -ItemType File
    Assert-Result (@(Get-Choices $cfg $false).Count -eq 1) 'menu'
    Assert-Result (@(Get-Choices $cfg $true).Count -eq 0) 'full'
    $answers = New-Object System.Collections.Queue
    Assert-Result ($null -eq (Read-RestoreChoice)) 'empty backup menu'
    Copy-Item $derived.name BACKUP_BIOS_PRE_V30.BIN
    Copy-Item $derived.name '备份\BACKUP_BIOS_PRE_V3R.BIN'
    Copy-Item $derived.name '备份\new-BIOS备份.bin'
    Copy-Item $derived.name '备份\missing-BIOS备份.bin'
    Copy-Item $derived.name BACKUP_BAD.BIN
    Set-Content BACKUP_BAD.BIN.json '{' -Encoding UTF8
    Copy-Item $derived.name BACKUP_OTHER.BIN
    $info=@{board=$cfg.id;uuid=(Get-CimInstance).UUID;sha256=$img.sha256}
    $info | ConvertTo-Json | Set-Content '备份\new-BIOS备份.bin.json' -Encoding UTF8
    $info.uuid='bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'
    $info | ConvertTo-Json | Set-Content BACKUP_OTHER.BIN.json -Encoding UTF8
    Copy-Item $derived.name BACKUP_CHANGED.BIN
    Set-Content BACKUP_CHANGED.BIN.sha256 ('0'*64) -Encoding ASCII
    [IO.File]::WriteAllBytes((Join-Path $pwd 'BACKUP_INVALID.BIN'),(New-Object byte[] 8MB))
    $available=@(Get-RestoreChoices)
    Assert-Result ($available.Count -eq 3 -and @($available | Where-Object unverified).Count -eq 2) 'restore filter'
    Assert-Result (@($available | Where-Object { !$_.unverified })[0].name -like '*new-BIOS备份.bin') 'recorded restore'
    $answers.Enqueue('0')
    Assert-Result ($null -eq (Read-RestoreChoice)) 'return to menu'
    $answers.Enqueue('999')
    $answers.Enqueue('1')
    $selected=Read-RestoreChoice
    Assert-Result ($selected.role -eq 'restore' -and $answers.Count -eq 0) 'retry selection'
    $answers=$null
    $legacy=@($available | Where-Object unverified)[0]
    $Run='legacy'
    $failure='legacy'
    $calls=@()
    $isFull=$false
    $prompts=0
    $img=$legacy
    Invoke-VerifiedWrite $legacy $false
    Assert-Result ($calls[2] -like '-f * -bios' -and !$Writing) 'legacy BIOS-only restore'
    $img=$cfg.variants[0]
    $registeredFid=$cfg.fid
    foreach ($failure in 'hash','short','blank','cancel','verify','ok','match','wrongTarget','cancelTarget','restore','prefix','full','fullMismatch','cancelFull') {
        $Run=$failure
        $isFull=$failure -in 'prefix','full','fullMismatch','cancelFull'
        $cfg.fid=if ($failure -in 'fullMismatch','cancelFull') { 'TEST_MISMATCH' } else { $registeredFid }
        $redWarnings=$redBeforeConfirm=0
        $prompts=0
        $calls=@()
        $Writing=$false
        $caught=$false
        if ($failure -eq 'hash') { $img.sha256='0'*64 }
        if ($failure -in 'wrongTarget','cancelTarget','restore') {
            $img=[pscustomobject]@{name='备份\ok-BIOS备份.bin';size=8MB;role='bios_8m_primary';sha256=''}
            if ($failure -eq 'restore') { $img.role='restore' }
        }
        if ($failure -ne 'hash') { $img.sha256=(Get-FileHash $img.name).Hash }
        if ($isFull) {
            $cfg.flash.windowsFull=$true
            $img=$rom
        }
        try { Invoke-VerifiedWrite $img $isFull } catch { $caught=$true; Write-Host $_ }
        $expectedRed=if ($failure -in 'fullMismatch','cancelFull') { 2 } elseif ($failure -in 'wrongTarget','cancelTarget') { 1 } else { 0 }
        Assert-Result ($redBeforeConfirm -eq $expectedRed) "$failure red warnings"
        $success=$failure -in 'ok','match','restore','full','wrongTarget','fullMismatch'
        $writes=$success -or $failure -eq 'verify'
        Assert-Result ($caught -eq (!$success)) "$failure error"
        Assert-Result ($prompts -eq [int]($writes -or $failure -in 'cancel','prefix','cancelTarget','cancelFull')) "$failure confirmation"
        Assert-Result ($Writing -eq ($failure -eq 'verify')) "$failure guard"
        Assert-Result (@($calls -like '-f *').Count -eq [int]$writes) "$failure writes"
        if ($failure -eq 'ok') { Assert-Result ($calls[2] -like '-f * -bios') 'region' }
    }
    'PASS flash simulation'
} finally {
    Pop-Location
    if ($root.Parent.FullName -eq (Get-Item $env:TEMP).FullName -and $root.Name -match '^[0-9a-f-]{36}$') {
        Remove-Item -LiteralPath $root.FullName -Recurse -Force
    }
}
