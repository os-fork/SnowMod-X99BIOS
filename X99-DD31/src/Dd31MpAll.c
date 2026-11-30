/* ============================================================================
 * DD31MPAll.efi - companion DXE driver for the DD31 A134C001 turbo driver
 *
 * Problem
 * -------
 * A134C001-0001-4C34-9A00-000000000001 applies its MSR writes only on the
 * bootstrap processor.  It never locates EFI_MP_SERVICES_PROTOCOL, so on a
 * dual-socket X99-DD31 only the socket-0 package receives:
 *
 *     MSR 0x150               OC_MAILBOX FIVR voltage offset (Plane 0 & 2)
 *     MSR 0x1AD/0x1AE/0x1AF   TURBO_RATIO_LIMIT     (all-core turbo)
 *     MSR 0x620               UNCORE_RATIO_LIMIT    (ring bus)
 *     MSR 0x610               PKG_POWER_LIMIT       (PL1 / PL2)
 *     MSR 0x194               OC_LOCK bit 20
 *
 * Approach
 * --------
 * At ReadyToBoot (strictly after A134C001 has executed on the BSP):
 *   1. Reads IntelSetup (0x17EC bytes) via RuntimeServices->GetVariable and
 *      verifies OverClocking Feature (offset 0x163F) == 1.
 *   2. Encodes IA Core (0x1665/0x1667) and CLR/Ring (0x16A0/0x16A2) negative
 *      voltage offsets into the exact S1.0.10 fixed-point format used by
 *      A134C001.
 *   3. Snapshots package-scoped MSRs (0x610, 0x1AD..0x1AF, 0x620, 0x194) from
 *      the BSP when running on unlocked Haswell-EP (CPUID 0x306F2, MSR 0x8B==0).
 *   4. Locates EFI_MP_SERVICES_PROTOCOL and wakes ONE enabled AP per remote
 *      physical package (Package != BSP Package) to:
 *        - Issue OC_MAILBOX (MSR 0x150) read-modify-write commands for Plane 0
 *          (0x80000001 -> 0x80000011) and Plane 2 (0x80000201 -> 0x80000211).
 *        - Replay the snapshotted package MSRs on unlocked Haswell-EP.
 *
 * The original A134C001 module is left completely untouched.
 *
 * Build
 * -----
 *   ml64 /c /Fo chkstk.obj chkstk.asm
 *   cl /c /O1 /Gs- /kernel /Zl /GS- /D_AMD64_ Dd31MpAll.c
 *   link /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER /ENTRY:EfiDriverEntry /NODEFAULTLIB
 *        /OPT:REF /OPT:ICF Dd31MpAll.obj chkstk.obj /OUT:Dd31MpAll.efi
 * ==========================================================================*/

typedef unsigned long long u64;
typedef unsigned int       u32;
typedef unsigned short     u16;
typedef unsigned char      u8;
typedef unsigned long long uptr;
typedef u64                efi_status_t;

#define EFIAPI __cdecl
#define EFI_SUCCESS            0ULL
#define EFI_LOADER_DATA        2U
#define TPL_CALLBACK           8ULL
#define EVT_NOTIFY_SIGNAL      0x00000200U

/* MSVC intrinsics - declared locally so we do not need <intrin.h>/CRT */
unsigned __int64 __readmsr(unsigned long);
void             __writemsr(unsigned long, unsigned __int64);
void             __cpuid(int[4], int);

typedef struct { u32 a; u16 b; u16 c; u8 d[8]; } efi_guid_t;

/* ---------------------------------------------------------------------------
 * EFI_MP_SERVICES_PROTOCOL GUID.
 *
 * CAUTION: this firmware does NOT use the EDK2 upstream value.
 *   EDK2 upstream  : {3FDDA605-A76E-4F46-AD29-12F4531B3C08}
 *   THIS firmware  : {3FDDA605-A76E-4F46-AD29-12F4531B3D08}   (Data4[7]=0x3D)
 *
 * Verified from the stock image: the ..3D08 form appears 7 times (all DXE
 * consumers plus CpuDxe's DEPEX), the ..3C08 form appears 0 times.  Probing
 * only ..3C08 made LocateProtocol return EFI_NOT_FOUND and the whole driver
 * silently bailed out, which is exactly the "socket 1 does nothing" report.
 *
 * We therefore probe the firmware-native value first and fall back to the
 * EDK2 generic one, so the driver also works on generic/upstream builds.
 * ------------------------------------------------------------------------- */
