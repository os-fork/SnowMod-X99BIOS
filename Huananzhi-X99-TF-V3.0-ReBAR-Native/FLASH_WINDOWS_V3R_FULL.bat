@echo off
chcp 65001 >nul
setlocal EnableExtensions
title X99-TF V3.0 - Full 16MB Flash V3R

rem ---------- elevate ----------
fltmc >nul 2>&1
if errorlevel 1 (
    echo 正在请求管理员权限... Requesting administrator privileges...
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

cd /d "%~dp0"
cls
echo ====================================================================
echo   华南金牌 X99-TF V3.0 - 整片刷写 V3R 16MB FD 加 ME 加 BIOS
echo   HUANANZHI X99-TF V3.0 - Full 16MB Flash, V3R
echo   镜像 Image: TFZH_V3R.ROM / TFZH_V3R_DEF.ROM  V3.0 稳定基底 加 原生 ReBAR
echo ====================================================================

echo [请选择刷写版本 / Select Firmware Variant]
echo   [1] 甜点默认版 / Sweet-spot Defaults (TFZH_V3R.ROM)
echo       默认关闭 CSM、开启 Above 4G/ReBAR 及鸡血/C-State/ASPM 调优（现代 UEFI 显卡推荐）
echo   [2] 原版默认版 / Stock Defaults      (TFZH_V3R_DEF.ROM)
echo       保持原厂默认设置（老显卡/无 GOP 兼容防黑屏，保留全部魔改功能与菜单解锁）
echo.
set "VARIANT="
set /p "VARIANT=请输入选项编号 [1/2] (其他键退出): "
if "%VARIANT%"=="1" (
    set "TARGET_IMG=TFZH_V3R.ROM"
) else if "%VARIANT%"=="2" (
    set "TARGET_IMG=TFZH_V3R_DEF.ROM"
) else (
    echo 已取消或无效选项 / Cancelled or invalid selection.
    goto :end
)
echo 已选择镜像 / Selected image: %TARGET_IMG%
echo.
echo.

rem ---------- required files ----------
set "MISSING="
for %%F in (%TARGET_IMG% fptw64.exe fparts.txt idrvdll32e.DLL pmxdll32e.DLL) do if not exist "%%F" (
    echo [错误 ERROR] 缺少必要文件 / Missing required file: %%F
    set "MISSING=1"
)
if defined MISSING (
    echo 请确保解压完整目录后再运行本脚本 / Extract the full kit before running.
    goto :end
)

rem ---------- hardware info ----------
echo [环境检测 / Hardware Pre-Check]
powershell -NoProfile -Command "$b=Get-CimInstance Win32_BaseBoard; $s=Get-CimInstance Win32_BIOS; Write-Host ('  主板 Board : ' + $b.Manufacturer + ' ' + $b.Product + '  Rev. ' + $b.Version); Write-Host ('  BIOS 版本  : ' + $s.SMBIOSBIOSVersion); Write-Host ('  BIOS 日期  : ' + $s.ReleaseDate.ToString('yyyy-MM-dd'))"
echo.

echo [重要提示 / Important Notice]
echo   1. 普通用户请优先使用 FLASH_WINDOWS_V3R_BIOS_ONLY.bat 仅刷 8MB BIOS 区
echo      Regular users should use FLASH_WINDOWS_V3R_BIOS_ONLY.bat instead.
echo   2. 本脚本仅限 PCB 丝印为 X99-TF V3.0 且已解锁 FD 与 ME 写保护的主板
echo      Only for X99-TF V3.0 with unlocked FD and ME write protection.
echo      未解锁的主板 FPT 会报 Error 280，属正常硬件保护，请改用 8MB 脚本
echo      Locked boards fail with FPT Error 280. Use the 8MB script instead.
echo   3. 严禁刷入 X99-TF V6.0 硬件批次或其他型号，刷写期间切勿断电或重启
echo      Do NOT flash onto X99-TF V6.0 or other models. Do NOT power off.
echo.

set "ACK="
set /p "ACK=确认主板 PCB 为 X99-TF V3.0 且需整片刷写? 输入 Y 确认，其他键退出 [Y/N]: "
if /i not "%ACK%"=="Y" goto :end

rem ---------- backup ----------
if exist BACKUP_PRE_V3R.BIN del /f /q BACKUP_PRE_V3R.BIN
echo.
echo [1/3] 正在备份当前 16MB 完整固件 / Backing up full 16MB flash...
fptw64.exe -d BACKUP_PRE_V3R.BIN
if errorlevel 1 goto :backup_fail
if not exist BACKUP_PRE_V3R.BIN goto :backup_fail

set "BAK_SIZE=0"
for %%A in (BACKUP_PRE_V3R.BIN) do set "BAK_SIZE=%%~zA"
if not "%BAK_SIZE%"=="16777216" (
    echo.
    echo [高危拦截 ABORT] 当前 SPI 闪存备份大小为 %BAK_SIZE% 字节，非标准 16777216 字节
    echo 已强制中止刷写以防损坏固件 / SPI size mismatch, expected 16777216. Aborting.
    goto :end
)

if not exist BACKUP_INITIAL_FULL_16M.BIN copy /y /b BACKUP_PRE_V3R.BIN BACKUP_INITIAL_FULL_16M.BIN >nul
echo 备份校验通过 16,777,216 字节 / Backup verified: BACKUP_PRE_V3R.BIN

rem ---------- flash ----------
echo.
echo [2/3] 正在刷入 %TARGET_IMG% / Writing %TARGET_IMG%...
echo 当 FPT 询问是否继续时请按 Y / Press Y when FPT asks to continue.
fptw64.exe -f %TARGET_IMG%
if errorlevel 1 goto :flash_fail

rem ---------- verify ----------
echo.
echo [3/3] 正在回读校验写入完整性 / Verifying flashed 16MB image...
if exist VERIFY_TMP_16M.BIN del /f /q VERIFY_TMP_16M.BIN
fptw64.exe -d VERIFY_TMP_16M.BIN >nul
if errorlevel 1 goto :verify_fail
fc /b %TARGET_IMG% VERIFY_TMP_16M.BIN >nul 2>&1
if errorlevel 1 goto :verify_fail
del /f /q VERIFY_TMP_16M.BIN >nul 2>&1

echo.
echo ====================================================================
echo   刷写与回读校验全部完成
echo   请重启并清 CMOS，或在 BIOS 中按 F9 加载默认设置再按 F10 保存
echo   本版已移植原生 PciBus ReBAR，清 CMOS 后无需再运行 ReBarState.exe
echo ====================================================================
goto :end

:backup_fail
echo.
echo [错误 ERROR] 备份失败，已中止刷写 / BACKUP FAILED. Do NOT flash.
goto :end

:flash_fail
echo.
echo [错误 ERROR] 刷写失败！若上方提示 Error 280，说明主板 ME 区域处于锁定状态
echo 属正常硬件保护，请改用 FLASH_WINDOWS_V3R_BIOS_ONLY.bat 仅刷 8MB BIOS 区
echo FLASH FAILED. If Error 280, use FLASH_WINDOWS_V3R_BIOS_ONLY.bat instead.
goto :end

:verify_fail
echo.
echo [警告 WARNING] 回读比对未通过！切勿重启，请立即重新执行刷写或刷回备份
echo VERIFY FAILED. Do NOT reboot. Re-flash or restore BACKUP_PRE_V3R.BIN.
goto :end

:end
echo.
echo 已结束 / Finished. 按任意键关闭窗口...
pause >nul
endlocal
exit /b 0
