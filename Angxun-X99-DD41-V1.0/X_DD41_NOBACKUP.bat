@echo off
cls
echo ============================================================
echo  ANGXUN X99-DD41 V1.0 Dual-Socket (X9D41005) - FLASH (no backup)
echo  Image: DD41ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing DD41ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f DD41ZH.ROM
pause
