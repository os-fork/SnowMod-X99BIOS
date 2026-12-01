/* ============================================================================
 * J8d3MpAll.efi - companion DXE driver for the 8D3 A134C001 turbo driver
 *
 * Problem
 * -------
 * A134C001-0001-4C34-9A00-000000000001 applies its MSR writes only on the
 * bootstrap processor.  It never locates EFI_MP_SERVICES_PROTOCOL, so on a
 * dual-socket JGINYUE X99-8D3/2.5G only the socket-0 package receives:
 *
 *     MSR 0x150               OC_MAILBOX FIVR voltage offset (Plane 0 & 2)
 *     MSR 0x1AD/0x1AE/0x1AF   TURBO_RATIO_LIMIT     (all-core turbo)
 *     MSR 0x620               UNCORE_RATIO_LIMIT    (ring bus)
 *     MSR 0x610               PKG_POWER_LIMIT       (PL1 / PL2)
 *     MSR 0x194               OC_LOCK bit 20
 *
 * Timing
 * ------
 * PowerMgmt (3ffcae95) locks MSR 0x1AF[63], 0x610[63], and 0x194[20] (OC_LOCK)
 * on ALL sockets when BDS installs ExitPmAuth (a25f2fcd-...) BEFORE
 * ReadyToBoot.  Therefore we MUST run strictly after A134C001 and strictly
 * BEFORE ExitPmAuth:
 *   1. Try immediately in EfiDriverEntry (425CA10D sits right after A134C001
 *      with identical VariableWriteArch DEPEX, so A134C001 has already run).
 *   2. If EFI_MP_SERVICES_PROTOCOL is not installed yet, register a
 *      RegisterProtocolNotify callback on both ..3D08 and ..3C08 so we run as
 *      soon as CpuDxe installs MP Services (still in DXE, before ExitPmAuth).
 *   3. At ReadyToBoot, run a fallback sync if not yet done and snapshot final
 *      Socket-0 / Socket-1 MSR telemetry into NV variable J8d3Log.
 *
 * Build
 * -----
 *   ml64 /nologo /c /Fochkstk.obj chkstk.asm
 *   cl /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoJ8d3MpAll.obj J8d3MpAll.c
 *   link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry /NODEFAULTLIB
 *        /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE
 *        J8d3MpAll.obj chkstk.obj /OUT:J8d3MpAll.efi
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
 *   EDK2 upstream  : {3FDDA605-A76E-4F46-AD29-12F4531B3C08}
 *   THIS firmware  : {3FDDA605-A76E-4F46-AD29-12F4531B3D08}   (Data4[7]=0x3D)
 * ------------------------------------------------------------------------- */
static const efi_guid_t gMpServicesGuidFw =
    { 0x3FDDA605U, 0xA76EU, 0x4F46U, { 0xAD,0x29,0x12,0xF4,0x53,0x1B,0x3D,0x08 } };
static const efi_guid_t gMpServicesGuidStd =
    { 0x3FDDA605U, 0xA76EU, 0x4F46U, { 0xAD,0x29,0x12,0xF4,0x53,0x1B,0x3C,0x08 } };
/* Pointer table emits a genuine .reloc entry so PeCoffLoader can relocate cleanly. */
static const efi_guid_t * const gMpProbeOrder[2] = {
    &gMpServicesGuidFw,
    &gMpServicesGuidStd
};
static const efi_guid_t gReadyToBootGuid =
    { 0x7CE88FB3U, 0x4BD7U, 0x4679U, { 0x87,0xA8,0xA8,0xD8,0xDE,0xE5,0x0D,0x2B } };
/* Matches A134C001 bytes: 43 d6 87 ec a4 eb b5 4b a1 e5 3f 3e 36 b2 0d a9 */
static const efi_guid_t gIntelSetupGuid =
    { 0xEC87D643U, 0xEBA4U, 0x4BB5U, { 0xA1,0xE5,0x3F,0x3E,0x36,0xB2,0x0D,0xA9 } };
static const efi_guid_t gDiagGuid =
    { 0x425CA10DU, 0xE3B7U, 0x0A4FU, { 0x9C,0x3D,0x5E,0x7A,0x1B,0x2C,0x4D,0x6E } };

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
    efi_status_t (EFIAPI *RegisterProtocolNotify)(const efi_guid_t *, void *, void **);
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

/* ------------------------------------------------------ MP services ------- */
typedef struct { u32 Package; u32 Core; u32 Thread; } cpu_location_t;

