@echo off
cls
echo ============================================================
echo  JGINYUE X99M-PLUS D4 V5.X (X9MP2014) - FLASH (no backup)
echo  Image: X99MZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing X99MZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f X99MZH.ROM
pause
