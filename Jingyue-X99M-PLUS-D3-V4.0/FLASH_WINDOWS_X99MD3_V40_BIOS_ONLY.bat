@echo off
chcp 65001 >nul
setlocal EnableExtensions
title JGINYUE X99M-PLUS D3 V3.1/V4.0 - Flash Modded BIOS Region 8MB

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
echo   精粤 JGINYUE X99M-PLUS D3 V3.1/V4.0 (X9MP2004) - 刷写魔改 8MB BIOS 区（推荐）
echo   JGINYUE X99M-PLUS D3 V3.1/V4.0 (X9MP2004) - Flash Modded BIOS Region 8MB
echo   镜像 Image: X99MD3ZH_V40_8M.bin / X99MD3ZH_V40_DEF_8M.bin  保留原厂 IFD 与 ME
echo ====================================================================

echo [请选择刷写版本 / Select Firmware Variant]
echo   [1] 甜点默认版 / Sweet-spot Defaults (X99MD3ZH_V40_8M.bin)
echo       默认关闭 CSM、开启 Above 4G/ReBAR 及鸡血/C-State/ASPM 调优（现代 UEFI 显卡推荐）
echo   [2] 原版默认版 / Stock Defaults      (X99MD3ZH_V40_DEF_8M.bin)
echo       保持原厂默认设置（老显卡/无 GOP 兼容防黑屏，保留全部魔改功能与菜单解锁）
echo.
set "VARIANT="
set /p "VARIANT=请输入选项编号 [1/2] (其他键退出): "
if "%VARIANT%"=="1" (
    set "TARGET_IMG=X99MD3ZH_V40_8M.bin"
) else if "%VARIANT%"=="2" (
    set "TARGET_IMG=X99MD3ZH_V40_DEF_8M.bin"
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

echo [重要兼容性提示 / Compatibility Notice]
echo   1. 本固件基于精粤 X99M-PLUS D3 V3.1 (2022-02-23, X9MP2004) 原厂底包定制
echo      Built for JGINYUE X99M-PLUS D3 V3.1/V4.0 (16MB SPI Flash).
echo      (注意：V4.1/V4.2 X9MP2009 请使用 Jingyue-X99M-PLUS-D3-V4.1 套件)
echo   2. 仅覆盖 8MB BIOS 区域，完全不动主板原厂 IFD 与 ME
echo      Only overwrites 8MB BIOS region; keeps stock IFD and ME intact.
echo   3. 刷写期间切勿断电或重启，建议接入稳定电源或 UPS
echo      Do NOT power off or reboot during flashing. Use a UPS if possible.
echo.

set "ACK="
set /p "ACK=确认主板为精粤 X99M-PLUS D3 V3.1/V4.0 并继续? 输入 Y 确认，其他键退出 [Y/N]: "
if /i not "%ACK%"=="Y" goto :end

rem ---------- backup ----------
if exist BACKUP_BIOS_PRE_X99MD3_V40.BIN del /f /q BACKUP_BIOS_PRE_X99MD3_V40.BIN
echo.
echo [1/3] 正在备份当前 8MB BIOS 区 / Backing up current BIOS region...
fptw64.exe -d BACKUP_BIOS_PRE_X99MD3_V40.BIN -bios
if errorlevel 1 goto :backup_fail
if not exist BACKUP_BIOS_PRE_X99MD3_V40.BIN goto :backup_fail

set "BAK_SIZE=0"
for %%A in (BACKUP_BIOS_PRE_X99MD3_V40.BIN) do set "BAK_SIZE=%%~zA"
if not "%BAK_SIZE%"=="8388608" (
    echo.
    echo [高危拦截 ABORT] 当前 BIOS 分区大小为 %BAK_SIZE% 字节，非标准 8388608 字节
    echo 当前闪存分区布局不一致，已强制中止刷写以防变砖
    echo BIOS region size is %BAK_SIZE% bytes, expected 8388608. Aborting.
    goto :end
)

if not exist BACKUP_INITIAL_BIOS_8M.BIN copy /y /b BACKUP_BIOS_PRE_X99MD3_V40.BIN BACKUP_INITIAL_BIOS_8M.BIN >nul
echo 备份校验通过 8,388,608 字节 / Backup verified: BACKUP_BIOS_PRE_X99MD3_V40.BIN

rem ---------- flash ----------
echo.
echo [2/3] 正在刷入 %TARGET_IMG% / Writing %TARGET_IMG% to BIOS region...
echo 当 FPT 询问是否继续时请按 Y / Press Y when FPT asks to continue.
fptw64.exe -f %TARGET_IMG% -bios
if errorlevel 1 goto :flash_fail

rem ---------- verify ----------
echo.
echo [3/3] 正在回读校验写入完整性 / Verifying flashed BIOS region...
if exist VERIFY_TMP_8M.BIN del /f /q VERIFY_TMP_8M.BIN
fptw64.exe -d VERIFY_TMP_8M.BIN -bios >nul
if errorlevel 1 goto :verify_fail
fc /b %TARGET_IMG% VERIFY_TMP_8M.BIN >nul 2>&1
if errorlevel 1 goto :verify_fail
del /f /q VERIFY_TMP_8M.BIN >nul 2>&1

echo.
echo ====================================================================
echo   刷写与回读校验全部完成
echo   请重启并清 CMOS，或在 BIOS 中按 F3 加载优化默认值再按 F4 保存
echo   本版已移植原生 PciBus Resizable BAR，清 CMOS 后无需运行 ReBarState.exe
echo ====================================================================
goto :end

:backup_fail
echo.
echo [错误 ERROR] 备份失败，已中止刷写 / BACKUP FAILED. Do NOT flash.
goto :end

:flash_fail
echo.
echo [错误 ERROR] 刷写失败！请记录上方报错信息，切勿贸然断电
echo FLASH FAILED. Note the error above before powering off.
goto :end

:verify_fail
echo.
echo [警告 WARNING] 回读比对未通过！切勿重启，请立即重新执行刷写或刷回备份
echo VERIFY FAILED. Do NOT reboot. Re-flash or restore BACKUP_BIOS_PRE_X99MD3_V40.BIN.
goto :end

:end
echo.
echo 已结束 / Finished. 按任意键关闭窗口...
pause >nul
endlocal
exit /b 0
