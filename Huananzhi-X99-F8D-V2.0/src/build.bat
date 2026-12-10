@echo off
setlocal
where ml64 >nul 2>&1 || call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d "%~dp0"
ml64 /nologo /c /Fochkstk.obj chkstk.asm || exit /b 1
cl /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoA134C001.obj A134C001.c || exit /b 1
link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry /NODEFAULTLIB /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE A134C001.obj chkstk.obj /OUT:A134C001.efi || exit /b 1
cl /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoF8dv2MpAll.obj F8dv2MpAll.c || exit /b 1
link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry /NODEFAULTLIB /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE F8dv2MpAll.obj chkstk.obj /OUT:F8dv2MpAll.efi || exit /b 1
cl /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoSnowModBrandDxe.obj SnowModBrandDxe.c || exit /b 1
link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry /NODEFAULTLIB /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE SnowModBrandDxe.obj chkstk.obj /OUT:SnowModBrandDxe.efi || exit /b 1
echo BUILD_OK
