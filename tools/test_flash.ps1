# 在临时目录中使用内存模拟器，不调用任何外部刷写工具。
$ErrorActionPreference='Stop'
Import-Module "$PSHOME\Modules\Microsoft.PowerShell.Utility\Microsoft.PowerShell.Utility.psd1" -ErrorAction Stop
$repo=Split-Path $PSScriptRoot
$src=Get-Content "$repo\Aigo-X99-D3MAX\一键刷写BIOS.bat" -Raw -Encoding UTF8
$body=($src -split '#===PS===')[1]
$null=[scriptblock]::Create($body)
. ([scriptblock]::Create((Get-Content "$repo\common\flash-core.ps1" -Raw -Encoding UTF8)))
function Assert-Result($ok,$msg) { if (!$ok) { throw $msg } }
function Get-CimInstance { @{UUID='aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'} }
function Invoke-FlashTool([string[]]$Options,[switch]$Allow26) {
    $script:calls += ($Options -join ' ')
    if ($failure -in 'full','prefix') {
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
    [IO.File]::WriteAllBytes((Join-Path $pwd $Options[1]),(New-Object byte[] $length))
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
    $cfg.fid='TESTFID'
    try { Confirm-BoardId "$repo\Aigo-X99-D3MAX\board.json"; throw 'unexpected match' } catch { if ($_ -like '*unexpected match*') { throw } }
    function Confirm-BoardId($Path) {}
    $img=$cfg.variants[0]
    [IO.File]::WriteAllBytes((Join-Path $pwd $img.name),(New-Object byte[] 8MB))
    $null=New-Item BACKUP_INITIAL_BIOS_8M.BIN -ItemType File
    Assert-Result (@(Get-Choices $cfg $false).Count -eq 1) 'menu'
    Assert-Result (@(Get-Choices $cfg $true).Count -eq 0) 'full'
    foreach ($failure in 'hash','short','verify','ok','prefix','full') {
        $Run=$failure
        $calls=@()
        $Writing=$false
        $caught=$false
        if ($failure -ne 'hash') { $img.sha256=(Get-FileHash $img.name).Hash }
        if ($failure -in 'prefix','full') {
            $cfg.flash.windowsFull=$true
            $img=$rom
        }
        try { Invoke-VerifiedWrite $img ($failure -in 'prefix','full') } catch { $caught=$true; Write-Host $_ }
        Assert-Result ($caught -eq ($failure -notin 'ok','full')) "$failure error"
        Assert-Result ($Writing -eq ($failure -eq 'verify')) "$failure guard"
        Assert-Result (@($calls -like '-f *').Count -eq [int]($failure -notin 'hash','short','prefix')) "$failure writes"
        if ($failure -eq 'ok') { Assert-Result ($calls[2] -like '-f * -bios') 'region' }
    }
    'PASS flash simulation'
} finally {
    Pop-Location
    if ($root.Parent.FullName -eq (Get-Item $env:TEMP).FullName -and $root.Name -match '^[0-9a-f-]{36}$') {
        Remove-Item -LiteralPath $root.FullName -Recurse -Force
    }
}
