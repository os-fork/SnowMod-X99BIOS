@echo off
cls
echo ============================================================
echo  HUANANZHI X99-QD4 (H81X9903) - FLASH (no backup)
echo  Image: QD4ZH.ROM
echo ============================================================
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing QD4ZH.ROM...
echo When FPT asks to continue, press Y.
fpt -f QD4ZH.ROM
pause