static const efi_guid_t gMpServicesGuidFw =
    { 0x3FDDA605U, 0xA76EU, 0x4F46U, { 0xAD,0x29,0x12,0xF4,0x53,0x1B,0x3D,0x08 } };
static const efi_guid_t gMpServicesGuidStd =
    { 0x3FDDA605U, 0xA76EU, 0x4F46U, { 0xAD,0x29,0x12,0xF4,0x53,0x1B,0x3C,0x08 } };
static const efi_guid_t gReadyToBootGuid =
    { 0x7CE88FB3U, 0x4BD7U, 0x4679U, { 0x87,0xA8,0xA8,0xD8,0xDE,0xE5,0x0D,0x2B } };
/* Matches A134C001 bytes: 43 d6 87 ec a4 eb b5 4b a1 e5 3f 3e 36 b2 0d a9 */
static const efi_guid_t gIntelSetupGuid =
    { 0xEC87D643U, 0xEBA4U, 0x4BB5U, { 0xA1,0xE5,0x3F,0x3E,0x36,0xB2,0x0D,0xA9 } };

/* ------------------------------------------------------------- BS / RT ---- */
typedef struct {
    u64 Signature; u32 Revision; u32 HeaderSize; u32 Crc32; u32 Reserved;
} table_header_t;

typedef struct {
    table_header_t Hdr;
    void *GetTime;
    void *SetTime;
    void *GetWakeupTime;
    void *SetWakeupTime;
    void *SetVirtualAddressMap;
    void *ConvertPointer;
    efi_status_t (EFIAPI *GetVariable)(u16 *VariableName, const efi_guid_t *VendorGuid,
                                       u32 *Attributes, uptr *DataSize, void *Data);
    efi_status_t (EFIAPI *GetNextVariableName)(uptr *, u16 *, efi_guid_t *);
    efi_status_t (EFIAPI *SetVariable)(u16 *VariableName, const efi_guid_t *VendorGuid,
                                       u32 Attributes, uptr DataSize, const void *Data);
} runtime_services_t;

