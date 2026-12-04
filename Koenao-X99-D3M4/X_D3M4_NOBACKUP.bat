@echo off
cls
echo ============================================================
echo  KOENAO X99-D3M4 (X99M4005) - FLASH (no backup)
echo  Image: D3M4ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing D3M4ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f D3M4ZH.ROM
pause
