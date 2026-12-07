@echo off
chcp 65001 >nul
setlocal EnableExtensions
title JGINYUE X99M-PLUS D3 V3.1/V4.0 - Full 16MB Flash

fltmc >nul 2>&1
if errorlevel 1 (
    echo 正在请求管理员权限... Requesting administrator privileges...
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

cd /d "%~dp0"
cls
echo ====================================================================
echo   精粤 JGINYUE X99M-PLUS D3 V3.1/V4.0 (X9MP2004) - 整片刷写 16MB 完整镜像
echo   JGINYUE X99M-PLUS D3 V3.1/V4.0 (X9MP2004) - Full 16MB Flash
echo   镜像 Image: X99MD3ZH_V40.ROM / X99MD3ZH_V40_DEF.ROM  前 8MB 为官方原厂 IFD/ME，后 8MB 为魔改 BIOS
echo ====================================================================

echo [请选择刷写版本 / Select Firmware Variant]
echo   [1] 甜点默认版 / Sweet-spot Defaults (X99MD3ZH_V40.ROM)
echo       默认关闭 CSM、开启 Above 4G/ReBAR 及鸡血/C-State/ASPM 调优（现代 UEFI 显卡推荐）
echo   [2] 原版默认版 / Stock Defaults      (X99MD3ZH_V40_DEF.ROM)
echo       保持原厂默认设置（老显卡/无 GOP 兼容防黑屏，保留全部魔改功能与菜单解锁）
echo.
set "VARIANT="
set /p "VARIANT=请输入选项编号 [1/2] (其他键退出): "
if "%VARIANT%"=="1" (
    set "TARGET_IMG=X99MD3ZH_V40.ROM"
) else if "%VARIANT%"=="2" (
    set "TARGET_IMG=X99MD3ZH_V40_DEF.ROM"
) else (
    echo 已取消或无效选项 / Cancelled or invalid selection.
    goto :end
)
echo 已选择镜像 / Selected image: %TARGET_IMG%
echo.
echo.
echo 建议优先使用 FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat 仅刷 8MB BIOS 区。
echo 本脚本适用于需要完整写入 16MB 镜像的场景；刷写期间切勿断电！
echo.

set "MISSING="
for %%F in (%TARGET_IMG% fptw64.exe fparts.txt idrvdll32e.DLL pmxdll32e.DLL) do if not exist "%%F" (
    echo [错误 ERROR] 缺少必要文件 / Missing required file: %%F
    set "MISSING=1"
)
if defined MISSING goto :end

set "ACK="
set /p "ACK=确认整片写入 16MB %TARGET_IMG%? 输入 Y 确认，其他键退出 [Y/N]: "
if /i not "%ACK%"=="Y" goto :end

if exist BACKUP_PRE_X99MD3_V40.BIN del /f /q BACKUP_PRE_X99MD3_V40.BIN
echo.
echo [1/2] 正在备份当前 16MB 完整固件 / Backing up full 16MB flash...
fptw64.exe -d BACKUP_PRE_X99MD3_V40.BIN
if errorlevel 1 goto :backup_fail
if not exist BACKUP_PRE_X99MD3_V40.BIN goto :backup_fail
echo 备份完成 / Backup done: BACKUP_PRE_X99MD3_V40.BIN

echo.
echo [2/2] 正在刷入 %TARGET_IMG% / Writing %TARGET_IMG%...
echo 当 FPT 询问是否继续时请按 Y / Press Y when FPT asks to continue.
fptw64.exe -f %TARGET_IMG%
if errorlevel 1 goto :flash_fail

echo.
echo ====================================================================
echo   刷写完成！请关机断电清 CMOS（或进 BIOS 按 F3 加载优化默认值并按 F4 保存）。
echo   本版已移植原生 PciBus Resizable BAR，无需运行 ReBarState.exe。
echo ====================================================================
goto :end

:backup_fail
echo.
echo [错误 ERROR] 备份失败，已中止刷写 / BACKUP FAILED. Do NOT flash.
goto :end

:flash_fail
echo.
echo [错误 ERROR] 刷写失败！请记录上方报错信息，切勿贸然断电。
goto :end

:end
echo.
echo 已结束 / Finished. 按任意键关闭窗口...
pause >nul
endlocal
exit /b 0
