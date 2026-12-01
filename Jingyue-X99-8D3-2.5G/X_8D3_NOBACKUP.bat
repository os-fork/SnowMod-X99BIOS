@echo off
cls
echo ============================================================
echo  X99-8D3/2.5G (J9984301)  -  BIOS FLASH (no backup step)
echo  Image: 8D3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing 8D3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f 8D3ZH.ROM
pause