typedef struct {
    u64            ProcessorId;
    u32            StatusFlag;
    cpu_location_t Location;
} efi_processor_info_t;

#define PROCESSOR_AS_BSP_BIT         0x01U
#define PROCESSOR_ENABLED_BIT        0x02U
#define PROCESSOR_HEALTH_STATUS_BIT  0x04U

typedef struct {
    efi_status_t (EFIAPI *GetNumberOfProcessors)(void *, uptr *, uptr *);
    efi_status_t (EFIAPI *GetProcessorInfo)(void *, uptr, efi_processor_info_t *);
    efi_status_t (EFIAPI *StartupAllAPs)(void *, void *, u32, void *, uptr, void *, uptr *);
    efi_status_t (EFIAPI *StartupThisAP)(void *, void *, uptr, void *, uptr, void *, u8 *);
    efi_status_t (EFIAPI *SwitchBSP)(void *, uptr, u32);
    efi_status_t (EFIAPI *EnableDisableAP)(void *, uptr, u32, u32 *);
    efi_status_t (EFIAPI *WhoAmI)(void *, uptr *);
} mp_services_t;

/* ------------------------------------------------------------- payload ---- */
#define INTEL_SETUP_SIZE   0x17C5ULL
#define OFF_OC_FEATURE     0x1619U
#define OFF_CORE_VOLT_MV   0x163FU
#define OFF_CORE_VOLT_NEG  0x1641U
#define OFF_CLR_VOLT_MV    0x167AU
#define OFF_CLR_VOLT_NEG   0x167CU

typedef struct {
    u32 ApplyTurboAndLimits;
    u32 CoreOffsetEncoded;
    u32 ClrOffsetEncoded;
    u32 ApCpuid;
    u64 Msr610;
    u64 Msr1AD;
    u64 Msr1AE;
    u64 Msr1AF;
    u64 Msr620;
    u64 Msr194;
    /* Telemetry filled by AP */
    u64 Ap194Before;
    u64 Ap194After;
    u64 Ap1AdBefore;
    u64 Ap1AdAfter;
    u64 Ap610After;
    u64 Ap8B;
} msr_payload_t;

typedef struct {
    u8  Phase;        /* 1 = Entry, 2 = MpNotify, 3 = ReadyToBoot */
    u8  Diag;         /* Same value as J8d3Dig */
    u8  LockedSkip;   /* 1 if AP 0x194[20] stayed 1 */
    u8  ApUnlocked;   /* 1 if AP passed IsUnlockedHaswellEp */
    u32 CoreEnc;
    u64 Bsp1Ad;
    u64 Bsp610;
    u64 Bsp194;
    u64 Ap194Before;
    u64 Ap194After;
    u64 Ap1AdBefore;
    u64 Ap1AdAfter;
    u64 Ap610After;
    u64 Rtb1AdSocket1;
    u64 Rtb610Socket1;
    u64 Rtb194Socket1;
} diag_log_t;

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

static int IsUnlockedHaswellEp(u32 *cpuidOut, u64 *ucodeOut)
{
    int regs[4] = { 0, 0, 0, 0 };
    u64 ucode;
    __writemsr(0x8BUL, 0ULL);
    __cpuid(regs, 1);
    if (cpuidOut) *cpuidOut = (u32)regs[0];
    ucode = __readmsr(0x8BUL);
    if (ucodeOut) *ucodeOut = ucode;
    if ((u32)regs[0] != 0x000306F2U) return 0;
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

static void EFIAPI ApplyMsrOnAp(void *ctx)
{
    msr_payload_t *p = (msr_payload_t *)ctx;
    u32 cpuid = 0;
    u64 ucode = 0;
    u64 cur194;

    p->Ap1AdBefore = __readmsr(0x1ADUL);
    p->Ap194Before = __readmsr(0x194UL);

    WriteOcMailboxOffset(0U, p->CoreOffsetEncoded);
    WriteOcMailboxOffset(2U, p->ClrOffsetEncoded);

    if (p->ApplyTurboAndLimits && IsUnlockedHaswellEp(&cpuid, &ucode)) {
        cur194 = p->Ap194Before;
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
            __writemsr(0x194UL, (cur194 & ~(1ULL << 20)) | (p->Msr194 & (1ULL << 20)));
        }
    } else {
        (void)IsUnlockedHaswellEp(&cpuid, &ucode);
    }

    p->ApCpuid    = cpuid;
    p->Ap8B       = ucode;
    p->Ap1AdAfter = __readmsr(0x1ADUL);
    p->Ap610After = __readmsr(0x610UL);
    p->Ap194After = __readmsr(0x194UL);
}

