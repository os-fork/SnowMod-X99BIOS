@echo off
cls
echo ============================================================
echo  HUANANZHI X99-TF V7.0 (ME 9.1.40 / PCHSTRP0=0020D483) (HN368206) - FLASH (no backup)
echo  Image: TFV70ZH.ROM / TFV70ZH_DEF.ROM
echo ============================================================

echo Select Firmware Variant:
echo   [1] Bilingual Sweet-spot (TFV70ZH.ROM)     - CSM Off, Above 4G/ReBAR On
echo   [2] Bilingual Stock DEF  (TFV70ZH_DEF.ROM) - Legacy GPU / No-GOP Safe
echo.
choice /C:12
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=TFV70ZH.ROM
goto sel_done
:sel_2
set TARGET_IMG=TFV70ZH_DEF.ROM
goto sel_done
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
