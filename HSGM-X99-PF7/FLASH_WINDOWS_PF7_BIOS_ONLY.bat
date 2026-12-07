@echo off
chcp 65001 >nul
setlocal
fltmc >nul 2>&1
if errorlevel 1 (
  echo 正在请求管理员权限... / Requesting administrator privileges...
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
cd /d "%~dp0"
cls
echo ====================================================================
echo  火神革命 X99 (PF7) - 仅刷写 8MB BIOS 区域（推荐首选）
echo  HSGM X99 (PF7)     - BIOS-Region-Only Flash - 8MB Recommended
echo  刷写镜像 / Image: PF7ZH_8M.bin / PF7ZH_DEF_8M.bin / PF7ZH_NATIVE* （仅 BIOS 区，不动 FD / ME）
echo ====================================================================

echo [请选择刷写版本 / Select Firmware Variant]
echo   [1] ReBarDxe 甜点默认版   (PF7ZH_8M.bin)
echo   [2] ReBarDxe 原版默认版   (PF7ZH_DEF_8M.bin)  [老显卡/无 GOP 兼容]
echo   [3] 原生 ReBAR 甜点默认版 (PF7ZH_NATIVE_8M.bin)  [免 ReBarState.exe]
echo   [4] 原生 ReBAR 原版默认版 (PF7ZH_NATIVE_DEF_8M.bin)  [免工具 + 老显卡兼容]
echo.
set "VARIANT="
set /p "VARIANT=请输入选项编号 [1-4] (其他键退出): "
if "%VARIANT%"=="1" (
    set "TARGET_IMG=PF7ZH_8M.bin"
) else if "%VARIANT%"=="2" (
    set "TARGET_IMG=PF7ZH_DEF_8M.bin"
) else if "%VARIANT%"=="3" (
    set "TARGET_IMG=PF7ZH_NATIVE_8M.bin"
) else if "%VARIANT%"=="4" (
    set "TARGET_IMG=PF7ZH_NATIVE_DEF_8M.bin"
) else (
    echo 已取消或无效选项 / Cancelled or invalid selection.
    goto end
)
echo 已选择镜像 / Selected image: %TARGET_IMG%
echo.
if not exist "%TARGET_IMG%" (
    echo [错误 / ERROR] 当前目录未找到 %TARGET_IMG%！
    pause
    goto end
)
echo.
echo 说明 / Note: 本脚本仅覆盖 8MB BIOS 区域，不改动原厂 ME 与描述符区。
echo This writes ONLY the 8MB BIOS region and leaves IFD/ME intact.
echo 请先将本目录置于纯英文短路径（如 C:\PF7\）再运行，避免路径含中文导致 FPT 报错。
echo.
echo [警告 / WARNING] 刷写期间切勿断电或重启，建议接入稳定电源/UPS！
echo Do NOT power off or reboot during flashing. Use a UPS if possible.
echo.
pause
if exist BACKUP_BIOS_PRE_PF7.BIN del BACKUP_BIOS_PRE_PF7.BIN
echo.
echo [1/2] 正在备份当前 8MB BIOS 区 / Backing up current BIOS region...
fptw64.exe -d BACKUP_BIOS_PRE_PF7.BIN -bios
if errorlevel 1 goto backup_fail
if not exist BACKUP_BIOS_PRE_PF7.BIN goto backup_fail
echo.
echo 备份完成 / Backup done: BACKUP_BIOS_PRE_PF7.BIN （8MB BIOS 区）
echo.
echo [2/2] 正在刷入 %TARGET_IMG% / Writing %TARGET_IMG% to BIOS region...
echo 当 FPT 询问是否继续时，请按 Y / When FPT asks to continue, press Y.
fptw64.exe -f %TARGET_IMG% -bios
if errorlevel 1 goto flash_fail
echo.
echo ====================================================================
echo  刷写完成！请重启并清 CMOS 或在 BIOS 中加载默认设置。
echo  Flash completed. Reboot and clear CMOS / Load Optimized Defaults.
echo ====================================================================
pause
goto end
:backup_fail
echo.
echo [错误 / ERROR] 备份失败，已中止刷写！BACKUP FAILED. Do NOT flash.
pause
goto end
:flash_fail
echo.
echo [错误 / ERROR] 刷写失败！请记录上方报错信息，切勿贸然断电。
echo FLASH FAILED. Note the error above before powering off.
pause
:end
endlocal
