@echo off
cls
echo ============================================================
echo  Envinda / PlexHD X99-EV3 (ZX-99EV3 V1.51) - BIOS FLASH (no backup)
echo  Image: EV3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing EV3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f EV3ZH.ROM
pause
