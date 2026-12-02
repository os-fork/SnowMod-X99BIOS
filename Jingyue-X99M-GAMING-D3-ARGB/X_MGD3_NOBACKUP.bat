@echo off
cls
echo ============================================================
echo  JGINYUE X99M GAMING D3/ARGB (X9MPS007) - FLASH (no backup)
echo  Image: MGD3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing MGD3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f MGD3ZH.ROM
pause
