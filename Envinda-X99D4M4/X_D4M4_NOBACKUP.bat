@echo off
cls
echo ============================================================
echo  Envinda X99D4M4 (X99M4004)  -  BIOS FLASH (no backup step)
echo  Image: D4M4ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing D4M4ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f D4M4ZH.ROM
pause
