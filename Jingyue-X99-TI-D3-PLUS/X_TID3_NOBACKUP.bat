@echo off
cls
echo ============================================================
echo  JGINYUE X99-TI D3 PLUS (J99TI302) - BIOS FLASH (no backup)
echo  Image: TID3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing TID3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f TID3ZH.ROM
pause
