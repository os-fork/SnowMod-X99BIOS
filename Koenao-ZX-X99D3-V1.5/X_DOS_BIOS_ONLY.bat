@echo off
cls
echo ============================================================
echo  KOENAO ZX-X99D3 V1.5 (KLX99117) - BIOS FLASH (DOS/FPT)
echo  Image: ZXD3V15ZH_8M.bin / ZXD3V15ZH_DEF_8M.bin
echo ============================================================

echo Select Firmware Variant:
echo   [1] Sweet-spot Defaults (ZXD3V15ZH_8M.bin) - CSM Off, Above 4G/ReBAR On
echo   [2] Stock Defaults      (ZXD3V15ZH_DEF_8M.bin) - Legacy GPU / No-GOP Compatible
echo.
choice /C:12
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=ZXD3V15ZH_8M.bin
goto sel_done
:sel_2
set TARGET_IMG=ZXD3V15ZH_DEF_8M.bin
:sel_done
if not exist %TARGET_IMG% goto img_missing
echo Selected image: %TARGET_IMG%
echo.
echo.
echo This will:
echo   1. Try full 16MB backup (BACKUP.BIN); fallback to 8MB (BACKUP8M.BIN)
echo   2. Write %TARGET_IMG% to the 8MB BIOS region
echo.
echo Do NOT power off during the write.
echo.
pause
if exist BACKUP.BIN del BACKUP.BIN
if exist BACKUP8M.BIN del BACKUP8M.BIN
echo.
echo [1/2] Trying full 16MB flash backup first...
fpt -d BACKUP.BIN
if errorlevel 1 goto bak_fallback_8m
if not exist BACKUP.BIN goto bak_fallback_8m
echo.
echo Full 16MB backup done: BACKUP.BIN
echo Copy it to another computer before continuing if possible.
goto bak_done
:bak_fallback_8m
if exist BACKUP.BIN del BACKUP.BIN
echo.
echo [INFO] 16MB read failed (ME/IFD likely locked). Falling back to 8MB BIOS region...
fpt -d BACKUP8M.BIN -bios
if errorlevel 1 goto backup_fail
if not exist BACKUP8M.BIN goto backup_fail
echo.
echo 8MB BIOS backup done: BACKUP8M.BIN
echo Copy it to another computer before continuing if possible.
:bak_done
echo.
echo [2/2] Writing %TARGET_IMG%...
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
goto end
:img_missing
echo.
echo [ERROR] Missing image file: %TARGET_IMG%
pause
goto end
:end
