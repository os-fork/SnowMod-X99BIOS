@echo off
cls
echo ============================================================
echo  HUANANZHI X99-AD3 (V1/V2/V4.4, X9AD3008) - FLASH (no backup)
echo  Image: AD3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing AD3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f AD3ZH.ROM
pause
