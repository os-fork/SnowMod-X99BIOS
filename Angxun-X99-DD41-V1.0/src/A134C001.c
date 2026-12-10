/* ============================================================================
 * A134C001.c -- SnowMod A134C001 v5 dynamic all-core turbo / undervolt driver
 *               Angxun X99-DD41 V1.0 ($FID X9D41005) build,
 *               IntelSetup DataSize 0x17EC
 *
 * GUID : A134C001-0001-4C34-9A00-000000000001
 * DEPEX: EFI_VARIABLE_WRITE_ARCH_PROTOCOL  (665E3FF6-46CC-11D4-9A38-0090273FC14D)
 *        AND gEfiCpuCsrAccessProtocolGuid (0067835F-9A50-433A-8CBB-852078197814)
 *        -- the VariableWrite GUID is the one actually present in DD41ZH.ROM
 *           (and in 8D3ZH.ROM / DD31ZH.ROM, verified on real hardware).  Not
 *           the EDK2 1E5668E2-8481-11D4-BCF1-0080C73C8881 spelling, which this
 *           Aptio V tree never installs.  CpuCsrAccess is produced by FFS
 *           06D20D84-A032-4E25-969A-346D255E46D1 (no DEPEX of its own), so it
 *           is published early in DXE and the AND() never dead-locks.
 *
 * Behaviour (MOD_SPEC 4.3 v5)
 *   1. GetVariable("IntelSetup") must return exactly 0x17EC bytes, otherwise
 *      NOTHING is written.  If OverClocking Feature (0x163F) == 0 the driver
 *      also skips every MSR write (safe bypass).
 *   2. wrmsr(0x8B,0) -> cpuid(1) -> rdmsr(0x8B): only CPUID 0x306F2 with
 *      EDX (ucode revision high dword) == 0 may touch 0x1AD/0x1AE/0x1AF/0x620.
 *   3. IA (0x80000011) / CLR (0x80000211) / SA (0x80000310 probe -> 0x80000311)
 *      negative offsets, Prefix==1 ([-]) and 5..110 mV only, 1/1024 V encoded in
 *      MSR 0x150[31:21]; RUN_BUSY (bit63) is polled before and after each access
 *      and the DL status byte must be 0.
 *   4. MSR 0x610: if bit63 (Lock) is set -> skip.  Otherwise PL1/PL2 come from
 *      IntelSetup (Long/Short Dur Pwr Limit + enables, 0/Auto -> 220/250 W,
 *      clamped to 300/350 W, PL2 >= PL1), converted with MSR 0x606[3:0] power
 *      unit, and written as a read-modify-write that only touches
 *      PL1[14:0]/EN1[15] and PL2[46:32]/EN2[47]; Tau/Clamp are preserved and
 *      bit63 is never set.
 *   5. The very same encoded PL1/PL2 words are mirrored into Socket 0's PCU
 *      CSR space through EFI_CPU_CSR_ACCESS_PROTOCOL (0067835F-9A50-433A-8CBB-
 *      852078197814, produced by the firmware's own CpuCsrAccess DXE driver):
 *          0xA0040E8 = (old & 0xFFFF0000) | BIT15 | (pl1_raw & 0x7FFF)
 *          0xA0040EC = (old & 0x7FFF0000) | BIT15 | (pl2_raw & 0x7FFF)
 *      0xA0040EC[31] is the PCU lock bit: when set the pair is left untouched
 *      and bit31 is NEVER set by this driver.
 *   6. MSR 0x194[20] (OC_LOCK) is cleared before the writes and set at the end.
 *
 * Build (MSVC 2022 x64, no CRT):
 *   ml64 /nologo /c /Fochkstk.obj chkstk.asm
 *   cl /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoA134C001.obj A134C001.c
 *   link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry
 *        /NODEFAULTLIB /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE
 *        A134C001.obj chkstk.obj /OUT:A134C001.efi
 * ==========================================================================*/
typedef unsigned long long u64;
typedef unsigned int       u32;
typedef unsigned short     u16;
typedef unsigned char      u8;
typedef unsigned long long uptr;
typedef u64                efi_status_t;

#define EFIAPI __cdecl
#define EFI_SUCCESS 0ULL

/* MSVC intrinsics, declared locally to avoid <intrin.h>/CRT */
unsigned __int64 __readmsr(unsigned long);
void             __writemsr(unsigned long, unsigned __int64);
void             __cpuid(int[4], int);

