@echo off
cls
echo ============================================================
echo  JINGSHA X99-D8I+ (X99-D007) - FLASH (no backup)
echo  Image: D8IZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing D8IZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f D8IZH.ROM
pause
