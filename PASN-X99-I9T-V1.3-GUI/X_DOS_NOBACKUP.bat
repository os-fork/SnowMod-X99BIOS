@echo off
cls
echo ============================================================
echo  PASN GAMER I9T V1.3 GUI (X99104) - FLASH (no backup)
echo  Image: I9TGUIZH.ROM / I9TGUIZH_DEF.ROM
echo ============================================================

echo Select Firmware Variant:
echo   [1] Sweet-spot Defaults (I9TGUIZH.ROM) - CSM Off, Above 4G On (ReBarDxe)
echo   [2] Stock Defaults      (I9TGUIZH_DEF.ROM) - Legacy GPU / No-GOP Compatible
echo.
choice /C:12
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=I9TGUIZH.ROM
goto sel_done
:sel_2
set TARGET_IMG=I9TGUIZH_DEF.ROM
:sel_done
if not exist %TARGET_IMG% goto img_missing
echo Selected image: %TARGET_IMG%
echo.
echo WARNING: GUI edition (FID=X99104) for PASN X99-I9T V1.3 only!
echo          After switching between Classic (X9I9T006) and GUI, clear CMOS!
echo          Do NOT flash onto other X99 motherboard models.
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