typedef struct { u32 a; u16 b; u16 c; u8 d[8]; } efi_guid_t;

static const efi_guid_t gIntelSetupGuid =
    { 0xEC87D643U, 0xEBA4U, 0x4BB5U, { 0xA1,0xE5,0x3F,0x3E,0x36,0xB2,0x0D,0xA9 } };
static const efi_guid_t gDiagGuid =
    { 0xA134C001U, 0x0001U, 0x4C34U, { 0x9A,0x00,0x00,0x00,0x00,0x00,0x00,0x01 } };
/* CpuCsrAccess producer: FFS 06D20D84-A032-4E25-969A-346D255E46D1 (FV_MAIN). */
static const efi_guid_t gCpuCsrGuid =
    { 0x0067835FU, 0x9A50U, 0x433AU, { 0x8C,0xBB,0x85,0x20,0x78,0x19,0x78,0x14 } };
/* Real pointer constants: force the linker to emit a non-empty .reloc section
 * (UEFI PeCoffLoader rejects images with IMAGE_FILE_RELOCS_STRIPPED). */
static const efi_guid_t * const gGuidTable[3] = { &gIntelSetupGuid, &gDiagGuid, &gCpuCsrGuid };

typedef struct {
    u64 Signature; u32 Revision; u32 HeaderSize; u32 Crc32; u32 Reserved;
} table_header_t;

typedef struct {
    table_header_t Hdr;
    void *GetTime; void *SetTime; void *GetWakeupTime; void *SetWakeupTime;
    void *SetVirtualAddressMap; void *ConvertPointer;
    efi_status_t (EFIAPI *GetVariable)(u16 *, const efi_guid_t *, u32 *, uptr *, void *);
    void *GetNextVariableName;
    efi_status_t (EFIAPI *SetVariable)(u16 *, const efi_guid_t *, u32, uptr, const void *);
} runtime_services_t;

/* EFI_BOOT_SERVICES up to (and including) LocateProtocol().  Only that single
 * entry point is ever used here, but every preceding slot must be modelled
 * exactly, otherwise the indirect call lands on the wrong service. */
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

/* ---- EFI_CPU_CSR_ACCESS_PROTOCOL ----------------------------------------
 * Layout taken from the actual call sites inside PpmInitialize (3FFCAE95):
 *     call qword ptr [rbp+8]    ; ReadCpuCsr (SocId=cl, BoxInst=dl, Off=r8d)
 *     call qword ptr [rbp+0x10] ; WriteCpuCsr(SocId, BoxInst, Off, Data=r9d)
 * so the vtable is GetCpuCsrAddress @+0x00, ReadCpuCsr @+0x08,
 * WriteCpuCsr @+0x10 (three 8-byte slots in x64).
 * ------------------------------------------------------------------------- */
typedef u32 (EFIAPI *CPU_CSR_READ)(u8 SocId, u8 BoxInst, u32 RegOffset);
typedef void (EFIAPI *CPU_CSR_WRITE)(u8 SocId, u8 BoxInst, u32 RegOffset, u32 Data);
typedef struct {
    void          *GetCpuCsrAddress;   /* +0x00 */
    CPU_CSR_READ   ReadCpuCsr;         /* +0x08 */
    CPU_CSR_WRITE  WriteCpuCsr;        /* +0x10 */
} EFI_CPU_CSR_ACCESS_PROTOCOL;

/* ---- Angxun X99-DD41 V1.0 IntelSetup (0x17EC) field map (phase-0 measured) --
 * Widths taken from the Platform IFR form package, not guessed:
 *   0x1661 Core Max OC Ratio   Numeric Size 8   (1 byte)
 *   0x1665 Core Voltage Offset Numeric Size 16  (2 bytes)
 *   0x1667 Core offset prefix  OneOf   Size 8   (1 byte)
 *   0x169C CLR Max OC Ratio    Numeric Size 8   (1 byte)
 *   0x16A0 CLR Voltage Offset  Numeric Size 16  (2 bytes)
 *   0x16A2 CLR offset prefix   OneOf   Size 8   (1 byte)
 *   0x16A5 SA/Uncore Offset    Numeric Size 16  (2 bytes)
 *   0x16A7 SA offset prefix    OneOf   Size 8   (1 byte)
 *   0x17C8 CLR Min Ratio       Numeric Size 8   (1 byte)
 *   0x13D6 Long Dur Pwr Limit  Numeric Size 16  (2 bytes)
 *   0x13D8 Long Pwr Limit Ovrd OneOf   Size 8   (1 byte)
 *   0x13DC Short Dur Pwr Limit En OneOf Size 8  (1 byte)
 *   0x13DD Short Dur Pwr Limit Numeric Size 16  (2 bytes)
 * ------------------------------------------------------------------------- */
