# 在临时目录中使用内存模拟器，不调用任何外部刷写工具。
$ErrorActionPreference='Stop'
Import-Module "$PSHOME\Modules\Microsoft.PowerShell.Utility\Microsoft.PowerShell.Utility.psd1" -ErrorAction Stop
$repo=Split-Path $PSScriptRoot
$src=Get-Content "$repo\Aigo-X99-D3MAX\一键刷写BIOS.bat" -Raw -Encoding UTF8
$body=($src -split '#===PS===')[1]
$null=[scriptblock]::Create($body)
. ([scriptblock]::Create((Get-Content "$repo\common\flash-core.ps1" -Raw -Encoding UTF8)))
function Assert-Result($ok,$msg) { if (!$ok) { throw $msg } }
Assert-Result (-not $src.Contains([char]0xFEFF)) 'Aigo-X99-D3MAX bat must not contain UTF-8 BOM'
$klSrc=Get-Content "$repo\Koenao-X99-KLX99114\一键刷写BIOS.bat" -Raw -Encoding UTF8
Assert-Result (-not $klSrc.Contains([char]0xFEFF)) 'Koenao-X99-KLX99114 bat must not contain UTF-8 BOM'
foreach ($path in '本机备份\123-BIOS备份.bin','..\..\本机备份\123-完整SPI备份.bin') {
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
# 回归测试：微码开关工具 .NET ACL 快照/授予/还原、D:PAI 保护型 DACL 与原生命令失败诊断（#83）。
$mcPath = Join-Path $repo 'tools/微码开关工具.bat'
$mcRaw = [IO.File]::ReadAllText($mcPath, [Text.Encoding]::UTF8)
$mcBody = ($mcRaw -split '#===PS===', 2)[1]
$mcErrs = $null
$null = [System.Management.Automation.Language.Parser]::ParseInput($mcBody, [ref]$null, [ref]$mcErrs)
Assert-Result ($mcErrs.Count -eq 0) "microcode toggle PS parse errors: $($mcErrs.Count)"
$mcHelpers = ($mcBody -split '(?m)^\$Sys32\s*=', 2)[0]
$mcHelpers = $mcHelpers.Substring($mcHelpers.IndexOf('$Utf8NoBom'))
$mcTestDir = New-Item -ItemType Directory -Path (Join-Path $env:TEMP ('mcacl_' + [guid]::NewGuid().ToString('N')))
try {
    $WorkDir = $mcTestDir.FullName
    $mcBakDir = Join-Path $mcTestDir.FullName '本机备份'
    . ([scriptblock]::Create($mcHelpers))
    $cmdRes = Invoke-AclCommand -Exe (Join-Path $env:SystemRoot 'System32\cmd.exe') -Arguments @('/c', 'exit', '/b', '-1')
    Assert-Result ((-not $cmdRes.Ok) -and ($cmdRes.ExitCode -eq -1)) 'Invoke-AclCommand negative exit code'
    $null = Enable-ProcessPrivilege 'SeChangeNotifyPrivilege'
    Assert-Result ($null -ne ('SnowMod.TokenPrivilege' -as [type])) 'SnowMod.TokenPrivilege compiled'

    $mcTmpFile = Join-Path $mcTestDir.FullName 'fake_mcupdate.dll'
    [IO.File]::WriteAllBytes($mcTmpFile, [byte[]](1, 2, 3, 4))
    $secOga = [System.Security.AccessControl.AccessControlSections]::Owner -bor
              [System.Security.AccessControl.AccessControlSections]::Group -bor
              [System.Security.AccessControl.AccessControlSections]::Access
    $baseAcl = (Get-Item -LiteralPath $mcTmpFile -Force).GetAccessControl($secOga)
    $oSid = $baseAcl.GetOwner([System.Security.Principal.SecurityIdentifier]).Value
    $gSid = $baseAcl.GetGroup([System.Security.Principal.SecurityIdentifier]).Value
    # Hosted Windows runners can report BUILTIN\Administrators as the file owner.
    # Grant the actual test account full access, not the owner SID: otherwise the
    # two Administrators ACEs merge and the later grant is a no-op.
    $testAccountSid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
    Assert-Result ($testAccountSid -notin @('S-1-5-18', 'S-1-5-32-544', 'S-1-5-32-545')) 'ACL fixture uses a distinct test account SID'
    $paiSddl = "O:${oSid}G:${gSid}D:PAI(A;;0x1200a9;;;SY)(A;;0x1200a9;;;BA)(A;;0x1200a9;;;BU)(A;;FA;;;${testAccountSid})"
    $initFs = New-Object System.Security.AccessControl.FileSecurity
    $initFs.SetSecurityDescriptorSddlForm($paiSddl, $secOga)
    # Compare against the independently constructed canonical descriptor, not
    # the handwritten numeric SID spelling (e.g. S-1-5-32-544 is rendered BA).
    $paiSddl = $initFs.GetSecurityDescriptorSddlForm($secOga)
    Assert-Result ($initFs.AreAccessRulesProtected -and $paiSddl -match 'D:PAI\(') 'ACL fixture remains protected and auto-inherited'
    [IO.File]::SetAccessControl($mcTmpFile, $initFs)

    $snap = Save-SystemDllAcl -Path $mcTmpFile -BackupDir $mcBakDir
    $snapFile = Join-Path $mcBakDir 'mcupdate_GenuineIntel.dll.acl.txt'
    Assert-Result (Test-Path -LiteralPath $snapFile) 'ACL snapshot file created'
    $snapBytes = [IO.File]::ReadAllBytes($snapFile)
    Assert-Result (-not ($snapBytes.Length -ge 3 -and $snapBytes[0] -eq 0xEF -and $snapBytes[1] -eq 0xBB -and $snapBytes[2] -eq 0xBF)) 'ACL snapshot UTF-8 no BOM'
    Assert-Result ($snap.Sddl -ceq $paiSddl) 'ACL snapshot SDDL matches D:PAI'

    Grant-DllAdminDaclDotNet -Path $mcTmpFile
    $modSddl = (Get-DllAclInfo -Path $mcTmpFile).Sddl
    Assert-Result ($modSddl -cne $paiSddl) 'ACL grant changes the test descriptor'
    Assert-Result ($modSddl -like '*(A;;FA;;;BA)*') 'Grant-DllAdminDaclDotNet added Administrators:F'
    $rw = [IO.File]::Open($mcTmpFile, [IO.FileMode]::Open, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
    $rw.Dispose()

    $snap2 = Save-SystemDllAcl -Path $mcTmpFile -BackupDir $mcBakDir
    $archived = @(Get-ChildItem -LiteralPath $mcBakDir -Filter 'mcupdate_GenuineIntel.dll.acl.*.bak.txt')
    Assert-Result ($archived.Count -eq 1 -and $snap2.Sddl -ceq $modSddl) 'Save-SystemDllAcl archived previous snapshot'

    $restored = Restore-SystemDllAcl -Path $mcTmpFile -Snapshot $snap
    Assert-Result $restored 'Restore-SystemDllAcl succeeded on D:PAI'
    Assert-Result ((Get-DllAclInfo -Path $mcTmpFile).Sddl -ceq $paiSddl) 'Restore-SystemDllAcl SDDL exact match'
    Assert-Result (Test-Path -LiteralPath (Join-Path $mcTestDir.FullName '日志\微码开关日志.txt')) 'microcode toggle log created'
} finally {
    if ($mcTestDir -and (Test-Path -LiteralPath $mcTestDir.FullName)) {
        Remove-Item -LiteralPath $mcTestDir.FullName -Recurse -Force -ErrorAction SilentlyContinue
    }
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
# 仅模拟 FPT 输出，先验证真实工具封装在写入前后走不同的错误分支。
& {
    $profile = @{folder='.'}
    $ToolDir = $repo
    $Exe = { 'Error 284: Fail to load driver (PCI access for Windows).' }
    function Confirm-SecureBootUEFI { $false }
    function Get-ItemProperty { @{VulnerableDriverBlocklistEnable=0} }
    function Write-Host($Object, $ForegroundColor) { [void]$messages.Add([string]$Object) }
    foreach ($post in $false,$true) {
        $messages = New-Object 'System.Collections.Generic.List[string]'
        $errorText = ''
        try { $null = Invoke-FlashTool @('-d','test.bin','-bios') -PostWrite:$post }
        catch { $errorText = $_.Exception.Message }
        $output = ($messages -join [Environment]::NewLine) + $errorText
        Assert-Result ($errorText -match 'Error 284') "Error 284 exception PostWrite=$post"
        if ($post) {
            Assert-Result ($output -notmatch '未开始刷写|没有任何改动|需关闭并重启') 'Error 284 unsafe post-write hint'
            Assert-Result ($errorText -match '已写入.*回读.*切勿重启.*SHA256.*恢复') 'Error 284 post-write recovery'
        } else {
            Assert-Result ($output.Contains('未开始刷写，主板 BIOS 没有任何改动')) 'Error 284 pre-write hint'
        }
    }
    # 验证 Invoke-FlashTool 在 err: 31 输出下会把错误码和反作弊驱动检测结果传给 Show-Error284Hint。
    & {
        $Exe = { "PMXUtil: Failed to start loaded service err: 31`nError 284: Fail to load driver (PCI access for Windows)." }
        function Get-RunningKernelBlockers { @('ACE-BOOT (开机常驻反作弊)') }
        $messages = New-Object 'System.Collections.Generic.List[string]'
        try { $null = Invoke-FlashTool @('-i') } catch {}
        $outTxt = $messages -join "`n"
        Assert-Result ($outTxt.Contains('err 31') -and $outTxt.Contains('ACE-BOOT (开机常驻反作弊)') -and $outTxt.Contains('sc.exe config ACE-BOOT start= disabled')) 'Invoke-FlashTool err 31 + blocker hint'
    }
}
function Invoke-FlashTool([string[]]$Options,[switch]$Allow26,[switch]$PostWrite) {
    $readback = $Options[0] -eq '-d' -and $Options[1] -like '日志*'
    Assert-Result ($PostWrite.IsPresent -eq $readback) 'PostWrite must be set only for readback'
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
    $null=mkdir 本机备份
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
    Copy-Item $derived.name '备份\old-BIOS备份.bin'
    Copy-Item $derived.name '本机备份\new-BIOS备份.bin'
    Copy-Item $derived.name '本机备份\missing-BIOS备份.bin'
    Copy-Item $derived.name BACKUP_BAD.BIN
    Set-Content BACKUP_BAD.BIN.json '{' -Encoding UTF8
    Copy-Item $derived.name BACKUP_OTHER.BIN
    $info=@{board=$cfg.id;uuid=(Get-CimInstance).UUID;sha256=$img.sha256}
    $info | ConvertTo-Json | Set-Content '本机备份\new-BIOS备份.bin.json' -Encoding UTF8
    $info | ConvertTo-Json | Set-Content '备份\old-BIOS备份.bin.json' -Encoding UTF8
    $info.uuid='bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'
    $info | ConvertTo-Json | Set-Content BACKUP_OTHER.BIN.json -Encoding UTF8
    Copy-Item $derived.name BACKUP_CHANGED.BIN
    Set-Content BACKUP_CHANGED.BIN.sha256 ('0'*64) -Encoding ASCII
    [IO.File]::WriteAllBytes((Join-Path $pwd 'BACKUP_INVALID.BIN'),(New-Object byte[] 8MB))
    $available=@(Get-RestoreChoices)
    Assert-Result ($available.Count -eq 4 -and @($available | Where-Object unverified).Count -eq 2) 'restore filter (new + legacy)'
    Assert-Result (@($available | Where-Object { !$_.unverified -and $_.name -like '本机备份\new-BIOS备份.bin' }).Count -eq 1) 'recorded restore in 本机备份'
    Assert-Result (@($available | Where-Object { !$_.unverified -and $_.name -like '备份\old-BIOS备份.bin' }).Count -eq 1) 'legacy recorded restore in 备份'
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
            $img=[pscustomobject]@{name='本机备份\ok-BIOS备份.bin';size=8MB;role='bios_8m_primary';sha256=''}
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
        if ($failure -eq 'ok') { Assert-Result ($calls[2] -like '-f * -bios' -and $calls[1] -like '*本机备份\*-BIOS备份.bin*') 'region and new backup dir' }
    }
    # 回归测试：flash-hardware.ps1 内存代际交叉校验不应对 Unknown / ANY 误报高危冲突。
    $hwSrc = Get-Content -LiteralPath (Join-Path $repo 'common/flash-hardware.ps1') -Raw -Encoding UTF8
    $memBlock = [regex]::Match($hwSrc, '(?ms)^if \(\$BoardPrecheck\.ExpectedMemory[^\r\n]*\).*?^}').Value
    Assert-Result ($memBlock.Length -gt 0) 'flash-hardware.ps1 memory check block found'
    foreach ($case in @(
        @{ Expected = 'Unknown'; Actual = 'DDR3'; High = $false },
        @{ Expected = 'ANY';     Actual = 'DDR3'; High = $false },
        @{ Expected = 'DDR4';    Actual = 'DDR3'; High = $true  },
        @{ Expected = 'DDR3';    Actual = 'DDR3'; High = $false }
    )) {
        $BoardPrecheck = [pscustomobject]@{ ExpectedMemory = $case.Expected }
        $MemType = $case.Actual
        $HwRiskLevel = 'OK'
        $HwRiskReasons = @()
        . ([scriptblock]::Create($memBlock))
        $isHigh = ($HwRiskLevel -eq 'HIGH')
        Assert-Result ($isHigh -eq $case.High) "memory check Expected=$($case.Expected) Actual=$($case.Actual) got High=$isHigh"
    }
    # 从生成的配置执行实际交叉检测，分别隔离版本、FID 和日期，防止某一条规则掩盖另一条失效。
    $BoardPrecheck = Get-Content "$repo\Huananzhi-X99-TF-V3.0\board.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $BoardPrecheck | Add-Member -NotePropertyName ExpectedSockets -NotePropertyValue $BoardPrecheck.sockets
    $riskBlock = [scriptblock]::Create($hwSrc.Substring($hwSrc.IndexOf('$HwRiskLevel = ''OK''')))
    $BbProd = 'X99-TF'
    $SocketCount = 1
    $MemType = 'DDR3'
    foreach ($case in @(
        @{ Rev='V3.0 JX'; Bios='G3X99916'; Date='2022-09-16'; Risk='OK' },
        @{ Rev=''; Bios='HN368001'; Date=''; Risk='HIGH' },
        @{ Rev=''; Bios='HN368206'; Date=''; Risk='HIGH' },
        @{ Rev='V6.0'; Bios='5.11'; Date=''; Risk='HIGH' },
        @{ Rev='V7.0'; Bios='5.11'; Date=''; Risk='HIGH' },
        @{ Rev=''; Bios='5.11'; Date='2026-04-17'; Risk='HIGH' },
        @{ Rev=''; Bios='5.11'; Date='2026-09-11'; Risk='HIGH' }
    )) {
        $BbVer, $BiosVer, $BiosDate = $case.Rev, $case.Bios, $case.Date
        . $riskBlock
        Assert-Result ($HwRiskLevel -eq $case.Risk) "TF V3.0 precheck: $BbVer $BiosVer $BiosDate got $HwRiskLevel"
    }
    $BbVer = $BiosVer = $BiosDate = ''
    foreach ($BbProd in 'X99-TF V6.0','X99-TF-V70','HN368001','HN368206') {
        . $riskBlock
        Assert-Result ($HwRiskLevel -eq 'HIGH') "TF V3.0 product-only precheck: $BbProd"
    }
    # TF V1.0 防混刷预检：覆盖 V6.0 / V7.0 版本、FID、日期与型号。
    $BoardPrecheck = Get-Content "$repo\Huananzhi-X99-TF-V1.0\board.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $BoardPrecheck | Add-Member -NotePropertyName ExpectedSockets -NotePropertyValue $BoardPrecheck.sockets
    $BbProd = 'X99-TF'
    $SocketCount = 1
    $MemType = 'DDR3'
    foreach ($case in @(
        @{ Rev='V1.0'; Bios='G3X99016'; Date='2021-10-01'; Risk='OK' },
        @{ Rev=''; Bios='HN368001'; Date=''; Risk='HIGH' },
        @{ Rev=''; Bios='HN368206'; Date=''; Risk='HIGH' },
        @{ Rev='V6.0'; Bios='5.11'; Date=''; Risk='HIGH' },
        @{ Rev='V7.0'; Bios='5.11'; Date=''; Risk='HIGH' },
        @{ Rev=''; Bios='5.11'; Date='2026-04-17'; Risk='HIGH' },
        @{ Rev=''; Bios='5.11'; Date='2026-09-11'; Risk='HIGH' }
    )) {
        $BbVer, $BiosVer, $BiosDate = $case.Rev, $case.Bios, $case.Date
        . $riskBlock
        Assert-Result ($HwRiskLevel -eq $case.Risk) "TF V1.0 precheck: $BbVer $BiosVer $BiosDate got $HwRiskLevel"
    }
    $BbVer = $BiosVer = $BiosDate = ''
    foreach ($BbProd in 'X99-TF V6.0','X99-TF V7.0','HN368001','HN368206') {
        . $riskBlock
        Assert-Result ($HwRiskLevel -eq 'HIGH') "TF V1.0 product-only precheck: $BbProd"
    }
    # 保留旧配置中单个日期的匹配行为。
    $BoardPrecheck = [pscustomobject]@{ ExpectedSockets = 1; DangerBiosDate = '2026-04-17' }
    $BbProd = 'X99-TF'
    $BiosDate = '2026-04-17'
    . $riskBlock
    Assert-Result ($HwRiskLevel -eq 'HIGH') 'single danger BIOS date'
    # 回归测试：全仓 common/boards.json 正则可被 .NET 编译，两层 sockets 一致，且两款迁移板规则生效。
    $boardsAll = (Get-Content "$repo\common\boards.json" -Raw -Encoding UTF8 | ConvertFrom-Json).boards
    foreach ($entry in $boardsAll) {
        $pc = $entry.flash_precheck
        Assert-Result ($entry.sockets -eq $pc.expected_sockets) "sockets mismatch in $($entry.board)"
        foreach ($rk in 'expected_product_regex','danger_product_regex','danger_version_regex') {
            $rv = [string]$pc.$rk
            if ($rv) { $null = [regex]::new($rv) }
        }
    }
    $BoardPrecheck = Get-Content "$repo\Koenao-X99E3-V1.4\board.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $BoardPrecheck | Add-Member -NotePropertyName ExpectedSockets -NotePropertyValue $BoardPrecheck.sockets
    $BbProd = 'X99E'; $BbVer = 'V1.0'; $BiosVer = 'KLX99114'; $BiosDate = ''; $SocketCount = 1; $MemType = 'DDR3'
    . $riskBlock
    Assert-Result ($HwRiskLevel -eq 'HIGH') "Koenao-X99E3-V1.4 must reject KLX99114, got $HwRiskLevel"
    $BoardPrecheck = Get-Content "$repo\TG-X99G581\board.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $BoardPrecheck | Add-Member -NotePropertyName ExpectedSockets -NotePropertyValue $BoardPrecheck.sockets
    $BbVer = 'H6.1'; $BiosVer = 'X99H8816'; $BiosDate = '2022-11-02'; $SocketCount = 1; $MemType = 'ANY'
    foreach ($prod in 'X99H671','H671') {
        $BbProd = $prod
        . $riskBlock
        Assert-Result ($HwRiskLevel -eq 'OK') "TG-X99G581 should accept $prod, got $HwRiskLevel"
    }
    # 回归测试：Error 284 识别与只读诊断提示格式。
    Assert-Result ((Get-FptCode 'Error 284: Fail to load driver (PCI access for Windows).' 1) -eq '284') 'Get-FptCode 284'
    $hOn = (Format-Error284Hint $true 1 $true) -join "`n"
    Assert-Result ($hOn.Contains('已开启 [需进 BIOS 关闭]') -and $hOn.Contains('已开启 [需关闭并重启]') -and $hOn.Contains('VulnerableDriverBlocklistEnable') -and $hOn.Contains('AFUWINx64')) 'Error284 hint all on'
    $hOffLines = @(Format-Error284Hint $false 0 $false)
    $hOffStatus = ($hOffLines[0..2]) -join "`n"
    Assert-Result ($hOffStatus.Contains('已关闭') -and -not $hOffStatus.Contains('已开启') -and ($hOffLines -join "`n").Contains('未检测到常见反作弊或冲突驱动')) 'Error284 hint all off'
    $hDrv = (Format-Error284Hint $false 0 $false @('ACE-BOOT (开机常驻反作弊)', 'PawnIO (底层内核驱动)') 31) -join "`n"
    Assert-Result ($hDrv.Contains('检测到运行中 -> ACE-BOOT (开机常驻反作弊), PawnIO (底层内核驱动)') -and $hDrv.Contains('err 31') -and $hDrv.Contains('sc.exe config ACE-BOOT start= disabled')) 'Error284 hint active anti-cheat + err 31'
    $hNull = (Format-Error284Hint $null $null $null) -join "`n"
    Assert-Result ($hNull.Contains('未配置')) 'Error284 hint nulls'
    # 验证 Get-RunningKernelBlockers 识别规则（模拟 Win32_SystemDriver）。
    & {
        function Get-CimInstance {
            @(
                [pscustomobject]@{ Name='ACE-BOOT' },
                [pscustomobject]@{ Name='vgk' },
                [pscustomobject]@{ Name='HAWK' },
                [pscustomobject]@{ Name='PawnIO' },
                [pscustomobject]@{ Name='ntfs' }
            )
        }
        $found = @(Get-RunningKernelBlockers)
        Assert-Result ($found.Count -eq 4 -and $found.Contains('ACE-BOOT (开机常驻反作弊)') -and $found.Contains('vgk (反作弊)') -and $found.Contains('HAWK (底层内核驱动)') -and $found.Contains('PawnIO (底层内核驱动)')) 'Get-RunningKernelBlockers match'
    }
    # 回归测试：Angxun-X99-XD3 兼容 FID (X9XD3004) 备份/恢复放行、目标镜像严格校验与 V2.2 预检。
    & {
        $Cfg = Get-Content "$repo\Angxun-X99-XD3\board.json" -Raw -Encoding UTF8 | ConvertFrom-Json
        Assert-Result ($Cfg.PSObject.Properties['compatibleFids'] -and @($Cfg.compatibleFids) -contains 'X9XD3004') 'XD3 compatibleFids contains X9XD3004'
        $f3003 = Join-Path $root.FullName 'xd3_3003.bin'
        $f3004 = Join-Path $root.FullName 'xd3_3004.bin'
        $fUnk  = Join-Path $root.FullName 'xd3_unk.bin'
        [IO.File]::WriteAllBytes($f3003, [Text.Encoding]::ASCII.GetBytes('...X9XD3003...'))
        [IO.File]::WriteAllBytes($f3004, [Text.Encoding]::ASCII.GetBytes('...X9XD3004...'))
        [IO.File]::WriteAllBytes($fUnk,  [Text.Encoding]::ASCII.GetBytes('...UNKNOWN9...'))
        $yellowMsgs = New-Object 'System.Collections.Generic.List[string]'
        $redMsgs = New-Object 'System.Collections.Generic.List[string]'
        function Write-Host($Object, $ForegroundColor) {
            if ($ForegroundColor -eq 'Yellow') { [void]$yellowMsgs.Add([string]$Object) }
            elseif ($ForegroundColor -eq 'Red') { [void]$redMsgs.Add([string]$Object) }
        }
        $yellowMsgs.Clear(); $redMsgs.Clear()
        Confirm-BoardId $f3004 '当前 BIOS 备份' -AllowCompatible
        Assert-Result ($yellowMsgs.Count -eq 0 -and $redMsgs.Count -eq 0) 'XD3 V2.2 backup with -AllowCompatible emits no warnings'

        $yellowMsgs.Clear(); $redMsgs.Clear()
        Confirm-BoardId $f3004 '待恢复的本机备份' -AllowCompatible
        Assert-Result ($yellowMsgs.Count -eq 0 -and $redMsgs.Count -eq 0) 'XD3 V2.2 restore backup with -AllowCompatible emits no warnings'

        $yellowMsgs.Clear(); $redMsgs.Clear()
        Confirm-BoardId $f3004 '待刷 BIOS 镜像' -HighRisk
        Assert-Result ($redMsgs.Count -eq 1 -and $yellowMsgs.Count -eq 0) 'XD3 V2.2 target image without -AllowCompatible must still warn red'

        $yellowMsgs.Clear(); $redMsgs.Clear()
        Confirm-BoardId $fUnk '当前 BIOS 备份' -AllowCompatible
        Assert-Result ($yellowMsgs.Count -ge 1 -and ($yellowMsgs -join "`n").Contains('X9XD3003 / X9XD3004') -and $redMsgs.Count -eq 0) 'XD3 unknown backup warns yellow with compatible FID list'

        $BoardPrecheck = $Cfg
        $BoardPrecheck | Add-Member -NotePropertyName ExpectedSockets -NotePropertyValue $BoardPrecheck.sockets
        $BbProd = 'X99-XD3'; $BbVer = 'V2.2'; $BiosVer = '5.11'; $BiosDate = '2026-12-14'; $MemType = 'DDR3'; $SocketCount = 1
        . $riskBlock
        Assert-Result ($HwRiskLevel -eq 'OK') "Angxun-X99-XD3 V2.2 precheck expected OK, got $HwRiskLevel"
    }
    'PASS flash simulation'
} finally {
    Pop-Location
    if ($root.Parent.FullName -eq (Get-Item $env:TEMP).FullName -and $root.Name -match '^[0-9a-f-]{36}$') {
        Remove-Item -LiteralPath $root.FullName -Recurse -Force
    }
}
