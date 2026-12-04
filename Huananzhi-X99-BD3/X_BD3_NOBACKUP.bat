@echo off
cls
echo ============================================================
echo  HUANANZHI X99-BD3 (X9BD3011) - FLASH (no backup)
echo  Image: BD3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing BD3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f BD3ZH.ROM
pause