#define INTEL_SETUP_SIZE      0x17ECU
#define OFF_OC_FEATURE        0x163FU
#define OFF_CORE_MAX_RATIO    0x1661U
#define OFF_CORE_VOLT_MV      0x1665U
#define OFF_CORE_VOLT_NEG     0x1667U
#define OFF_PL1_EN            0x13D8U
#define OFF_PL1_VAL           0x13D6U
#define OFF_PL2_EN            0x13DCU
#define OFF_PL2_VAL           0x13DDU
#define OFF_CLR_MAX_RATIO     0x169CU
#define OFF_CLR_VOLT_MV       0x16A0U
#define OFF_CLR_VOLT_NEG      0x16A2U
#define OFF_CLR_MIN_RATIO     0x17C8U
#define OFF_SA_VOLT_MV        0x16A5U
#define OFF_SA_VOLT_NEG       0x16A7U

#define DOMAIN_IA   0U
#define DOMAIN_CLR  2U
#define DOMAIN_SA   3U

#define MC_GATE_OK      0x00000002U
#define DIAG_OC_OFF     0x00000001U
#define DIAG_IA_UV      0x00000004U
#define DIAG_CLR_UV     0x00000008U
#define DIAG_SA_UV      0x00000010U
#define DIAG_PL610      0x00000020U
#define DIAG_PL_LOCKED  0x00000040U
#define DIAG_OCLOCK     0x00000080U
#define DIAG_TURBO      0x00000100U
#define DIAG_CSR0       0x00000200U   /* socket 0 PCU CSR PL1/PL2 mirrored */
#define DIAG_CSR0_LOCK  0x00000400U   /* 0x0A0040EC[31] set -> CSR left alone */

/* Non-zero sentinel keeps this array in .data with a real RawSize (no .bss). */
static u8  gSetup[INTEL_SETUP_SIZE] = { 0xA5 };
static u32 gDiag = 0;

static u16 Rd16(const u8 *p) { return (u16)(p[0] | ((u16)p[1] << 8)); }
static u32 Rd32(const u8 *p)
{
    return (u32)p[0] | ((u32)p[1] << 8) | ((u32)p[2] << 16) | ((u32)p[3] << 24);
}

static void SetDiag(runtime_services_t *rt, u32 value)
{
    u16 name[12];
    static const char tag[] = "Dd41A134Dig";
    int i;
    if (rt == 0 || rt->SetVariable == 0) return;
    for (i = 0; i < 12; i++) name[i] = (u16)(u8)tag[i];
    rt->SetVariable(name, &gDiagGuid, 7U /* NV|BS|RT */, 4, &value);
}

/* --------------------------------------------------------------- MSR 150 -- */
static int WaitRunBusy(void)
{
    u32 spins;
    for (spins = 0; spins < 1000000U; spins++) {
        if ((__readmsr(0x150UL) & (1ULL << 63)) == 0ULL) return 1;
        _mm_pause();
    }
    return 0;
}

/* 11-bit two's-complement 1/1024 V field at MSR 0x150[31:21]. */
static u32 EncodeNegMv(u32 mv)
{
    u32 units, field;
    if (mv < 5U || mv > 110U) return 0U;
    units = (mv * 1024U + 500U) / 1000U;      /* 60 mV -> 61 */
    if (units == 0U || units > 1023U) return 0U;
    field = (0x800U - units) & 0x7FFU;         /* negative -> two's complement */
    return field << 21;
}

/* Returns 1 when the domain accepted the offset. */
static int ApplyDomain(u32 domain, u32 encoded)
{
    u64 cmd, resp;
    u32 low, i;

    if (encoded == 0U) return 0;

    /* probe / read command: 0x80000010 | (domain << 8) */
    cmd = ((u64)(0x80000010U | (domain << 8))) << 32;
    if (!WaitRunBusy()) return 0;
    __writemsr(0x150UL, cmd);
    if (!WaitRunBusy()) return 0;
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return 0;   /* DL != 0 -> unsupported */
    low = (u32)(resp & 0x1FFFFFULL);
    low |= encoded;

    /* write command: 0x80000011 | (domain << 8) */
    cmd = ((u64)(0x80000011U | (domain << 8))) << 32 | (u64)low;
    for (i = 0; i < 3U; i++) {
        if (!WaitRunBusy()) return 0;
        __writemsr(0x150UL, cmd);
        if (!WaitRunBusy()) return 0;
        resp = __readmsr(0x150UL);
        if (((resp >> 32) & 0xFFULL) == 0ULL) return 1;
        cmd = ((u64)(0x80000011U | (domain << 8))) << 32 | (u64)((u32)(resp & 0x1FFFFFULL) | encoded);
    }
    return 0;
}

