@echo off
chcp 65001 >nul
setlocal
fltmc >nul 2>&1
if errorlevel 1 (
  echo 正在请求管理员权限... / Requesting administrator privileges...
  pwsh -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs" 2>nul || powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
cd /d "%~dp0"
cls
echo ====================================================================
echo  科脑/PlexHD X99-EV3 (ZX-99EV3 V1.51 / A9EV3403) - 整片刷写（16MB FD+ME+BIOS）
echo  KOENAO / PlexHD X99-EV3 (ZX-99EV3 V1.51) - Full 16MB Flash (Stock IFD/ME + Modded BIOS)
echo  刷写镜像 / Image: EV3ZH.ROM / EV3ZH_DEF.ROM （前 8MB 与原厂底包一致，后 8MB 为魔改 BIOS）
echo ====================================================================

echo [请选择刷写版本 / Select Firmware Variant]
echo   [1] 甜点默认版 / Sweet-spot Defaults (EV3ZH.ROM)
echo       默认关闭 CSM、开启 Above 4G/ReBAR 及鸡血/C-State/ASPM 调优（现代 UEFI 显卡推荐）
echo   [2] 原版默认版 / Stock Defaults      (EV3ZH_DEF.ROM)
echo       保持原厂默认设置（老显卡/无 GOP 兼容防黑屏，保留全部魔改功能与菜单解锁）
echo.
set "VARIANT="
set /p "VARIANT=请输入选项编号 [1/2] (其他键退出): "
if "%VARIANT%"=="1" (
    set "TARGET_IMG=EV3ZH.ROM"
) else if "%VARIANT%"=="2" (
    set "TARGET_IMG=EV3ZH_DEF.ROM"
) else (
    echo 已取消或无效选项 / Cancelled or invalid selection.
    goto end
)
echo 已选择镜像 / Selected image: %TARGET_IMG%
echo.
echo.
echo 建议优先使用 FLASH_WINDOWS_EV3_BIOS_ONLY.bat 仅刷 8MB BIOS 区。
echo 本脚本适用于需要完整写入 16MB 镜像的场景。
echo.
echo [警告 / WARNING] 刷写期间切勿断电或重启，建议接入稳定电源/UPS！
echo.
pause
if not exist %TARGET_IMG% (
  echo [错误 / ERROR] 当前目录未找到 %TARGET_IMG%！
  pause
  goto end
)
if exist BACKUP_PRE_EV3.BIN del BACKUP_PRE_EV3.BIN
echo.
echo [1/2] 正在备份当前 16MB 完整固件 / Backing up full 16MB flash...
fptw64.exe -d BACKUP_PRE_EV3.BIN
if errorlevel 1 goto backup_fail
if not exist BACKUP_PRE_EV3.BIN goto backup_fail
echo.
echo 备份完成 / Backup done: BACKUP_PRE_EV3.BIN
echo.
echo [2/2] 正在刷入 %TARGET_IMG% / Writing %TARGET_IMG%...
echo 当 FPT 询问是否继续时，请按 Y / When FPT asks to continue, press Y.
fptw64.exe -f %TARGET_IMG%
if errorlevel 1 goto flash_fail
echo.
echo ====================================================================
echo  刷写完成！请关机断电清 CMOS（或进 BIOS 按 F3 加载优化默认值 + F4 保存）。
echo  注意：本版已移植原生 PciBus Resizable BAR（随 Above 4G 自动开启），无需 ReBarState.exe。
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
pause
:end
endlocal
