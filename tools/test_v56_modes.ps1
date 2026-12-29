# 只运行脚本函数，所有系统写入入口均由内存模拟。
$ErrorActionPreference='Stop'
function Get-ScriptPart($name) {
    $raw = Get-Content (Join-Path $PSScriptRoot $name) -Encoding UTF8 -Raw
    $part = ($raw -split '#===PS===',2)[1]
    [void][scriptblock]::Create($part)
    return $part
}
$modeScript=Get-ScriptPart '性能模式切换.bat'
$oc=Get-ScriptPart '鸡血超频检测.bat'
$null=Get-ScriptPart '运行态诊断.bat'
$functions=($modeScript -split '# MAIN',2)[0]
. ([scriptblock]::Create($functions)) 'mock'
Add-Type -TypeDefinition $CSharp
$baseId='11111111-0000-0000-0000-111111111111'
$state=@{Active=$baseId; Mode=0; Fail=$false; Plans=@{}; Config=@{}}
$state.Plans[$baseId]='Original'
function Invoke-Power([string[]]$Options) {
    $a=$Options
    switch($a[0]) {
        '/getactivescheme' {return "$($state.Active) ($($state.Plans[$state.Active]))"}
        '/list' {return (($state.Plans.Keys | ForEach-Object { "$_ ($($state.Plans[$_]))" }) -join ' ')}
        '/duplicatescheme' {if ($a[1] -ne $baseId) {throw 'copy source'}; $state.Plans[$a[2]]='copy'}
        '/changename' {$state.Plans[$a[1]]=$a[2]}
        '/setacvalueindex' {
            if ($a[1] -eq $baseId -or $a.Count -ne 5) {throw 'wrong plan'}
            $state.Config[$a[3]]=$a[4]
        }
        '/setactive' {$state.Active=$a[1]}
        default {throw "unknown command $a"}
    }
}
function Read-Mode {return $state.Mode}
function Write-Mode([int]$value) {
    $state.Mode=$value
    if ($state.Fail) {$state.Fail=$false;throw 'test error'}
}
Set-SnowMode (Get-CurrentPlan) 0 1
if ($state.Mode -ne 1 -or $state.Config.PROCTHROTTLEMIN -ne '100' -or $state.Config.PERFDECTIME -ne '20' -or $state.Config.PERFINCTHRESHOLD -ne '5' -or $state.Config.PERFDECTHRESHOLD -ne '1') {throw 'game mode'}
$gameId=$state.Active
Set-SnowMode (Get-CurrentPlan) 1 2
if ($state.Mode -ne 2 -or $state.Config.PROCTHROTTLEMIN -ne '100' -or $state.Config.CPMINCORES -ne '100' -or $state.Config.PERFDECTIME -ne '10') {throw 'high mode'}
$highId=$state.Active
$state.Fail=$true
try {Set-SnowMode (Get-CurrentPlan) 2 0;throw 'failure not detected'} catch {if ("$_" -ne 'test error'){throw}}
if ($state.Mode -ne 2 -or $state.Active -ne $highId) {throw 'rollback'}
Set-SnowMode (Get-CurrentPlan) 2 1
if ($state.Active -ne $gameId -or $state.Plans.Count -ne 3) {throw 'reuse'}
Set-SnowMode (Get-CurrentPlan) 1 0
if ($state.Active -ne $baseId -or $state.Mode -ne 0) {throw 'restore'}
$reportLines = [Collections.Generic.List[string]]::new()
function Add-Line($line,$color) { $reportLines.Add($line) }
function Get-U32([byte[]]$data,$off) {return [BitConverter]::ToUInt32($data,$off)}
function Get-U16([byte[]]$data,$off) {return [BitConverter]::ToUInt16($data,$off)}
$section=$oc.Substring($oc.IndexOf('if ($null -ne $perf) {'),$oc.IndexOf('# 4. Summary')-$oc.IndexOf('if ($null -ne $perf) {'))
$perf=New-Object byte[] 224
[BitConverter]::GetBytes(0x31504653).CopyTo($perf,0)
$perf[4]=1; $perf[16]=1; $perf[20]=2; $perf[24]=3; $perf[200]=30; $perf[201]=24
$Issues=[Collections.Generic.List[string]]::new()
& ([scriptblock]::Create($section))
if ($Issues.Count -or !($reportLines -match 'ReadyToBoot.*Ring=24\.\.30x')) {throw 'snapshot'}
$perf[25]=1; $perf[116]=123; $perf[120]=123; $perf[124]=122
& ([scriptblock]::Create($section))
if ($Issues.Count -ne 1 -or !($reportLines -match 'PP0 601.*ReadyToBoot=0000007A')) {throw '601 snapshot'}
$Issues.Clear()
$perf[25]=0
$perf[24]=63
& ([scriptblock]::Create($section))
if ($Issues.Count -ne 4) {throw 'mismatch reporting'}
$Issues.Clear()
$perf[24]=19; $perf[25]=26; $perf[103]=128
& ([scriptblock]::Create($section))
if ($Issues.Count -ne 1 -or !($Issues[0] -match '仅 1AF') -or !($reportLines -match 'EndOfDxe.*=1 倍率')) {throw 'RC4 bit-only mismatch'}
$perf[176]=38
$Issues.Clear()
& ([scriptblock]::Create($section))
if ($Issues.Count -ne 1 -or $Issues[0] -match '仅 1AF') {throw 'RC4 ratio mismatch'}
Write-Output 'PASS: modes, restore, reuse, rollback, report, parser'