typedef struct {
    table_header_t Hdr;
    efi_status_t (EFIAPI *RaiseTPL)(uptr);
    void         (EFIAPI *RestoreTPL)(uptr);
    efi_status_t (EFIAPI *AllocatePages)(u32, u32, u64, u64 *);
    efi_status_t (EFIAPI *FreePages)(u64, u64);
    efi_status_t (EFIAPI *GetMemoryMap)(uptr *, void *, uptr *, uptr *, u32 *);
    efi_status_t (EFIAPI *AllocatePool)(u32, uptr, void **);
    efi_status_t (EFIAPI *FreePool)(void *);
    efi_status_t (EFIAPI *CreateEvent)(u32, uptr, void *, void *, void **);
    efi_status_t (EFIAPI *SetTimer)(void *, u32, u64);
    efi_status_t (EFIAPI *WaitForEvent)(uptr, void **, uptr *);
    efi_status_t (EFIAPI *SignalEvent)(void *);
    efi_status_t (EFIAPI *CloseEvent)(void *);
    efi_status_t (EFIAPI *CheckEvent)(void *);
    void         (EFIAPI *InstallProtocolInterface)(void **, efi_guid_t *, u32, void *);
    efi_status_t (EFIAPI *ReinstallProtocolInterface)(void *, efi_guid_t *, void *, void *);
    efi_status_t (EFIAPI *UninstallProtocolInterface)(void *, efi_guid_t *, void *);
    efi_status_t (EFIAPI *HandleProtocol)(void *, efi_guid_t *, void **);
    void          *Reserved;
    efi_status_t (EFIAPI *RegisterProtocolNotify)(efi_guid_t *, void *, void **);
    efi_status_t (EFIAPI *LocateHandle)(u32, efi_guid_t *, void *, uptr *, void **);
    efi_status_t (EFIAPI *LocateDevicePath)(efi_guid_t *, void **, void **);
    efi_status_t (EFIAPI *InstallConfigurationTable)(efi_guid_t *, void *);
    efi_status_t (EFIAPI *LoadImage)(u32, void *, void *, uptr, void **);
    efi_status_t (EFIAPI *StartImage)(void *, uptr *, u16 **);
    efi_status_t (EFIAPI *Exit)(void *, efi_status_t, uptr, u16 *);
    efi_status_t (EFIAPI *UnloadImage)(void *);
    efi_status_t (EFIAPI *ExitBootServices)(void *, uptr);
    efi_status_t (EFIAPI *GetNextMonotonicCount)(u64 *);
    efi_status_t (EFIAPI *Stall)(uptr);
    efi_status_t (EFIAPI *SetWatchdogTimer)(uptr, u64, uptr, u16 *);
    efi_status_t (EFIAPI *ConnectController)(void *, void *, void **, u32);
    efi_status_t (EFIAPI *DisconnectController)(void *, void *, void *);
    efi_status_t (EFIAPI *OpenProtocol)(void *, efi_guid_t *, void **, void *, void *, u32);
    efi_status_t (EFIAPI *CloseProtocol)(void *, efi_guid_t *, void *, void *);
    efi_status_t (EFIAPI *OpenProtocolInformation)(void *, efi_guid_t *, void *, uptr *, u64 *);
    efi_status_t (EFIAPI *ProtocolsPerHandle)(void *, efi_guid_t ***, uptr *);
    efi_status_t (EFIAPI *LocateHandleBuffer)(u32, efi_guid_t *, void *, uptr *, void **);
    efi_status_t (EFIAPI *LocateProtocol)(const efi_guid_t *, void *, void **);
    efi_status_t (EFIAPI *InstallMultipleProtocolInterfaces)(void **);
    efi_status_t (EFIAPI *UninstallMultipleProtocolInterfaces)(void *, ...);
    efi_status_t (EFIAPI *CalculateCrc32)(void *, uptr, u32 *);
    void         (EFIAPI *CopyMem)(void *, const void *, uptr);
    void         (EFIAPI *SetMem)(void *, uptr, u8);
    efi_status_t (EFIAPI *CreateEventEx)(u32, uptr, void *, const void *,
                                         const efi_guid_t *, void **);
} boot_services_t;

typedef struct {
    table_header_t Hdr;
    u16 *FirmwareVendor;
    u32  FirmwareRevision;
    void *ConsoleInHandle;     void *ConIn;
    void *ConsoleOutHandle;    void *ConOut;
    void *StandardErrorHandle; void *StdErr;
    runtime_services_t *RuntimeServices;
    boot_services_t    *BootServices;
} system_table_t;

/* ------------------------------------------------------------- console ---- */
typedef struct {
    efi_status_t (EFIAPI *Reset)(void *, u8);
    efi_status_t (EFIAPI *OutputString)(void *, const u16 *);
} simple_text_out_t;

/* On-screen breadcrumb. Console output does not depend on NVRAM policy, so it
 * is the one signal that cannot be silently swallowed by the variable store. */
static void PrintAscii(system_table_t *st, const char *s)
{
    u16 buf[80];
    u32 i = 0;
    if (st == 0 || st->ConOut == 0 || s == 0) return;
    while (s[i] != 0 && i < 79U) {
        buf[i] = (u16)(u8)s[i];
        i++;
    }
    buf[i] = 0;
    ((simple_text_out_t *)st->ConOut)->OutputString(st->ConOut, buf);
}

static void PrintDiag(system_table_t *st, const char *tag, u8 value)
{
    static const char hex[] = "0123456789ABCDEF";
    char line[40];
    u32 i = 0, j;
    while (tag[i] != 0 && i < 24U) { line[i] = tag[i]; i++; }
    line[i++] = '=';
    line[i++] = '0';
    line[i++] = 'x';
    line[i++] = hex[(value >> 4) & 0x0F];
    line[i++] = hex[value & 0x0F];
    line[i++] = '\r';
    line[i++] = '\n';
    line[i] = 0;
    PrintAscii(st, line);
    (void)j;
}

