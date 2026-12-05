@echo off
cls
echo ============================================================
echo  KINGBOX X99 Ultra D4 (X9UD4001) - BIOS FLASH (DOS/FPT)
echo  Image: KBUD4ZH_8M.bin
echo ============================================================
echo.
echo This will:
echo   1. Back up the current 8MB BIOS region to BACKUP8M.BIN
echo   2. Write KBUD4ZH_8M.bin to the 8MB BIOS region
echo.
echo Do NOT power off during the write.
echo.
pause
if exist BACKUP8M.BIN del BACKUP8M.BIN
echo.
echo [1/2] Backing up current flash...
fpt -d BACKUP8M.BIN -bios
if errorlevel 1 goto backup_fail
if not exist BACKUP8M.BIN goto backup_fail
echo.
echo Backup done: BACKUP8M.BIN
echo Copy it to another computer before continuing if possible.
echo.
echo [2/2] Writing KBUD4ZH_8M.bin...
echo When FPT asks to continue, press Y.
fpt -f KBUD4ZH_8M.bin -bios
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
:end
