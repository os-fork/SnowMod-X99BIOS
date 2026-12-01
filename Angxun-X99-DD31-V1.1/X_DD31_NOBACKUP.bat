@echo off
cls
echo ============================================================
echo  X99-DD31 V1.1 (X9D31005)  -  BIOS FLASH (no backup step)
echo  Image: DD31ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing DD31ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f DD31ZH.ROM
pause