/* ------------------------------------------------------ MP services ------- */
typedef struct { u32 Package; u32 Core; u32 Thread; } cpu_location_t;

typedef struct {
    efi_status_t (EFIAPI *GetNumberOfProcessors)(void *, uptr *, uptr *);
    efi_status_t (EFIAPI *GetProcessorInfo)(void *, uptr, cpu_location_t *, u32 *);
    /* EFI_MP_SERVICES_PROTOCOL::StartupThisAP
     *   (This, Procedure, ProcessorNumber, WaitEvent, TimeoutInMicroseconds,
     *    ProcedureArgument, Finished)
     * WaitEvent == NULL  =>  block until the AP procedure completes. */
    efi_status_t (EFIAPI *StartupThisAP)(void *, void *, uptr, void *, uptr, void *, u8 *);
    efi_status_t (EFIAPI *SwitchBSP)(void *, uptr, u32);
    efi_status_t (EFIAPI *EnableDisableAP)(void *, uptr, u32, u32 *);
    efi_status_t (EFIAPI *WhoAmI)(void *, uptr *);
} mp_services_t;

/* ------------------------------------------------------------- payload ---- */
#define INTEL_SETUP_SIZE   0x17ECULL
#define OFF_OC_FEATURE     0x163FU
#define OFF_CORE_VOLT_MV   0x1665U
#define OFF_CORE_VOLT_NEG  0x1667U
#define OFF_CLR_VOLT_MV    0x16A0U
#define OFF_CLR_VOLT_NEG   0x16A2U

typedef struct {
    u32 ApplyTurboAndLimits;
    u32 CoreOffsetEncoded;
    u32 ClrOffsetEncoded;
    u32 Pad;
    u64 Msr610;
    u64 Msr1AD;
    u64 Msr1AE;
    u64 Msr1AF;
    u64 Msr620;
    u64 Msr194;
} msr_payload_t;

static u32 EncodeNegativeOffsetMv(u32 mv)
{
    u32 steps, rounded, ticks;
    if (mv < 20U) return 0U;
    if (mv > 110U) mv = 110U;
    steps = mv / 5U;
    rounded = steps * 5U;
    ticks = rounded * 32U + 32U;
    if (rounded >= 45U) ticks += 32U;
    if (rounded >= 85U) ticks += 32U;
    return ((u32)(-(int)ticks)) << 16;
}

static int IsUnlockedHaswellEp(void)
{
    int regs[4] = { 0, 0, 0, 0 };
    u64 ucode;
    __writemsr(0x8BUL, 0ULL);
    __cpuid(regs, 1);
    if ((u32)regs[0] != 0x000306F2U) return 0;
    ucode = __readmsr(0x8BUL);
    return ((ucode >> 32) == 0ULL) ? 1 : 0;
}

static void WriteOcMailboxOffset(u32 plane, u32 encodedOffset)
{
    u64 readCmd  = 0x8000000100000000ULL | ((u64)(plane & 0xFFU) << 40);
    u64 writeCmd = 0x8000001100000000ULL | ((u64)(plane & 0xFFU) << 40);
    u64 resp;
    u32 low;

    if (encodedOffset == 0U) return;
    __writemsr(0x150UL, readCmd);
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return;
    low = ((u32)(resp & 0xFFULL)) | encodedOffset;
    __writemsr(0x150UL, writeCmd | (u64)low);
}

