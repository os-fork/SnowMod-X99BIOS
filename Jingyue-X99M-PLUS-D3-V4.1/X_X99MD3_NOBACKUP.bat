@echo off
cls
echo ============================================================
echo  JGINYUE X99M-PLUS D3 V4.1/V4.2 (X9MP2009) - FLASH (no backup)
echo  Image: X99MD3ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing X99MD3ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f X99MD3ZH.ROM
pause
