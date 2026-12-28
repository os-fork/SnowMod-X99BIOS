@echo off
cls
echo ============================================================
echo  HSGM X99 (PF7)  -  BIOS FLASH (no backup step)
echo  Image: PF7ZH.ROM / PF7ZH_DEF.ROM / PF7ZH_NATIVE*
echo ============================================================

echo Select Firmware Variant:
echo   [1] ReBarDxe Sweet-spot   (PF7ZH.ROM)
echo   [2] ReBarDxe Stock-Def    (PF7ZH_DEF.ROM)        [Legacy GPU]
echo   [3] NativeReBAR Sweet     (PF7ZH_NATIVE.ROM)
echo   [4] NativeReBAR Stock-Def (PF7ZH_NATIVE_DEF.ROM) [Legacy GPU]
echo.
choice /C:1234
if errorlevel 4 goto sel_4
if errorlevel 3 goto sel_3
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=PF7ZH.ROM
goto sel_done
:sel_2
set TARGET_IMG=PF7ZH_DEF.ROM
goto sel_done
:sel_3
set TARGET_IMG=PF7ZH_NATIVE.ROM
goto sel_done
:sel_4
set TARGET_IMG=PF7ZH_NATIVE_DEF.ROM
:sel_done
if not exist %TARGET_IMG% goto img_missing
echo Selected image: %TARGET_IMG%
echo.
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing %TARGET_IMG%...
echo When FPT asks to continue, press Y.
fpt -f %TARGET_IMG%
if errorlevel 1 goto flash_fail
echo.
echo ============================================================
echo  Flash completed. Remove USB and reboot.
echo  After reboot: clear CMOS or Load Optimized Defaults + Save.
echo ============================================================
pause
goto end
:flash_fail
echo.
echo FLASH FAILED. Do not power off immediately.
echo Note the error above and use a hardware programmer if needed.
pause
goto end
:img_missing
echo.
echo [ERROR] Missing image file: %TARGET_IMG%
pause
goto end
:end