/* --------------------------------------------------------------- turbo ---- */
static u32 MaxTurboRatio(u64 msr)
{
    u32 i, best = 0, v;
    for (i = 0; i < 8U; i++) {
        v = (u32)((msr >> (i * 8)) & 0xFFULL);
        if (v > best && v < 0x80U) best = v;
    }
    return best;
}

static u64 FillTurboRatio(u64 msr, u32 ratio)
{
    u32 i;
    for (i = 0; i < 8U; i++) {
        u64 mask = 0xFFULL << (i * 8);
        msr = (msr & ~mask) | ((u64)ratio << (i * 8));
    }
    return msr;
}

static void ApplyTurbo(const u8 *s)
{
    u64 msr1ad = __readmsr(0x1ADUL);
    u64 msr1ae = __readmsr(0x1AEUL);
    u64 msr1af = __readmsr(0x1AFUL);
    u64 msr620 = __readmsr(0x620UL);
    u32 ratio = MaxTurboRatio(msr1ad);
    /* 0x1661 / 0x169C / 0x17C8 are IFR "Size: 8" numerics -> single byte.  A
     * 16-bit read would fold the neighbouring field into the ratio. */
    u32 ocRatio = (u32)s[OFF_CORE_MAX_RATIO];
    u32 clrMax = (u32)s[OFF_CLR_MAX_RATIO];
    u32 clrMin = (u32)s[OFF_CLR_MIN_RATIO];
    u32 mn, mx;

    if (ratio == 0U) ratio = 0x1EU;                  /* sane fallback, never 0 */
    if (ocRatio >= 8U && ocRatio <= 0x4FU) ratio = ocRatio;

    __writemsr(0x1ADUL, FillTurboRatio(msr1ad, ratio));
    __writemsr(0x1AEUL, FillTurboRatio(msr1ae, ratio));
    /* 0x1AF is the third turbo-ratio-limit bank and it MUST get the same
     * per-core ratio fill: on a 18-core E5-2696 v3 the 17th/18th core ratio
     * lives here, and leaving it untouched keeps the fused 22x so the all-core
     * turbo collapses back to the stock bins.  0x1AF[63] = 1 makes the later
     * PpmInitialize skip re-programming. */
    __writemsr(0x1AFUL, FillTurboRatio(msr1af, ratio) | (1ULL << 63));

    /* MSR 0x620 (MSR_UNCORE_RATIO_LIMIT): [6:0] = MAX_RATIO, [14:8] = MIN_RATIO. */
    mx = (u32)(msr620 & 0x7FULL);
    mn = (u32)((msr620 >> 8) & 0x7FULL);
    if (mx == 0U) mx = 0x1EU;
    if (clrMax >= 8U && clrMax <= 0x4FU) mx = clrMax;
    if (clrMin != 0x0CU) {                           /* 0x0C = "Auto" default */
        u32 cm = clrMin & 0xFFU;
        if (cm >= 8U && cm <= 0x4FU) mn = cm;
    } else if (mn == 0U) {
        mn = 0x0CU;
    }
    if (mn > mx) mn = mx;
    msr620 = (msr620 & ~0x7FFFULL) | (u64)(mx & 0x7FU) | ((u64)(mn & 0x7FU) << 8);
    __writemsr(0x620UL, msr620);
}

