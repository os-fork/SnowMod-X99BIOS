@echo off
cls
echo ============================================================
echo  KOENAO ZX-X99D3M V1.21 (99D3M006) - BIOS FLASH (NO BACKUP)
echo  Image: D3M121ZH_8M.bin / D3M121ZH_DEF_8M.bin
echo ============================================================

echo Select Firmware Variant:
echo   [1] Sweet-spot Defaults (D3M121ZH_8M.bin) - CSM Off, Above 4G/ReBAR On
echo   [2] Stock Defaults      (D3M121ZH_DEF_8M.bin) - Legacy GPU / No-GOP Compatible
echo.
choice /C:12
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=D3M121ZH_8M.bin
goto sel_done
:sel_2
set TARGET_IMG=D3M121ZH_DEF_8M.bin
:sel_done
if not exist %TARGET_IMG% goto img_missing
echo Selected image: %TARGET_IMG%
echo.
echo WARNING: Skipping backup! Make sure you already have a backup!
echo Do NOT power off during the write.
echo.
pause
echo.
echo Writing %TARGET_IMG% (-bios)...
echo When FPT asks to continue, press Y.
fpt -f %TARGET_IMG% -bios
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