/* Runs once on a single enabled AP of each remote physical package. */
static void EFIAPI ApplyMsrOnAp(void *ctx)
{
    msr_payload_t *p = (msr_payload_t *)ctx;

    /* 1. FIVR voltage offsets (Plane 0 = IA Core, Plane 2 = CLR/Ring). */
    WriteOcMailboxOffset(0U, p->CoreOffsetEncoded);
    WriteOcMailboxOffset(2U, p->ClrOffsetEncoded);

    /* 2. Package-scoped turbo/ring/power/OC_LOCK (Haswell-EP unlocked only). */
    if (p->ApplyTurboAndLimits && IsUnlockedHaswellEp()) {
        u64 cur194 = __readmsr(0x194UL);
        if ((cur194 & (1ULL << 20)) != 0ULL) {
            __writemsr(0x194UL, cur194 & ~(1ULL << 20));
            cur194 = __readmsr(0x194UL);
        }
        if ((cur194 & (1ULL << 20)) == 0ULL) {
            __writemsr(0x610UL, p->Msr610);
            __writemsr(0x1ADUL, p->Msr1AD);
            __writemsr(0x1AEUL, p->Msr1AE);
            __writemsr(0x1AFUL, p->Msr1AF);
            __writemsr(0x620UL, p->Msr620);
            __writemsr(0x194UL, p->Msr194);
        }
    }
}

static void SnapshotPackageMsrsFromBsp(msr_payload_t *p)
{
    p->ApplyTurboAndLimits = IsUnlockedHaswellEp() ? 1U : 0U;
    if (p->ApplyTurboAndLimits) {
        p->Msr610 = (u64)__readmsr(0x610UL);
        p->Msr1AD = (u64)__readmsr(0x1ADUL);
        p->Msr1AE = (u64)__readmsr(0x1AEUL);
        p->Msr1AF = (u64)__readmsr(0x1AFUL);
        p->Msr620 = (u64)__readmsr(0x620UL);
        p->Msr194 = (u64)__readmsr(0x194UL);
    } else {
        p->Msr610 = 0ULL;
        p->Msr1AD = 0ULL;
        p->Msr1AE = 0ULL;
        p->Msr1AF = 0ULL;
        p->Msr620 = 0ULL;
        p->Msr194 = 0ULL;
    }
}

static int ReadSetupOffsets(runtime_services_t *rt, boot_services_t *bs,
                            u32 *coreEncOut, u32 *clrEncOut)
{
    /* Stack UTF-16LE "IntelSetup" avoids any relocation entries in PE image. */
    u16 varName[11];
    u8 *buf = 0;
    u32 attrs = 0;
    uptr size = INTEL_SETUP_SIZE;
    efi_status_t status;
    int ocEnabled = 0;

    *coreEncOut = 0U;
    *clrEncOut  = 0U;
    if (rt == 0 || rt->GetVariable == 0) return 0;

    varName[0] = L'I'; varName[1] = L'n'; varName[2] = L't'; varName[3] = L'e';
    varName[4] = L'l'; varName[5] = L'S'; varName[6] = L'e'; varName[7] = L't';
    varName[8] = L'u'; varName[9] = L'p'; varName[10] = 0;

    if (bs->AllocatePool(EFI_LOADER_DATA, INTEL_SETUP_SIZE, (void **)&buf) != EFI_SUCCESS || buf == 0) {
        return 0;
    }

    status = rt->GetVariable(varName, &gIntelSetupGuid, &attrs, &size, buf);
    if (status == EFI_SUCCESS && size >= INTEL_SETUP_SIZE && buf[OFF_OC_FEATURE] == 1U) {
        u16 coreMv  = *(u16 *)(buf + OFF_CORE_VOLT_MV);
        u8  coreNeg = buf[OFF_CORE_VOLT_NEG];
        u16 clrMv   = *(u16 *)(buf + OFF_CLR_VOLT_MV);
        u8  clrNeg  = buf[OFF_CLR_VOLT_NEG];

        ocEnabled = 1;
        if (coreMv != 0U && coreNeg == 1U) {
            *coreEncOut = EncodeNegativeOffsetMv((u32)coreMv);
        }
        if (clrMv != 0U && clrNeg == 1U) {
            *clrEncOut = EncodeNegativeOffsetMv((u32)clrMv);
        }
    }

    bs->FreePool(buf);
    return ocEnabled;
}