/* ------------------------------------------------------------ 0x610 RMW --- */
static void ApplyPowerLimit(const u8 *s, u32 *diag, u32 *pl1Raw, u32 *pl2Raw)
{
    u64 msr610 = __readmsr(0x610UL);
    u64 msr606;
    u32 unit, pl1, pl2, v1, v2;
    u16 raw1 = Rd16(s + OFF_PL1_VAL);
    u16 raw2 = Rd16(s + OFF_PL2_VAL);

    *pl1Raw = 0U;
    *pl2Raw = 0U;

    pl1 = (s[OFF_PL1_EN] == 1U && raw1 != 0U) ? (u32)raw1 : 220U;
    pl2 = (s[OFF_PL2_EN] == 1U && raw2 != 0U) ? (u32)raw2 : 250U;
    if (pl1 > 300U) pl1 = 300U;
    if (pl2 > 350U) pl2 = 350U;
    if (pl2 < pl1) pl2 = pl1;

    msr606 = __readmsr(0x606UL);
    unit = (u32)(msr606 & 0xFULL);
    if (unit > 10U) unit = 10U;
    /* MSR 0x610 PL1[14:0]/PL2[46:32] are expressed in 1/2^unit watts, so the
     * Watt -> MSR conversion is a LEFT shift (unit=3: 220 W -> 1760).  The old
     * "pl1 >> unit" encoded 220 W as 27 (= 3.375 W) and the package throttled
     * to the minimum immediately.  pl1/pl2 are already clamped to <=300/<=350 W
     * and unit is <=10, so the 64-bit intermediate cannot overflow; the 15-bit
     * field clamp is applied afterwards. */
    v1 = (u32)((u64)pl1 << unit);
    v2 = (u32)((u64)pl2 << unit);
    if (v1 > 0x7FFFU) v1 = 0x7FFFU;
    if (v2 > 0x7FFFU) v2 = 0x7FFFU;
    if (v1 == 0U) v1 = 1U;
    if (v2 == 0U) v2 = 1U;

    /* Published even when MSR 0x610 is already locked: the PCU CSR mirror at
     * 0x0A0040E8/EC carries its own lock bit and uses the same encoding. */
    *pl1Raw = v1;
    *pl2Raw = v2;

    if ((msr610 & (1ULL << 63)) != 0ULL) {
        *diag |= DIAG_PL_LOCKED;
        return;
    }

    msr610 &= ~((0x7FFFULL) | (1ULL << 15));
    msr610 |= (u64)v1 | (1ULL << 15);
    msr610 &= ~((0x7FFFULL << 32) | (1ULL << 47));
    msr610 |= ((u64)v2 << 32) | (1ULL << 47);
    msr610 &= ~(1ULL << 63);
    __writemsr(0x610UL, msr610);
    *diag |= DIAG_PL610;
}

/* ------------------------------------------------- PCU CSR PL1/PL2 mirror --
 * Socket-local PCU registers, same 1/2^unit watt encoding as MSR 0x610:
 *   0x0A0040E8 : [31:16] preserved, [15] = PL1 enable, [14:0] = PL1
 *   0x0A0040EC : [30:16] preserved, [31] = LOCK (never set by us),
 *                [15] = PL2 enable, [14:0] = PL2
 * Returns 1 when the pair was written, 0 when the protocol is absent or the
 * PCU already latched its lock bit.
 * ------------------------------------------------------------------------- */
static int ApplyCsrRapl(boot_services_t *bs, u32 pl1Raw, u32 pl2Raw, u32 *diag)
{
    EFI_CPU_CSR_ACCESS_PROTOCOL *csr = 0;
    efi_status_t status;
    u32 ec, e8;

    if (bs == 0 || bs->LocateProtocol == 0) return 0;
    if (pl1Raw == 0U && pl2Raw == 0U) return 0;
    status = bs->LocateProtocol(&gCpuCsrGuid, 0, (void **)&csr);
    if (status != EFI_SUCCESS || csr == 0) return 0;
    if (csr->ReadCpuCsr == 0 || csr->WriteCpuCsr == 0) return 0;

    ec = csr->ReadCpuCsr(0U, 0U, 0x0A0040ECU);
    if ((ec & 0x80000000U) != 0U) {          /* PCU locked: do not touch */
        *diag |= DIAG_CSR0_LOCK;
        return 0;
    }
    e8 = csr->ReadCpuCsr(0U, 0U, 0x0A0040E8U);
    csr->WriteCpuCsr(0U, 0U, 0x0A0040E8U,
                     (e8 & 0xFFFF0000U) | (1U << 15) | (pl1Raw & 0x7FFFU));
    /* bit31 stays 0: the package power limit must stay re-programmable so the
     * second socket (Js8d3MpAll) and a warm reset can still update it. */
    csr->WriteCpuCsr(0U, 0U, 0x0A0040ECU,
                     (ec & 0x7FFF0000U) | (1U << 15) | (pl2Raw & 0x7FFFU));
    *diag |= DIAG_CSR0;
    return 1;
}

