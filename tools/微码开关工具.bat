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

$Utf8NoBom      = New-Object System.Text.UTF8Encoding($false)
$AclSectionsOGA = [System.Security.AccessControl.AccessControlSections]::Owner -bor
                  [System.Security.AccessControl.AccessControlSections]::Group -bor
                  [System.Security.AccessControl.AccessControlSections]::Access
$AclSectionsGA  = [System.Security.AccessControl.AccessControlSections]::Group -bor
                  [System.Security.AccessControl.AccessControlSections]::Access
$AdminSid       = 'S-1-5-32-544'
$TrustedInstSid = 'S-1-5-80-956008885-3418522649-1831038044-1853292631-2271478464'
$LogDir         = Join-Path $WorkDir '日志'
$LogFile        = Join-Path $LogDir '微码开关日志.txt'

function Write-LogLine {
    param([string]$Text, [string]$Color = '')
    if ([string]::IsNullOrEmpty($Color)) {
        Write-Host $Text
    } else {
        Write-Host $Text -ForegroundColor $Color
    }
    try {
        if (-not (Test-Path -LiteralPath $LogDir)) {
            $null = New-Item -ItemType Directory -Path $LogDir -Force -ErrorAction Stop
        }
        $stamp = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
        [IO.File]::AppendAllText($LogFile, "[$stamp] $Text`r`n", $Utf8NoBom)
    } catch {}
}

