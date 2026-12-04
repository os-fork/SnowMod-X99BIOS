@echo off
cls
echo ============================================================
echo  JINGSHA X99-8D3 Dual-Socket (KLX99017) - FLASH (no backup)
echo  Image: JS8D3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing JS8D3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f JS8D3ZH.ROM
pause