/* --------------------------------------------------------------- entry ---- */
efi_status_t EFIAPI EfiDriverEntry(void *ImageHandle, system_table_t *SystemTable)
{
    runtime_services_t *rt;
    efi_status_t status;
    uptr size;
    u32 attr = 0;
    u32 diag = 0;
    u32 cpuidEax = 0, ucodeEdx = 0;
    int gate = 0;
    int regs[4];
    u64 ucode;
    u64 msr194;
    u16 varName[11];
    static const char tag[] = "IntelSetup";
    int i;

    (void)ImageHandle;
    if (SystemTable == 0 || SystemTable->RuntimeServices == 0) return EFI_SUCCESS;
    if (gGuidTable[0] == 0 || gGuidTable[1] == 0) return EFI_SUCCESS;
    rt = SystemTable->RuntimeServices;
    if (rt->GetVariable == 0) return EFI_SUCCESS;

    for (i = 0; i < 11; i++) varName[i] = (u16)(u8)tag[i];

    size = INTEL_SETUP_SIZE;
    status = rt->GetVariable(varName, &gIntelSetupGuid, &attr, &size, gSetup);
    if (status != EFI_SUCCESS || size != (uptr)INTEL_SETUP_SIZE) {
        gDiag = 0x80000000U;
        SetDiag(rt, gDiag);
        return EFI_SUCCESS;                 /* hard stop: never blind-write */
    }

    if (gSetup[OFF_OC_FEATURE] != 1U) {
        gDiag = DIAG_OC_OFF;
        SetDiag(rt, gDiag);
        return EFI_SUCCESS;                 /* OverClocking Feature == 0 */
    }

    /* Unlock OC_LOCK so the mailbox / turbo MSRs are writable. */
    msr194 = __readmsr(0x194UL);
    if ((msr194 & (1ULL << 20)) != 0ULL) {
        __writemsr(0x194UL, msr194 & ~(1ULL << 20));
        msr194 = __readmsr(0x194UL);
    }

    /* Microcode gate: wrmsr(0x8B,0) -> cpuid(1) -> rdmsr(0x8B). */
    __writemsr(0x8BUL, 0ULL);
    __cpuid(regs, 1);
    ucode = __readmsr(0x8BUL);
    cpuidEax = (u32)regs[0];
    ucodeEdx = (u32)(ucode >> 32);
    if (cpuidEax == 0x000306F2U && ucodeEdx == 0U) {
        gate = 1;
        diag |= MC_GATE_OK;
        ApplyTurbo(gSetup);
        diag |= DIAG_TURBO;
    }

    /* IA / CLR / SA negative offsets, Prefix must be 1 ([-]). */
    if (gSetup[OFF_CORE_VOLT_NEG] == 1U) {
        u32 mv = (u32)Rd16(gSetup + OFF_CORE_VOLT_MV);
        u32 enc = EncodeNegMv(mv);
        if (enc != 0U && ApplyDomain(DOMAIN_IA, enc)) diag |= DIAG_IA_UV;
    }
    if (gSetup[OFF_CLR_VOLT_NEG] == 1U) {
        u32 mv = (u32)Rd16(gSetup + OFF_CLR_VOLT_MV);
        u32 enc = EncodeNegMv(mv);
        if (enc != 0U && ApplyDomain(DOMAIN_CLR, enc)) diag |= DIAG_CLR_UV;
    }
    if (gSetup[OFF_SA_VOLT_NEG] == 1U) {
        u32 mv = (u32)Rd16(gSetup + OFF_SA_VOLT_MV);
        u32 enc = EncodeNegMv(mv);
        if (enc != 0U && ApplyDomain(DOMAIN_SA, enc)) diag |= DIAG_SA_UV;
    }

    {
        u32 pl1Raw = 0U, pl2Raw = 0U;
        ApplyPowerLimit(gSetup, &diag, &pl1Raw, &pl2Raw);
        /* Socket 0 PCU mirror (BSP thread only; APs never touch BootServices). */
        ApplyCsrRapl(SystemTable->BootServices, pl1Raw, pl2Raw, &diag);
    }

    /* Finally lock overclocking (MSR 0x194[20]). */
    msr194 = __readmsr(0x194UL);
    __writemsr(0x194UL, msr194 | (1ULL << 20));
    diag |= DIAG_OCLOCK;
    if (gate == 0) diag |= 0x40000000U;

    gDiag = diag;
    SetDiag(rt, gDiag);
    return EFI_SUCCESS;
}