function Enable-ProcessPrivilege {
    param([string]$Name)
    try {
        if (-not ('SnowMod.TokenPrivilege' -as [type])) {
            $src = @'
using System;
using System.Runtime.InteropServices;

namespace SnowMod {
    public static class TokenPrivilege {
        private const uint TOKEN_ADJUST_PRIVILEGES = 0x0020;
        private const uint TOKEN_QUERY = 0x0008;
        private const uint SE_PRIVILEGE_ENABLED = 0x00000002;
        private const int ERROR_SUCCESS = 0;

        [StructLayout(LayoutKind.Sequential)]
        private struct LUID {
            public uint LowPart;
            public int HighPart;
        }

        [StructLayout(LayoutKind.Sequential)]
        private struct TOKEN_PRIVILEGES {
            public uint PrivilegeCount;
            public LUID Luid;
            public uint Attributes;
        }

        [DllImport("kernel32.dll")]
        private static extern IntPtr GetCurrentProcess();

        [DllImport("kernel32.dll", SetLastError = true)]
        private static extern bool CloseHandle(IntPtr hObject);

        [DllImport("advapi32.dll", SetLastError = true)]
        private static extern bool OpenProcessToken(IntPtr ProcessHandle, uint DesiredAccess, out IntPtr TokenHandle);

        [DllImport("advapi32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
        private static extern bool LookupPrivilegeValueW(string lpSystemName, string lpName, out LUID lpLuid);

        [DllImport("advapi32.dll", SetLastError = true)]
        private static extern bool AdjustTokenPrivileges(
            IntPtr TokenHandle,
            bool DisableAllPrivileges,
            ref TOKEN_PRIVILEGES NewState,
            uint BufferLength,
            IntPtr PreviousState,
            IntPtr ReturnLength
        );

        public static bool Enable(string name) {
            IntPtr hToken = IntPtr.Zero;
            try {
                if (!OpenProcessToken(GetCurrentProcess(), TOKEN_ADJUST_PRIVILEGES | TOKEN_QUERY, out hToken)) {
                    return false;
                }
                LUID luid;
                if (!LookupPrivilegeValueW(null, name, out luid)) {
                    return false;
                }
                TOKEN_PRIVILEGES tp = new TOKEN_PRIVILEGES();
                tp.PrivilegeCount = 1;
                tp.Luid = luid;
                tp.Attributes = SE_PRIVILEGE_ENABLED;
                if (!AdjustTokenPrivileges(hToken, false, ref tp, 0, IntPtr.Zero, IntPtr.Zero)) {
                    return false;
                }
                return Marshal.GetLastWin32Error() == ERROR_SUCCESS;
            } finally {
                if (hToken != IntPtr.Zero) {
                    CloseHandle(hToken);
                }
            }
        }
    }
}
'@
            Add-Type -TypeDefinition $src -Language CSharp -ErrorAction Stop | Out-Null
        }
        return [SnowMod.TokenPrivilege]::Enable($Name)
    } catch {
        return $false
    }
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

function Get-DllAclInfo {
    param([string]$Path)
    $sec = (Get-Item -LiteralPath $Path -Force -ErrorAction Stop).GetAccessControl($AclSectionsOGA)
    $sddl = $sec.GetSecurityDescriptorSddlForm($AclSectionsOGA)
    $ownerSid = $sec.GetOwner([System.Security.Principal.SecurityIdentifier]).Value
    $ownerName = $ownerSid
    try {
        $ownerName = $sec.GetOwner([System.Security.Principal.NTAccount]).Value
    } catch {}
    $groupSid = $sec.GetGroup([System.Security.Principal.SecurityIdentifier]).Value
    return [pscustomobject]@{
        Sddl      = $sddl
        OwnerSid  = $ownerSid
        OwnerName = $ownerName
        GroupSid  = $groupSid
    }
}

function Save-SystemDllAcl {
    param([string]$Path, [string]$BackupDir)
    $info = Get-DllAclInfo -Path $Path
    if ([string]::IsNullOrWhiteSpace($info.Sddl)) { throw 'ACL snapshot is empty' }
    if (-not (Test-Path -LiteralPath $BackupDir)) {
        $null = New-Item -ItemType Directory -Path $BackupDir -Force -ErrorAction Stop
    }
    $snapshotPath = Join-Path $BackupDir 'mcupdate_GenuineIntel.dll.acl.txt'
    if (Test-Path -LiteralPath $snapshotPath) {
        $existing = [IO.File]::ReadAllText($snapshotPath, $Utf8NoBom).Trim()
        if ($existing -cne $info.Sddl) {
            $stamp = (Get-Date).ToString('yyyyMMdd-HHmmss')
            $archivePath = Join-Path $BackupDir ("mcupdate_GenuineIntel.dll.acl.$stamp.bak.txt")
            Copy-Item -LiteralPath $snapshotPath -Destination $archivePath -Force -ErrorAction Stop
            Write-LogLine ('  已归档旧 ACL 快照: ' + $archivePath) 'DarkGray'
        }
    }
    [IO.File]::WriteAllText($snapshotPath, $info.Sddl, $Utf8NoBom)
    if ([IO.File]::ReadAllText($snapshotPath, $Utf8NoBom) -cne $info.Sddl) {
        throw 'ACL snapshot read-back mismatch'
    }
    Write-LogLine ('  原始所有者: ' + $info.OwnerName + ' (' + $info.OwnerSid + ')') 'Gray'
    Write-LogLine ('  原始 ACL 快照已保存: ' + $snapshotPath) 'Gray'
    return [pscustomobject]@{
        Sddl      = $info.Sddl
        OwnerSid  = $info.OwnerSid
        OwnerName = $info.OwnerName
        GroupSid  = $info.GroupSid
        Path      = $snapshotPath
    }
}

function Invoke-AclCommand {
    param([string]$Exe, [string[]]$Arguments)
    $exeName = [IO.Path]::GetFileName($Exe)
    try {
        if (-not (Test-Path -LiteralPath $Exe -PathType Leaf)) {
            Write-LogLine ('[错误] 未找到命令: ' + $Exe) 'Red'
            return [pscustomobject]@{ Ok = $false; ExitCode = -1; Output = @() }
        }
        # PowerShell 5.1 may wrap native stderr in ErrorRecords; preserve both streams.
        $global:LASTEXITCODE = 0
        $ErrorActionPreference = 'Continue'
        $output = @(& $Exe @Arguments 2>&1)
        $code = $LASTEXITCODE
        foreach ($line in $output) {
            Write-LogLine ('  ' + [string]$line)
        }
        Write-LogLine ('  ' + $exeName + ' exit=' + $code) 'Gray'
        if ($code -ne 0 -and $output.Count -eq 0) {
            Write-LogLine ('  [提示] ' + $exeName + ' 返回 exit=' + $code + ' 且无任何输出（可能被安全软件或系统策略拦截）') 'Yellow'
        }
        return [pscustomobject]@{ Ok = ($code -eq 0); ExitCode = $code; Output = $output }
    } catch {
        Write-LogLine ('[错误] 执行 ' + $exeName + ' 失败: ' + $_.Exception.Message) 'Red'
        return [pscustomobject]@{ Ok = $false; ExitCode = -1; Output = @($_.Exception.Message) }
    }
}

function Grant-DllAdminDaclDotNet {
    param([string]$Path)
    $dacl = (Get-Item -LiteralPath $Path -Force -ErrorAction Stop).GetAccessControl(
        [System.Security.AccessControl.AccessControlSections]::Access
    )
    $rule = New-Object System.Security.AccessControl.FileSystemAccessRule(
        (New-Object System.Security.Principal.SecurityIdentifier($AdminSid)),
        [System.Security.AccessControl.FileSystemRights]::FullControl,
        [System.Security.AccessControl.AccessControlType]::Allow
    )
    $dacl.AddAccessRule($rule)
    [IO.File]::SetAccessControl($Path, $dacl)
}

function Restore-SystemDllAcl {
    param([string]$Path, [object]$Snapshot, [string]$Sys32Dir = $Sys32)
    try {
        if ($null -eq $Snapshot -or [string]::IsNullOrWhiteSpace($Snapshot.Sddl)) {
            throw 'Missing original ACL snapshot'
        }
        $cur = Get-DllAclInfo -Path $Path
        if ($cur.Sddl -ceq $Snapshot.Sddl) {
            Write-LogLine '  [已验证] 原始所有者和 ACL 与快照一致。' 'Green'
            return $true
        }

        $dotnetOk = $false
        try {
            if ($cur.OwnerSid -ne $Snapshot.OwnerSid) {
                $null = Enable-ProcessPrivilege 'SeRestorePrivilege'
                $null = Enable-ProcessPrivilege 'SeTakeOwnershipPrivilege'
            }
            $sec = New-Object System.Security.AccessControl.FileSecurity
            $sec.SetSecurityDescriptorSddlForm($Snapshot.Sddl, $AclSectionsOGA)
            [IO.File]::SetAccessControl($Path, $sec)
            $dotnetOk = $true
        } catch {
            Write-LogLine ('  [提示] .NET 原子还原 ACL 失败，尝试回退分步还原: ' + $_.Exception.Message) 'Yellow'
        }

        if (-not $dotnetOk) {
            $gaSec = New-Object System.Security.AccessControl.FileSecurity
            $gaSec.SetSecurityDescriptorSddlForm($Snapshot.Sddl, $AclSectionsGA)
            [IO.File]::SetAccessControl($Path, $gaSec)
            $curAfterGa = Get-DllAclInfo -Path $Path
            if ($curAfterGa.OwnerSid -ne $Snapshot.OwnerSid) {
                $ownerTarget = if ($Snapshot.OwnerSid -eq $TrustedInstSid) {
                    'NT SERVICE\TrustedInstaller'
                } else {
                    '*' + $Snapshot.OwnerSid
                }
                $icRes = Invoke-AclCommand -Exe (Join-Path $Sys32Dir 'icacls.exe') -Arguments @($Path, '/setowner', $ownerTarget)
                if (-not $icRes.Ok) {
                    throw ('icacls /setowner failed (exit=' + $icRes.ExitCode + ')')
                }
            }
        }

        $post = Get-DllAclInfo -Path $Path
        if ($post.Sddl -cne $Snapshot.Sddl) {
            Write-LogLine ('  期望 SDDL: ' + $Snapshot.Sddl) 'Yellow'
            Write-LogLine ('  实际 SDDL: ' + $post.Sddl) 'Yellow'
            throw 'Original ACL owner/group/DACL read-back mismatch'
        }
        Write-LogLine ('  [已验证] 原始所有者和 ACL 已按快照精准还原。 (Owner=' + $post.OwnerName + ')') 'Green'
        return $true
    } catch {
        Write-LogLine ('[严重警告] 原始 ACL 还原或回读失败: ' + $_.Exception.Message) 'Red'
        if ($null -ne $Snapshot) { Write-LogLine ('  原始 ACL 快照: ' + $Snapshot.Path) 'Yellow' }
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        Write-LogLine '  请勿重启；请先核对并恢复原始系统文件权限。' 'Red'
        return $false
    }
}

function Grant-SystemDllWriteAccess {
    param([string]$Path, [object]$Snapshot, [string]$Sys32Dir = $Sys32)
    $ok = $false
    try {
        if ($null -eq $Snapshot) { throw 'Missing original ACL snapshot' }

        # Step 1: Ownership
        $cur = Get-DllAclInfo -Path $Path
        if ($cur.OwnerSid -eq $AdminSid) {
            Write-LogLine '  当前所有者已是 BUILTIN\Administrators，跳过 takeown。' 'Gray'
        } else {
            $null = Invoke-AclCommand -Exe (Join-Path $Sys32Dir 'takeown.exe') -Arguments @('/f', $Path, '/a')
            if ((Get-DllAclInfo -Path $Path).OwnerSid -ne $AdminSid) {
                Write-LogLine '  [提示] takeown 未能切换所有权，尝试使用 .NET + SeTakeOwnershipPrivilege 兜底...' 'Yellow'
                $null = Enable-ProcessPrivilege 'SeTakeOwnershipPrivilege'
                $null = Enable-ProcessPrivilege 'SeRestorePrivilege'
                $ownerSec = New-Object System.Security.AccessControl.FileSecurity
                $ownerSec.SetOwner((New-Object System.Security.Principal.SecurityIdentifier($AdminSid)))
                [IO.File]::SetAccessControl($Path, $ownerSec)
                if ((Get-DllAclInfo -Path $Path).OwnerSid -ne $AdminSid) {
                    throw 'Failed to set owner to BUILTIN\Administrators'
                }
                Write-LogLine '  已通过 .NET API 将所有者切换为 BUILTIN\Administrators。' 'Gray'
            }
        }

        # Step 2: DACL Grant (Administrators:F) — .NET primary, icacls fallback
        $grantOk = $false
        try {
            Grant-DllAdminDaclDotNet -Path $Path
            Write-LogLine '  已通过 .NET ACL API 授予 Administrators 完全控制权限。' 'Gray'
            $grantOk = $true
        } catch {
            Write-LogLine ('  [提示] .NET 授权失败，回退 icacls.exe: ' + $_.Exception.Message) 'Yellow'
        }
        if (-not $grantOk) {
            $icRes = Invoke-AclCommand -Exe (Join-Path $Sys32Dir 'icacls.exe') -Arguments @($Path, '/grant', '*S-1-5-32-544:F')
            if (-not $icRes.Ok) {
                throw ('icacls /grant failed (exit=' + $icRes.ExitCode + ')')
            }
        }
        $ok = $true
    } catch {
        Write-LogLine ('[错误] 无法取得写入权限，已停止文件替换: ' + $_.Exception.Message) 'Red'
    } finally {
        if (-not $ok) { $null = Restore-SystemDllAcl -Path $Path -Snapshot $Snapshot -Sys32Dir $Sys32Dir }
    }
    return $ok
}

function Invoke-WriteAccessSelfTest {
    param([string]$Path, [string]$BackupDir)
    Write-LogLine ''
    Write-LogLine '[自检模式] 仅测试 ACL 授权、独占写句柄探测与快照还原（不修改任何文件内容）' 'Cyan'
    $beforeHash = (Get-FileHash -LiteralPath $Path -Algorithm SHA256 -ErrorAction Stop).Hash
    $info = Get-DllAclInfo -Path $Path
    Write-LogLine ('  目标文件 : ' + $Path) 'Gray'
    Write-LogLine ('  SHA256   : ' + $beforeHash) 'Gray'
    Write-LogLine ('  Owner    : ' + $info.OwnerName + ' (' + $info.OwnerSid + ')') 'Gray'
    Write-LogLine ('  Group    : ' + $info.GroupSid) 'Gray'
    Write-LogLine ('  SDDL     : ' + $info.Sddl) 'Gray'

    $snapshot = $null
    try {
        $snapshot = Save-SystemDllAcl -Path $Path -BackupDir $BackupDir
    } catch {
        Write-LogLine ('[失败] 无法保存原始 ACL 快照: ' + $_.Exception.Message) 'Red'
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        return $false
    }

    $grantOk = Grant-SystemDllWriteAccess -Path $Path -Snapshot $snapshot
    if (-not $grantOk) {
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        return $false
    }

    $handleOk = $false
    $aclOk = $false
    try {
        $fs = [IO.File]::Open($Path, [IO.FileMode]::Open, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
        $fs.Dispose()
        Write-LogLine '  [通过] 独占读写句柄探测成功（未写入任何字节）。' 'Green'
        $handleOk = $true
    } catch {
        Write-LogLine ('  [失败] 打开独占读写句柄失败: ' + $_.Exception.Message) 'Red'
    } finally {
        $aclOk = Restore-SystemDllAcl -Path $Path -Snapshot $snapshot
    }

    $afterHash = (Get-FileHash -LiteralPath $Path -Algorithm SHA256 -ErrorAction Stop).Hash
    $hashOk = ($beforeHash -eq $afterHash)
    if (-not $hashOk) {
        Write-LogLine '[严重警告] 自检前后文件 SHA256 不一致！' 'Red'
    }

    Write-LogLine ''
    if ($handleOk -and $aclOk -and $hashOk) {
        Write-LogLine '[自检结果] 通过：当前环境可安全执行微码切换与 ACL 精确还原。' 'Green'
        Write-LogLine ('  运行日志: ' + $LogFile) 'Gray'
        return $true
    } else {
        Write-LogLine '[自检结果] 未完全通过，请查看上方提示与日志文件。' 'Red'
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        return $false
    }
}

$Sys32    = Join-Path $env:SystemRoot 'System32'
$IntelDll = Join-Path $Sys32 'mcupdate_GenuineIntel.dll'
$AmdDll   = Join-Path $Sys32 'mcupdate_AuthenticAMD.dll'
$SysBak   = Join-Path $Sys32 'mcupdate_GenuineIntel.dll.intel_orig'
$BakDir    = Join-Path $WorkDir '本机备份'
$KitBak    = Join-Path $BakDir 'mcupdate_GenuineIntel.dll.intel_orig'
$LegacyBak = Join-Path (Join-Path $WorkDir '备份') 'mcupdate_GenuineIntel.dll.intel_orig'
$OldBak    = Join-Path (Join-Path $WorkDir 'bak') 'mcupdate_GenuineIntel.dll.intel_orig'

$Sep = '================================================================'
Write-LogLine $Sep 'Cyan'
Write-LogLine '  SnowMod X99 Windows 10/11 微码安全旁路开关' 'White'
Write-LogLine '  原理：使用微软签名 mcupdate_AuthenticAMD.dll 原位替换' 'DarkCyan'
Write-LogLine $Sep 'Cyan'
Write-LogLine ''

if (-not (Test-Path -LiteralPath $IntelDll)) {
    Write-LogLine ('[错误] 未找到 "' + $IntelDll + '"！') 'Red'
    Write-LogLine '请勿重启，直到恢复有效的微软签名微码 DLL。' 'Red'
    Wait-KeyExit 1
}
if (-not (Test-Path -LiteralPath $AmdDll)) {
    Write-LogLine ('[错误] 未找到 "' + $AmdDll + '"，无法执行微软签名替换。') 'Red'
    Wait-KeyExit 1
}

$IntelHash  = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256).Hash
$AmdHash    = (Get-FileHash -LiteralPath $AmdDll -Algorithm SHA256).Hash
$IsBypassed = ($IntelHash -eq $AmdHash)

if (-not $IsBypassed) {
    Write-LogLine '[当前状态]' 'Cyan'
    Write-LogLine '  官方 Intel 微码生效中（部分系统会阻止 0x306F2 全核鸡血解锁）' 'Yellow'
    Write-LogLine ''
    Write-LogLine '  [建议] 请先用 CPU-Z / HWiNFO 确认全核鸡血是否已生效：' 'Cyan'
    Write-LogLine '         已生效则无需运行本开关（开启旁路可能导致内存延迟增加约 11~12 ns）；' 'Cyan'
    Write-LogLine '         仅当进系统后鸡血未生效时，再输入 Y 或 YES 启用微码旁路。' 'Cyan'
    Write-LogLine '         也可输入 T 仅测试写权限与 ACL 还原（不改动任何文件内容）。' 'DarkCyan'
    Write-LogLine ''
    $Choice = (Read-Input '输入 Y/YES 启用旁路，输入 T 仅自检写权限，其他输入取消退出').ToUpperInvariant()
    if ($Choice -eq 'T') {
        $testOk = Invoke-WriteAccessSelfTest -Path $IntelDll -BackupDir $BakDir
        Wait-KeyExit ($(if ($testOk) { 0 } else { 1 }))
    }
    if ($Choice -notin 'Y', 'YES') {
        Write-LogLine '已取消操作。' 'DarkYellow'
        Wait-KeyExit 0
    }

    Write-LogLine ''
    Write-LogLine '[1/4] 正在备份原版 Intel 微码 DLL...' 'Cyan'
    if (-not (Test-MicrosoftSignedFile -Path $AmdDll)) {
        Write-LogLine ('[错误] "' + $AmdDll + '" 未通过微软有效签名校验，已中止操作。') 'Red'
        Wait-KeyExit 1
    }
    if (-not (Test-ValidIntelMicrocodeBackup -Path $IntelDll -AmdHash $AmdHash)) {
        Write-LogLine ('[错误] 当前 "' + $IntelDll + '" 未通过微软有效签名/非 AMD 校验，已中止备份。') 'Red'
        Wait-KeyExit 1
    }
    $stampNow = (Get-Date).ToString('yyyyMMdd-HHmmss')
    try {
        if (-not (Test-Path -LiteralPath $BakDir)) {
            $null = New-Item -ItemType Directory -Path $BakDir -Force
        }
        if (-not (Test-Path -LiteralPath $SysBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $SysBak -Force -ErrorAction Stop
        } else {
            $sysBakHash = (Get-FileHash -LiteralPath $SysBak -Algorithm SHA256 -ErrorAction Stop).Hash
            if ($sysBakHash -ne $IntelHash) {
                Write-LogLine '  [提示] 检测到当前原版 Intel 微码 DLL 与旧备份不同（可能因 Windows Update 更新），正在归档旧备份并刷新...' 'Yellow'
                try {
                    $archSys = Join-Path $BakDir ("mcupdate_GenuineIntel.dll.intel_orig.$stampNow.old")
                    Copy-Item -LiteralPath $SysBak -Destination $archSys -Force -ErrorAction Stop
                    Write-LogLine ('  已归档旧 System32 备份: ' + $archSys) 'DarkGray'
                } catch {
                    Write-LogLine ('  [警告] 归档旧备份到本地目录失败: ' + $_.Exception.Message) 'Yellow'
                }
                Copy-Item -LiteralPath $IntelDll -Destination $SysBak -Force -ErrorAction Stop
            }
        }
    } catch {
        Write-LogLine ('[警告] 创建或刷新 System32 备份失败: ' + $_.Exception.Message) 'Yellow'
    }
    try {
        if (-not (Test-Path -LiteralPath $KitBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $KitBak -Force -ErrorAction Stop
        } else {
            $kitBakHash = (Get-FileHash -LiteralPath $KitBak -Algorithm SHA256 -ErrorAction Stop).Hash
            if ($kitBakHash -ne $IntelHash) {
                try {
                    $archKit = Join-Path $BakDir ("mcupdate_GenuineIntel.dll.kit.$stampNow.old")
                    Copy-Item -LiteralPath $KitBak -Destination $archKit -Force -ErrorAction Stop
                } catch {}
                Copy-Item -LiteralPath $IntelDll -Destination $KitBak -Force -ErrorAction Stop
            }
        }
    } catch {
        Write-LogLine ('[警告] 写入本地备份目录失败（不影响 System32 备份）: ' + $_.Exception.Message) 'Yellow'
    }
    if (-not (Test-ValidIntelMicrocodeBackup -Path $SysBak -AmdHash $AmdHash)) {
        Write-LogLine '[错误] System32 备份缺失或未通过微软签名/非 AMD 校验，已中止操作。' 'Red'
        Wait-KeyExit 1
    }
    try {
        if ((Get-FileHash -LiteralPath $SysBak -Algorithm SHA256 -ErrorAction Stop).Hash -ne $IntelHash) {
            throw 'System32 backup does not match current Intel DLL'
        }
    } catch {
        Write-LogLine ('[错误] 已有备份不能用于当前版本回滚，已中止: ' + $_.Exception.Message) 'Red'
        Wait-KeyExit 1
    }
    Write-LogLine ('  备份已保存并校验: ' + $SysBak) 'Green'

    Write-LogLine '[2/4] 正在临时获取管理员写入权限...' 'Cyan'
    $AclSnapshot = $null
    try {
        $AclSnapshot = Save-SystemDllAcl -Path $IntelDll -BackupDir $BakDir
    } catch {
        Write-LogLine ('[错误] 未能保存原始 ACL，操作已中止: ' + $_.Exception.Message) 'Red'
        Wait-KeyExit 1
    }
    if (-not (Grant-SystemDllWriteAccess -Path $IntelDll -Snapshot $AclSnapshot)) {
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        Wait-KeyExit 1
    }

    Write-LogLine '[3/4] 正在原位替换为微软签名 AMD 占位模块...' 'Cyan'
    $CopyOk = $false
    try {
        Copy-Item -LiteralPath $AmdDll -Destination $IntelDll -Force -ErrorAction Stop
        $NewHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256 -ErrorAction Stop).Hash
        if ($NewHash -ne $AmdHash) {
            throw "SHA256 mismatch after copy ($NewHash != $AmdHash)"
        }
        $CopyOk = $true
    } catch {
        Write-LogLine ('[错误] 原位替换或校验失败: ' + $_.Exception.Message) 'Red'
        Write-LogLine '  正在尝试从 System32 备份回滚...' 'Yellow'
        try {
            Copy-Item -LiteralPath $SysBak -Destination $IntelDll -Force -ErrorAction Stop
            $RbHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256 -ErrorAction Stop).Hash
            if ($RbHash -eq $IntelHash) {
                Write-LogLine '  [已回滚] 原版 Intel 微码 DLL 已恢复一致。' 'Green'
            } else {
                Write-LogLine '  [严重警告] 回滚后哈希不一致！请勿重启并手动检查 System32。' 'Red'
            }
        } catch {
            Write-LogLine ('  [严重警告] 回滚失败！请勿重启并手动恢复 "' + $SysBak + '": ' + $_.Exception.Message) 'Red'
        }
    } finally {
        Write-LogLine '[4/4] 正在还原原始所有者与 ACL...' 'Cyan'
        $AclOk = Restore-SystemDllAcl -Path $IntelDll -Snapshot $AclSnapshot
    }
    if (-not $CopyOk) {
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        Wait-KeyExit 1
    }
    if (-not $AclOk) {
        Write-LogLine ''
        Write-LogLine $Sep 'Yellow'
        Write-LogLine '  [部分成功] 微码 DLL 已完成替换并通过 SHA256 校验，' 'Yellow'
        Write-LogLine '  但原始所有者/ACL 还原未与快照完全一致。' 'Yellow'
        Write-LogLine ('  请先根据快照恢复权限后再重启: ' + $AclSnapshot.Path) 'Yellow'
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        Write-LogLine $Sep 'Yellow'
        Wait-KeyExit 1
    }

    Write-LogLine ''
    Write-LogLine $Sep 'Green'
    Write-LogLine '  [成功] 微码安全旁路已启用！' 'Green'
    Write-LogLine '  请重启 Windows 使 Haswell-EP 全核鸡血正式生效。' 'White'
    Write-LogLine '  提示：随时可再次运行本工具查看状态或恢复原版微码。' 'Yellow'
    Write-LogLine ('  运行日志: ' + $LogFile) 'Gray'
    Write-LogLine $Sep 'Green'
    Wait-KeyExit 0
} else {
    Write-LogLine '[当前状态]' 'Cyan'
    Write-LogLine '  全核鸡血微码旁路已启用（已使用微软签名占位模块）' 'Green'
    Write-LogLine ''
    $Choice = (Read-Input '输入 R 恢复官方原版 Intel 微码，输入 T 仅自检写权限，直接回车退出').ToUpperInvariant()
    if ($Choice -eq 'T') {
        $testOk = Invoke-WriteAccessSelfTest -Path $IntelDll -BackupDir $BakDir
        Wait-KeyExit ($(if ($testOk) { 0 } else { 1 }))
    }
    if ($Choice -ne 'R') {
        Write-LogLine '保持当前旁路状态并退出。' 'DarkYellow'
        Wait-KeyExit 0
    }

    $RestoreSrc = $null
    if (Test-Path -LiteralPath $SysBak) {
        $RestoreSrc = $SysBak
    } elseif (Test-Path -LiteralPath $KitBak) {
        $RestoreSrc = $KitBak
        Write-LogLine '[提示] 未找到 System32 备份，将使用本地 本机备份\ 目录副本（请确认与当前系统版本匹配）。' 'Yellow'
    } elseif (Test-Path -LiteralPath $LegacyBak) {
        $RestoreSrc = $LegacyBak
        Write-LogLine '[提示] 未找到 System32/本机备份\ 副本，将使用旧版 备份\ 目录副本（请确认与当前系统版本匹配）。' 'Yellow'
    } elseif (Test-Path -LiteralPath $OldBak) {
        $RestoreSrc = $OldBak
        Write-LogLine '[提示] 未找到 System32/本机备份\/备份\ 副本，将使用 bak\ 目录旧副本（请确认与当前系统版本匹配）。' 'Yellow'
    }
    if ($null -eq $RestoreSrc) {
        Write-LogLine '[错误] 在 System32、本机备份\、备份\ 和 bak\ 中均未找到原版微码备份！' 'Red'
        Wait-KeyExit 1
    }
    if (-not (Test-ValidIntelMicrocodeBackup -Path $RestoreSrc -AmdHash $AmdHash)) {
        Write-LogLine ('[错误] 备份文件未通过完整性校验（微软有效签名且非 AMD 占位）: "' + $RestoreSrc + '"') 'Red'
        Write-LogLine '  已拒绝覆写 System32\mcupdate_GenuineIntel.dll，请先获取匹配当前系统的原版 DLL。' 'Red'
        Wait-KeyExit 1
    }
    $SrcHash = (Get-FileHash -LiteralPath $RestoreSrc -Algorithm SHA256 -ErrorAction Stop).Hash

    Write-LogLine ''
    Write-LogLine '正在恢复原版 Intel 微码...' 'Cyan'
    Write-LogLine ('  备份来源: "' + $RestoreSrc + '"') 'Gray'
    $AclSnapshot = $null
    try {
        $AclSnapshot = Save-SystemDllAcl -Path $IntelDll -BackupDir $BakDir
    } catch {
        Write-LogLine ('[错误] 未能保存原始 ACL，操作已中止: ' + $_.Exception.Message) 'Red'
        Wait-KeyExit 1
    }
    if (-not (Grant-SystemDllWriteAccess -Path $IntelDll -Snapshot $AclSnapshot)) {
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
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
        Write-LogLine ('[错误] 恢复或回读校验失败: ' + $_.Exception.Message) 'Red'
        Write-LogLine '  正在尝试回滚为微软签名 AMD 占位模块以防留下损坏 DLL...' 'Yellow'
        try {
            Copy-Item -LiteralPath $AmdDll -Destination $IntelDll -Force -ErrorAction Stop
            $RbHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256 -ErrorAction Stop).Hash
            if ($RbHash -eq $AmdHash) {
                Write-LogLine '  [已回滚] 保持原旁路占位模块完整。' 'Green'
            } else {
                Write-LogLine '  [严重警告] 回滚后哈希不一致！请勿重启并手动检查 System32。' 'Red'
            }
        } catch {
            Write-LogLine ('  [严重警告] 回滚失败！请勿重启并手动恢复: ' + $_.Exception.Message) 'Red'
        }
    } finally {
        $AclOk = Restore-SystemDllAcl -Path $IntelDll -Snapshot $AclSnapshot
    }
    if (-not $RestoreOk) {
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        Wait-KeyExit 1
    }
    if (-not $AclOk) {
        Write-LogLine ''
        Write-LogLine $Sep 'Yellow'
        Write-LogLine '  [部分成功] 官方原版 Intel 微码已还原并通过 SHA256 校验，' 'Yellow'
        Write-LogLine '  但原始所有者/ACL 还原未与快照完全一致。' 'Yellow'
        Write-LogLine ('  请先根据快照恢复权限后再重启: ' + $AclSnapshot.Path) 'Yellow'
        Write-LogLine ('  运行日志: ' + $LogFile) 'Yellow'
        Write-LogLine $Sep 'Yellow'
        Wait-KeyExit 1
    }

    Write-LogLine ''
    Write-LogLine $Sep 'Green'
    Write-LogLine '  [成功] 已还原官方原版 Intel 微码（已通过签名与 SHA256 校验），重启后生效。' 'Green'
    Write-LogLine ('  运行日志: ' + $LogFile) 'Gray'
    Write-LogLine $Sep 'Green'
    Wait-KeyExit 0
}