/* ------------------------------------------------------------ diagnostics ---
 * Two independent breadcrumbs, because an AMI NVRAM driver may silently drop
 * writes into an unknown vendor GUID:
 *
 *  1. NV  variable "Dd31Dig" (SetVariable, NV|BS|RT) - survives reboot and is
 *     what `dmpstore -guid <our guid>` shows.
 *  2. VOL variable "Dd31Now" (SetVariable, BS only) - never touches flash, so
 *     it cannot be rejected by the NVRAM policy; visible in the same shell
 *     session that runs afterwards. This distinguishes "driver not loaded"
 *     from "driver ran but the NV write was refused".
 *
 * Status encoding:
 *   0xA0 = EfiDriverEntry reached (driver was dispatched by the DXE core)
 *   0xB0 = ReadyToBoot callback reached
 *   0x01 = LocateProtocol failed for BOTH GUIDs (no MP services)
 *   0x02 = single package only (single-socket board, by design)
 *   0x03 = GetNumberOfProcessors / WhoAmI / GetProcessorInfo failed
 *   0x04 = IntelSetup unreadable, OC gate off, or nothing to apply
 *   0x10 + n = ran, applied on n remote package(s)   <- 0x11 on dual socket
 * ------------------------------------------------------------------------- */
static u8 gDiagNoMpServices = 0;

/* Vendor GUID for our own diagnostic variables (unique, no collision). */
static const efi_guid_t gDiagGuid =
    { 0x425CA10DU, 0xE3B7U, 0x0A4FU, { 0x9C,0x3D,0x5E,0x7A,0x1B,0x2C,0x4D,0x6E } };

/* Report one status byte three ways so no single mechanism can hide it:
 *   - NV variable   Dd31Dig  (survives reboot; `dmpstore -guid <ours>`)
 *   - VOL variable  Dd31Now  (BS-only attributes, cannot be refused by NVRAM)
 *   - screen line   "Dd31: <tag>=0xXX"
 */
static void Report(system_table_t *st, const char *tag, u8 value)
{
    static const u16 nvName[8]  = { L'D', L'd', L'3', L'1', L'D', L'i', L'g', 0 };
    static const u16 nowName[8] = { L'D', L'd', L'3', L'1', L'N', L'o', L'w', 0 };
    runtime_services_t *rt = (st != 0) ? st->RuntimeServices : 0;
    u8 v = value;

    if (rt != 0 && rt->SetVariable != 0) {
        rt->SetVariable((u16 *)nvName, &gDiagGuid, 7U /* NV|BS|RT */, 1, &v);
        rt->SetVariable((u16 *)nowName, &gDiagGuid, 2U /* BS */, 1, &v);
    }
    PrintDiag(st, tag, value);
}

