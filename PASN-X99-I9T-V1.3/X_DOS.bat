@echo off
cls
echo ============================================================
echo  PASN X99-I9T V1.3 (X9I9T006) - BIOS FLASH (DOS/FPT)
echo  Image: I9TV13ZH.ROM / I9TV13ZH_DEF.ROM
echo ============================================================

echo Select Firmware Variant:
echo   [1] Sweet-spot Defaults (I9TV13ZH.ROM)     - CSM Off, Above 4G On (ReBarDxe)
echo   [2] Stock Defaults      (I9TV13ZH_DEF.ROM) - Legacy GPU / No-GOP Compatible
echo.
choice /C:12
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=I9TV13ZH.ROM
goto sel_done
:sel_2
set TARGET_IMG=I9TV13ZH_DEF.ROM
:sel_done
if not exist %TARGET_IMG% goto img_missing
echo Selected image: %TARGET_IMG%
echo.
echo WARNING: Classic edition (FID=X9I9T006) for PASN X99-I9T V1.3 only!
echo          After switching between Classic and GUI (X99104), clear CMOS!
echo          Do NOT flash onto other X99 motherboard models.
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
echo  After reboot: clear CMOS or Load Optimized Defaults + Save.
echo ============================================================
pause
goto end
:backup_fail
if exist BACKUP.BIN del BACKUP.BIN
echo.
echo [INFO] 16MB read failed (ME/IFD likely locked). Falling back to 8MB BIOS region...
fpt -d BACKUP8M.BIN -bios
if errorlevel 1 goto backup_fail_all
if not exist BACKUP8M.BIN goto backup_fail_all
echo.
echo 8MB BIOS backup done: BACKUP8M.BIN
echo [INFO] 16MB region is locked; aborting full 16MB flash.
echo        Recommended: flash the 8MB BIOS region in Windows using the v6.5 kit.
echo        If flashing an 8MB .bin manually in DOS, you MUST add "-bios":
echo          fpt -f [8M_FILE].bin -bios
echo        WARNING: omitting "-bios" overwrites IFD/ME from 0x0 and bricks (FF)!
pause
goto end
:backup_fail_all
echo.
echo BACKUP FAILED (both 16MB and 8MB). Do NOT flash.
echo Check the error above, or make a backup by another method.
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
