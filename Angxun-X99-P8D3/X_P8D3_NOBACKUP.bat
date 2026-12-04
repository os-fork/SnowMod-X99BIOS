@echo off
cls
echo ============================================================
echo  ANGXUN X99-P8D3 (XP8D3005) - FLASH (no backup)
echo  Image: P8D3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing P8D3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f P8D3ZH.ROM
pause