/* ------------------------------------------------------------- notify ----- */
static void EFIAPI OnReadyToBoot(void *Event, void *Context)
{
    system_table_t *st = (system_table_t *)Context;
    boot_services_t *bs;
    mp_services_t *mp = 0;
    efi_status_t status;
    uptr total = 0, enabled = 0, bsp = 0, i;
    cpu_location_t bspLoc, loc;
    u32 flags;
    u32 donePkgs[16];
    u32 doneCount = 0;
    msr_payload_t payload;
    u8 diag = 0;

    (void)Event;
    if (st == 0 || st->BootServices == 0) return;
    bs = st->BootServices;

    /* 0xB0: the ReadyToBoot callback really fired. */
    Report(st, "Dd31:r2b", 0xB0);

    status = bs->LocateProtocol(&gMpServicesGuidFw, 0, (void **)&mp);
    if (status != EFI_SUCCESS || mp == 0) {
        /* Fall back to the EDK2 upstream GUID for generic builds. */
        mp = 0;
        status = bs->LocateProtocol(&gMpServicesGuidStd, 0, (void **)&mp);
    }
    if (status != EFI_SUCCESS || mp == 0) {
        /* Neither GUID present: single-package/no-MP firmware, nothing to do.
         * Leave a breadcrumb so a future report can tell this apart from a
         * successful run instead of failing silently. */
        gDiagNoMpServices = 1;
        Report(st, "Dd31:noMP", 0x01);
        return;
    }

    if (mp->GetNumberOfProcessors(mp, &total, &enabled) != EFI_SUCCESS) {
        Report(st, "Dd31:1pkg", 0x02);
        return;
    }
    if (total <= 1) {                              /* single CPU: nothing to do */
        Report(st, "Dd31:1pkg", 0x02);
        return;
    }

    if (mp->WhoAmI(mp, &bsp) != EFI_SUCCESS) { Report(st, "Dd31:mpfail", 0x03); return; }
    if (bsp >= total) { Report(st, "Dd31:mpfail", 0x03); return; }
    flags = 0;
    if (mp->GetProcessorInfo(mp, bsp, &bspLoc, &flags) != EFI_SUCCESS) {
        Report(st, "Dd31:mpfail", 0x03);
        return;
    }

    /* Nothing to replay if every processor shares the BSP package. */
    {
        uptr other = 0;
        for (i = 0; i < total; i++) {
            flags = 0;
            if (mp->GetProcessorInfo(mp, i, &loc, &flags) != EFI_SUCCESS) continue;
            if (loc.Package != bspLoc.Package) { other = 1; break; }
        }
        if (other == 0) {
            Report(st, "Dd31:1pkg", 0x02);   /* single socket */
            return;
        }
    }

    /* Match A134C001 master gate: skip everything if OverClocking Feature != 1. */
    payload.CoreOffsetEncoded = 0U;
    payload.ClrOffsetEncoded  = 0U;
    payload.Pad               = 0U;
    if (!ReadSetupOffsets(st->RuntimeServices, bs,
                          &payload.CoreOffsetEncoded, &payload.ClrOffsetEncoded)) {
        Report(st, "Dd31:nocfg", 0x04);
        return;
    }

    SnapshotPackageMsrsFromBsp(&payload);
    if (!payload.ApplyTurboAndLimits &&
        payload.CoreOffsetEncoded == 0U &&
        payload.ClrOffsetEncoded == 0U) {
        Report(st, "Dd31:nocfg", 0x04);
        return;
    }

    /* Execute once on the first enabled AP of each remote physical package. */
    for (i = 0; i < total; i++) {
        u32 pIdx;
        int alreadyDone = 0;

        if (i == bsp) continue;
        flags = 0;
        if (mp->GetProcessorInfo(mp, i, &loc, &flags) != EFI_SUCCESS) continue;
        if (loc.Package == bspLoc.Package) continue;   /* BSP package already done */
        if ((flags & 1U) == 0U) continue;              /* processor not enabled */

        for (pIdx = 0; pIdx < doneCount; pIdx++) {
            if (donePkgs[pIdx] == loc.Package) {
                alreadyDone = 1;
                break;
            }
        }
        if (alreadyDone) continue;

        /* WaitEvent = NULL, Timeout = 100 ms -> synchronous execution */
        status = mp->StartupThisAP(mp, ApplyMsrOnAp, i, 0,
                                   100000, (void *)&payload, 0);
        if (status == EFI_SUCCESS && doneCount < 16U) {
            donePkgs[doneCount++] = loc.Package;
        }
    }

    /* 0x10 + n remote packages applied: the value a good flash should show. */
    diag = (u8)(0x10U + (doneCount > 0x0FU ? 0x0FU : doneCount));
    Report(st, "Dd31:applied", diag);
}

/* --------------------------------------------------------------- entry ---- */
efi_status_t EFIAPI EfiDriverEntry(void *ImageHandle, system_table_t *SystemTable)
{
    efi_status_t status;
    void *event = 0;

    (void)ImageHandle;
    if (SystemTable == 0 || SystemTable->BootServices == 0) return EFI_SUCCESS;

    /* 0xA0: proves the DXE core dispatched this driver at all. If the shell
     * still shows "no matching variables", the driver never got loaded. */
    Report(SystemTable, "Dd31:load", 0xA0);

    status = SystemTable->BootServices->CreateEventEx(
                 EVT_NOTIFY_SIGNAL,
                 TPL_CALLBACK,
                 OnReadyToBoot,
                 SystemTable,
                 &gReadyToBootGuid,
                 &event);
    if (status != EFI_SUCCESS) {
        /* Could not register: record the status code low byte for diagnosis. */
        Report(SystemTable, "Dd31:evtfail", (u8)(status & 0xFFU));
        return EFI_SUCCESS;
    }

    return EFI_SUCCESS;
}