typedef struct {
    u64 Msr1AD;
    u64 Msr610;
    u64 Msr194;
} rtb_probe_t;

static void EFIAPI ProbeMsrOnAp(void *ctx)
{
    rtb_probe_t *r = (rtb_probe_t *)ctx;
    r->Msr1AD = __readmsr(0x1ADUL);
    r->Msr610 = __readmsr(0x610UL);
    r->Msr194 = __readmsr(0x194UL);
}

static void SnapshotPackageMsrsFromBsp(msr_payload_t *p)
{
    p->ApplyTurboAndLimits = IsUnlockedHaswellEp(0, 0) ? 1U : 0U;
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

static void WriteDiag(runtime_services_t *rt, u8 value)
{
    u16 name[8];
    if (rt == 0 || rt->SetVariable == 0) return;
    name[0] = L'J'; name[1] = L'8'; name[2] = L'd'; name[3] = L'3';
    name[4] = L'D'; name[5] = L'i'; name[6] = L'g'; name[7] = 0;
    rt->SetVariable(name, &gDiagGuid, 7U /* NV|BS|RT */, 1, &value);
}

static void WriteDiagLog(runtime_services_t *rt, const diag_log_t *logData)
{
    u16 name[8];
    if (rt == 0 || rt->SetVariable == 0 || logData == 0) return;
    name[0] = L'J'; name[1] = L'8'; name[2] = L'd'; name[3] = L'3';
    name[4] = L'L'; name[5] = L'o'; name[6] = L'g'; name[7] = 0;
    rt->SetVariable(name, &gDiagGuid, 7U /* NV|BS|RT */, sizeof(*logData), logData);
}

/* Non-zero sentinel prevents MSVC from emitting a RawSize=0 .bss/.data section. */
static u32        gSyncState[2] = { 1U, 0U };
static diag_log_t gDiagLog      = { 1U };

static int TryLocateMp(boot_services_t *bs, mp_services_t **mpOut)
{
    mp_services_t *mp = 0;
    efi_status_t status;

    status = bs->LocateProtocol(gMpProbeOrder[0], 0, (void **)&mp);
    if (status != EFI_SUCCESS || mp == 0) {
        mp = 0;
        status = bs->LocateProtocol(gMpProbeOrder[1], 0, (void **)&mp);
    }
    if (status != EFI_SUCCESS || mp == 0) {
        *mpOut = 0;
        return 0;
    }
    *mpOut = mp;
    return 1;
}

/* Returns 1 if MP Services was found and sync ran (or cleanly exited); 0 if MP not ready. */
static int RunSync(system_table_t *st, u8 phase)
{
    boot_services_t *bs;
    mp_services_t *mp = 0;
    efi_status_t status;
    uptr total = 0, enabled = 0, bsp = 0, i;
    efi_processor_info_t bspInfo, info;
    u32 donePkgs[16];
    u32 doneCount = 0;
    msr_payload_t payload;
    u8 diag = 0;

    if (gSyncState[1] != 0U) return 1;
    if (st == 0 || st->BootServices == 0) return 0;
    bs = st->BootServices;

    if (!TryLocateMp(bs, &mp)) {
        return 0;
    }

    gSyncState[1] = 1U;
    gDiagLog.Phase = phase;

    if (mp->GetNumberOfProcessors(mp, &total, &enabled) != EFI_SUCCESS) {
        gDiagLog.Diag = 0x03;
        WriteDiag(st->RuntimeServices, 0x03);
        WriteDiagLog(st->RuntimeServices, &gDiagLog);
        return 1;
    }
    if (total <= 1) {
        gDiagLog.Diag = 0x02;
        WriteDiag(st->RuntimeServices, 0x02);
        WriteDiagLog(st->RuntimeServices, &gDiagLog);
        return 1;
    }

    if (mp->WhoAmI(mp, &bsp) != EFI_SUCCESS || bsp >= total) {
        gDiagLog.Diag = 0x03;
        WriteDiag(st->RuntimeServices, 0x03);
        WriteDiagLog(st->RuntimeServices, &gDiagLog);
        return 1;
    }

    bspInfo.ProcessorId = 0ULL; bspInfo.StatusFlag = 0U;
    bspInfo.Location.Package = 0U; bspInfo.Location.Core = 0U; bspInfo.Location.Thread = 0U;
    if (mp->GetProcessorInfo(mp, bsp, &bspInfo) != EFI_SUCCESS) {
        gDiagLog.Diag = 0x03;
        WriteDiag(st->RuntimeServices, 0x03);
        WriteDiagLog(st->RuntimeServices, &gDiagLog);
        return 1;
    }

    {
        uptr other = 0;
        for (i = 0; i < total; i++) {
            info.ProcessorId = 0ULL; info.StatusFlag = 0U;
            info.Location.Package = 0U; info.Location.Core = 0U; info.Location.Thread = 0U;
            if (mp->GetProcessorInfo(mp, i, &info) != EFI_SUCCESS) continue;
            if (info.Location.Package != bspInfo.Location.Package) { other = 1; break; }
        }
        if (other == 0) {
            gDiagLog.Diag = 0x02;
            WriteDiag(st->RuntimeServices, 0x02);
            WriteDiagLog(st->RuntimeServices, &gDiagLog);
            return 1;
        }
    }

    payload.CoreOffsetEncoded = 0U;
    payload.ClrOffsetEncoded  = 0U;
    payload.ApCpuid           = 0U;
    payload.Ap194Before       = 0ULL;
    payload.Ap194After        = 0ULL;
    payload.Ap1AdBefore       = 0ULL;
    payload.Ap1AdAfter        = 0ULL;
    payload.Ap610After        = 0ULL;
    payload.Ap8B              = 0ULL;

    if (!ReadSetupOffsets(st->RuntimeServices, bs,
                          &payload.CoreOffsetEncoded, &payload.ClrOffsetEncoded)) {
        gDiagLog.Diag = 0x04;
        WriteDiag(st->RuntimeServices, 0x04);
        WriteDiagLog(st->RuntimeServices, &gDiagLog);
        return 1;
    }

    SnapshotPackageMsrsFromBsp(&payload);
    gDiagLog.CoreEnc = payload.CoreOffsetEncoded;
    gDiagLog.Bsp1Ad  = payload.Msr1AD;
    gDiagLog.Bsp610  = payload.Msr610;
    gDiagLog.Bsp194  = payload.Msr194;

    if (!payload.ApplyTurboAndLimits &&
        payload.CoreOffsetEncoded == 0U &&
        payload.ClrOffsetEncoded == 0U) {
        gDiagLog.Diag = 0x05;
        WriteDiag(st->RuntimeServices, 0x05);
        WriteDiagLog(st->RuntimeServices, &gDiagLog);
        return 1;
    }

    for (i = 0; i < total; i++) {
        u32 pIdx;
        int alreadyDone = 0;

        if (i == bsp) continue;
        info.ProcessorId = 0ULL; info.StatusFlag = 0U;
        info.Location.Package = 0U; info.Location.Core = 0U; info.Location.Thread = 0U;
        if (mp->GetProcessorInfo(mp, i, &info) != EFI_SUCCESS) continue;
        if (info.Location.Package == bspInfo.Location.Package) continue;
        if ((info.StatusFlag & PROCESSOR_ENABLED_BIT) == 0U) continue;

        for (pIdx = 0; pIdx < doneCount; pIdx++) {
            if (donePkgs[pIdx] == info.Location.Package) {
                alreadyDone = 1;
                break;
            }
        }
        if (alreadyDone) continue;

        status = mp->StartupThisAP(mp, ApplyMsrOnAp, i, 0,
                                   100000, (void *)&payload, 0);
        if (status == EFI_SUCCESS && doneCount < 16U) {
            donePkgs[doneCount++] = info.Location.Package;
            if (doneCount == 1U) {
                gDiagLog.Ap194Before = payload.Ap194Before;
                gDiagLog.Ap194After  = payload.Ap194After;
                gDiagLog.Ap1AdBefore = payload.Ap1AdBefore;
                gDiagLog.Ap1AdAfter  = payload.Ap1AdAfter;
                gDiagLog.Ap610After  = payload.Ap610After;
                gDiagLog.ApUnlocked  = (payload.ApCpuid == 0x000306F2U && (payload.Ap8B >> 32) == 0ULL) ? 1U : 0U;
                gDiagLog.LockedSkip  = ((payload.Ap194Before & (1ULL << 20)) != 0ULL &&
                                        (payload.Ap194After  & (1ULL << 20)) != 0ULL &&
                                        payload.Ap1AdBefore == payload.Ap1AdAfter) ? 1U : 0U;
            }
        }
    }

    diag = (u8)(0x10U + (doneCount > 0x0FU ? 0x0FU : doneCount));
    gDiagLog.Diag = diag;
    WriteDiag(st->RuntimeServices, diag);
    WriteDiagLog(st->RuntimeServices, &gDiagLog);
    return 1;
}

static void EFIAPI OnMpProtocol(void *Event, void *Context)
{
    (void)Event;
    (void)RunSync((system_table_t *)Context, 2);
}

static void EFIAPI OnReadyToBoot(void *Event, void *Context)
{
    system_table_t *st = (system_table_t *)Context;
    mp_services_t *mp = 0;
    uptr total = 0, enabled = 0, bsp = 0, i;
    efi_processor_info_t bspInfo, info;
    rtb_probe_t probe;

    (void)Event;
    if (st == 0 || st->BootServices == 0) return;

    if (gSyncState[1] == 0U) {
        if (!RunSync(st, 3)) {
            gDiagLog.Phase = 3;
            gDiagLog.Diag  = 0x01;
            WriteDiag(st->RuntimeServices, 0x01);
            WriteDiagLog(st->RuntimeServices, &gDiagLog);
            return;
        }
    }

    /* Probe post-ExitPmAuth final Socket-1 MSR state into J8d3Log. */
    if (!TryLocateMp(st->BootServices, &mp)) return;
    if (mp->GetNumberOfProcessors(mp, &total, &enabled) != EFI_SUCCESS || total <= 1) return;
    if (mp->WhoAmI(mp, &bsp) != EFI_SUCCESS || bsp >= total) return;
    bspInfo.ProcessorId = 0ULL; bspInfo.StatusFlag = 0U;
    bspInfo.Location.Package = 0U; bspInfo.Location.Core = 0U; bspInfo.Location.Thread = 0U;
    if (mp->GetProcessorInfo(mp, bsp, &bspInfo) != EFI_SUCCESS) return;

    for (i = 0; i < total; i++) {
        if (i == bsp) continue;
        info.ProcessorId = 0ULL; info.StatusFlag = 0U;
        info.Location.Package = 0U; info.Location.Core = 0U; info.Location.Thread = 0U;
        if (mp->GetProcessorInfo(mp, i, &info) != EFI_SUCCESS) continue;
        if (info.Location.Package == bspInfo.Location.Package) continue;
        if ((info.StatusFlag & PROCESSOR_ENABLED_BIT) == 0U) continue;

        probe.Msr1AD = 0ULL; probe.Msr610 = 0ULL; probe.Msr194 = 0ULL;
        if (mp->StartupThisAP(mp, ProbeMsrOnAp, i, 0, 100000, &probe, 0) == EFI_SUCCESS) {
            gDiagLog.Rtb1AdSocket1 = probe.Msr1AD;
            gDiagLog.Rtb610Socket1 = probe.Msr610;
            gDiagLog.Rtb194Socket1 = probe.Msr194;
            WriteDiagLog(st->RuntimeServices, &gDiagLog);
        }
        break;
    }
}

/* --------------------------------------------------------------- entry ---- */
efi_status_t EFIAPI EfiDriverEntry(void *ImageHandle, system_table_t *SystemTable)
{
    boot_services_t *bs;
    void *evFw = 0, *evStd = 0, *evRtb = 0;
    void *regFw = 0, *regStd = 0;

    (void)ImageHandle;
    if (SystemTable == 0 || SystemTable->BootServices == 0) return EFI_SUCCESS;
    bs = SystemTable->BootServices;

    /* Run immediately if MP Services is already installed (post-A134C001, pre-ExitPmAuth). */
    if (!RunSync(SystemTable, 1)) {
        if (bs->CreateEvent(EVT_NOTIFY_SIGNAL, TPL_CALLBACK, OnMpProtocol, SystemTable, &evFw) == EFI_SUCCESS && evFw != 0) {
            bs->RegisterProtocolNotify(gMpProbeOrder[0], evFw, &regFw);
        }
        if (bs->CreateEvent(EVT_NOTIFY_SIGNAL, TPL_CALLBACK, OnMpProtocol, SystemTable, &evStd) == EFI_SUCCESS && evStd != 0) {
            bs->RegisterProtocolNotify(gMpProbeOrder[1], evStd, &regStd);
        }
    }

    bs->CreateEventEx(EVT_NOTIFY_SIGNAL, TPL_CALLBACK, OnReadyToBoot,
                      SystemTable, &gReadyToBootGuid, &evRtb);

    return EFI_SUCCESS;
}
