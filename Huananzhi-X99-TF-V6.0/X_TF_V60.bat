@echo off
cls
echo ============================================================
echo  HUANANZHI X99-TF V6.0  -  BIOS FLASH (DOS / official FPT)
echo  Image: TFZH_V60.ROM / TFZH_V60_DEF.ROM
echo  Only for X99-TF V6.0 (FID HN368001). Never flash on TF V1/V2/V3.
echo ============================================================

echo Select Firmware Variant:
echo   [1] Sweet-spot Defaults (TFZH_V60.ROM) - CSM Off, Above 4G/ReBAR On
echo   [2] Stock Defaults      (TFZH_V60_DEF.ROM) - Legacy GPU / No-GOP Compatible
echo.
choice /C:12
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=TFZH_V60.ROM
goto sel_done
:sel_2
set TARGET_IMG=TFZH_V60_DEF.ROM
:sel_done
if not exist %TARGET_IMG% goto img_missing
echo Selected image: %TARGET_IMG%
echo.
echo.
echo This will:
echo   1. Back up the current SPI flash to BACKUP.BIN
echo   2. Write %TARGET_IMG% to the SPI flash
echo.
echo Do NOT power off during the write.
echo.
pause
if exist BACKUP.BIN del BACKUP.BIN
echo.
echo [1/2] Backing up current flash...
fpt -d BACKUP.BIN
if errorlevel 1 goto backup_fail
if not exist BACKUP.BIN goto backup_fail
echo.
echo Backup done: BACKUP.BIN
echo Copy it to another computer before continuing if possible.
echo.
echo [2/2] Writing %TARGET_IMG%...
echo When FPT asks to continue, press Y.
fpt -f %TARGET_IMG%
if errorlevel 1 goto flash_fail
echo.
echo ============================================================
echo  Flash completed. Remove USB and reboot.
echo  After reboot: clear CMOS or press F3 (Load Defaults) + F4.
echo  Native ReBAR is built in; no ReBarState.exe needed.
echo ============================================================
pause
goto end
:backup_fail
echo.
echo BACKUP FAILED. Do NOT flash.
echo Check the error above, or make a backup by another method.
pause
goto end
:flash_fail
echo.
echo FLASH FAILED. Do not power off immediately.
echo Note the error above and use a hardware programmer if needed.
pause
:img_missing
echo.
echo [ERROR] Missing image file: %TARGET_IMG%
pause
goto end
:end
