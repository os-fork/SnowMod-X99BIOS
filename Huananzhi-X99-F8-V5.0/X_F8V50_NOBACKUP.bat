@echo off
cls
echo ============================================================
echo  HUANANZHI X99-F8 V5.0 (G3X99916) - FLASH (no backup)
echo  Image: F8ZH_V50.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing F8ZH_V50.ROM...
echo When FPT asks to continue, press Y.
fpt -f F8ZH_V50.ROM
pause
