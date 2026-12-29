/* ============================================================================
 * A134C001.c -- SnowMod A134C001 v5.6 dynamic all-core turbo / undervolt driver
 *               Centralized parameterized source (common/src/A134C001.c)
 *
 * v5.5 highlights:
 *   - ocBins == 7 (unlocked E5-16xx v3 / XE): ApplyTurbo(s, 0) writes
 *     0x1AD..0x1AF without setting 0x1AF[63] or 0x194[20] OC_LOCK
 *   - SmOcSnap: 56-byte non-NV BS|RT runtime snapshot for SNOWMOD_OC_CHECK.bat
 *   - MSR 0x601 PP0 current limit, <= 1000 mV OC Mailbox guard, PL1 Tau window
 *   - Auto TDP scaling: OFF_PL1_EN=1 & Auto -> 1.2x/1.4x TDP; OFF_PL1_EN=0 -> 1.0x/1.2x TDP
 *
 * GUID : A134C001-0001-4C34-9A00-000000000001
 * DEPEX: EFI_VARIABLE_WRITE_ARCH_PROTOCOL  (665E3FF6-46CC-11D4-9A38-0090273FC14D)
 *        AND gEfiCpuCsrAccessProtocolGuid (0067835F-9A50-433A-8CBB-852078197814)
 *
 * Override per board via compiler /D macros (defaults match 0x17EC / DD41):
 *   INTEL_SETUP_SIZE, OFF_OC_FEATURE, OFF_CORE_MAX_RATIO, OFF_CORE_VOLT_MV,
 *   OFF_CORE_VOLT_NEG, OFF_PL1_EN, OFF_PL1_VAL, OFF_PL2_EN, OFF_PL2_VAL,
 *   OFF_CLR_MAX_RATIO, OFF_CLR_VOLT_MV, OFF_CLR_VOLT_NEG, OFF_CLR_MIN_RATIO,
 *   OFF_SA_VOLT_MV, OFF_SA_VOLT_NEG, DIAG_VAR_NAME
 *
 * Build (MSVC x64, no CRT):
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
void             _mm_pause(void);

typedef struct { u32 a; u16 b; u16 c; u8 d[8]; } efi_guid_t;

static const efi_guid_t gIntelSetupGuid =
    { 0xEC87D643U, 0xEBA4U, 0x4BB5U, { 0xA1,0xE5,0x3F,0x3E,0x36,0xB2,0x0D,0xA9 } };
static const efi_guid_t gDiagGuid =
    { 0xA134C001U, 0x0001U, 0x4C34U, { 0x9A,0x00,0x00,0x00,0x00,0x00,0x00,0x01 } };
/* CpuCsrAccess producer: FFS 06D20D84-A032-4E25-969A-346D255E46D1 (FV_MAIN). */
static const efi_guid_t gCpuCsrGuid =
    { 0x0067835FU, 0x9A50U, 0x433AU, { 0x8C,0xBB,0x85,0x20,0x78,0x19,0x78,0x14 } };
/* Volatile pointer table forces a non-empty .reloc section. */
static const efi_guid_t * volatile const gGuidTable[3] = {
    &gIntelSetupGuid, &gDiagGuid, &gCpuCsrGuid
};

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
    void *InstallMultipleProtocolInterfaces, *UninstallMultipleProtocolInterfaces;
    void *CalculateCrc32, *CopyMem, *SetMem;
    efi_status_t (EFIAPI *CreateEventEx)(u32, uptr, void (EFIAPI *)(void *,void *),
                                          void *, const efi_guid_t *, void **);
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

typedef u32 (EFIAPI *CPU_CSR_READ)(u8 SocId, u8 BoxInst, u32 RegOffset);
typedef void (EFIAPI *CPU_CSR_WRITE)(u8 SocId, u8 BoxInst, u32 RegOffset, u32 Data);
typedef struct {
    void          *GetCpuCsrAddress;   /* +0x00 */
    CPU_CSR_READ   ReadCpuCsr;         /* +0x08 */
    CPU_CSR_WRITE  WriteCpuCsr;        /* +0x10 */
} EFI_CPU_CSR_ACCESS_PROTOCOL;

/* ---- Board-parameterizable IntelSetup field map (default: 0x17EC) ------- */
#ifdef SNOWMOD_DYNAMIC_CFG
#pragma pack(push, 1)
typedef struct {
    u8  magic[8];          /* "SNOWCFG1" */
    u16 version;           /* 1 */
    u16 struct_size;       /* 54 */
    u16 intel_setup_size;  /* e.g. 0x17EC */
    u16 off_oc_feature;
    u16 off_core_max_ratio;
    u16 off_core_volt_mv;
    u16 off_core_volt_neg;
    u16 off_pl1_en;
    u16 off_pl1_val;
    u16 off_pl1_time_win;
    u16 off_pl2_en;
    u16 off_pl2_val;
    u16 off_clr_max_ratio;
    u16 off_clr_volt_mv;
    u16 off_clr_volt_neg;
    u16 off_clr_min_ratio;
    u16 off_sa_volt_mv;
    u16 off_sa_volt_neg;
    u16 off_svid_support;  /* 0xFFFF = skip */
    u16 off_svid_volt_mv;  /* 0xFFFF = skip */
    u16 off_pp0_cur_en;    /* 0xFFFF = skip */
    u16 off_pp0_cur_lim;   /* 0xFFFF = skip */
    u16 flags;             /* bit0: mp_enable_sa_csr */
} snowmod_cfg_t;
#pragma pack(pop)

static const volatile snowmod_cfg_t gSnowCfg = {
    { 'S','N','O','W','C','F','G','1' },
    1U, (u16)sizeof(snowmod_cfg_t),
    0x17ECU, 0x163FU, 0x1661U, 0x1665U, 0x1667U,
    0x13D8U, 0x13D6U, 0x13D9U, 0x13DCU, 0x13DDU,
    0x169CU, 0x16A0U, 0x16A2U, 0x17C8U,
    0x16A5U, 0x16A7U, 0x16AEU, 0x16AFU,
    0x162DU, 0x13D3U, 0x0001U
};

#define INTEL_SETUP_SIZE      ((uptr)gSnowCfg.intel_setup_size)
#define OFF_OC_FEATURE        ((uptr)gSnowCfg.off_oc_feature)
#define OFF_CORE_MAX_RATIO    ((uptr)gSnowCfg.off_core_max_ratio)
#define OFF_CORE_VOLT_MV      ((uptr)gSnowCfg.off_core_volt_mv)
#define OFF_CORE_VOLT_NEG     ((uptr)gSnowCfg.off_core_volt_neg)
#define OFF_PL1_EN            ((uptr)gSnowCfg.off_pl1_en)
#define OFF_PL1_VAL           ((uptr)gSnowCfg.off_pl1_val)
#define OFF_PL1_TIME_WIN      ((uptr)gSnowCfg.off_pl1_time_win)
#define OFF_PL2_EN            ((uptr)gSnowCfg.off_pl2_en)
#define OFF_PL2_VAL           ((uptr)gSnowCfg.off_pl2_val)
#define OFF_CLR_MAX_RATIO     ((uptr)gSnowCfg.off_clr_max_ratio)
#define OFF_CLR_VOLT_MV       ((uptr)gSnowCfg.off_clr_volt_mv)
#define OFF_CLR_VOLT_NEG      ((uptr)gSnowCfg.off_clr_volt_neg)
#define OFF_CLR_MIN_RATIO     ((uptr)gSnowCfg.off_clr_min_ratio)
#define OFF_SA_VOLT_MV        ((uptr)gSnowCfg.off_sa_volt_mv)
#define OFF_SA_VOLT_NEG       ((uptr)gSnowCfg.off_sa_volt_neg)
#define OFF_SVID_SUPPORT      ((uptr)gSnowCfg.off_svid_support)
#define OFF_SVID_VOLT_MV      ((uptr)gSnowCfg.off_svid_volt_mv)
#define OFF_PP0_CUR_EN        ((uptr)gSnowCfg.off_pp0_cur_en)
#define OFF_PP0_CUR_LIM       ((uptr)gSnowCfg.off_pp0_cur_lim)
#ifndef DIAG_VAR_NAME
#define DIAG_VAR_NAME         "SnowA134Dig"
#endif
#else
#ifndef INTEL_SETUP_SIZE
#define INTEL_SETUP_SIZE      0x17ECU
#endif
#ifndef OFF_OC_FEATURE
#define OFF_OC_FEATURE        0x163FU
#endif
#ifndef OFF_CORE_MAX_RATIO
#define OFF_CORE_MAX_RATIO    0x1661U
#endif
#ifndef OFF_CORE_VOLT_MV
#define OFF_CORE_VOLT_MV      0x1665U
#endif
#ifndef OFF_CORE_VOLT_NEG
#define OFF_CORE_VOLT_NEG     0x1667U
#endif
#ifndef OFF_PL1_EN
#define OFF_PL1_EN            0x13D8U
#endif
#ifndef OFF_PL1_VAL
#define OFF_PL1_VAL           0x13D6U
#endif
#ifndef OFF_PL1_TIME_WIN
#define OFF_PL1_TIME_WIN      (OFF_PL1_EN + 1U)
#endif
#ifndef OFF_PL2_EN
#define OFF_PL2_EN            0x13DCU
#endif
#ifndef OFF_PL2_VAL
#define OFF_PL2_VAL           0x13DDU
#endif
#ifndef OFF_CLR_MAX_RATIO
#define OFF_CLR_MAX_RATIO     0x169CU
#endif
#ifndef OFF_CLR_VOLT_MV
#define OFF_CLR_VOLT_MV       0x16A0U
#endif
#ifndef OFF_CLR_VOLT_NEG
#define OFF_CLR_VOLT_NEG      0x16A2U
#endif
#ifndef OFF_CLR_MIN_RATIO
#define OFF_CLR_MIN_RATIO     0x17C8U
#endif
#ifndef OFF_SA_VOLT_MV
#define OFF_SA_VOLT_MV        0x16A5U
#endif
#ifndef OFF_SA_VOLT_NEG
#define OFF_SA_VOLT_NEG       0x16A7U
#endif
#ifndef OFF_SVID_SUPPORT
#define OFF_SVID_SUPPORT      (OFF_CLR_VOLT_NEG + 0x0CU)
#endif
#ifndef OFF_SVID_VOLT_MV
#define OFF_SVID_VOLT_MV      (OFF_SVID_SUPPORT + 1U)
#endif
#ifndef OFF_PP0_CUR_EN
#define OFF_PP0_CUR_EN        (OFF_OC_FEATURE - 0x12U)
#endif
#ifndef OFF_PP0_CUR_LIM
#define OFF_PP0_CUR_LIM       (OFF_PL1_VAL - 3U)
#endif
#ifndef DIAG_VAR_NAME
#define DIAG_VAR_NAME         "Dd41A134Dig"
#endif
#endif /* SNOWMOD_DYNAMIC_CFG */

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
#define DIAG_CSR0       0x00000200U
#define DIAG_CSR0_LOCK  0x00000400U
#define DIAG_TAU610     0x00000800U
#define DIAG_SVID_DIS   0x00001000U
#define DIAG_SVID_VR    0x00002000U
#define DIAG_CUR601     0x00004000U
#define DIAG_XE_BYPASS  0x00008000U

/* Non-zero sentinel keeps this array in .data with a real RawSize (no .bss). */
#ifdef SNOWMOD_DYNAMIC_CFG
static u8  gSetup[0x2400U] = { 0xA5 };
#else
static u8  gSetup[INTEL_SETUP_SIZE] = { 0xA5 };
#endif
#include "SnowPerf.h"
#define DIAG_OC_SKIPPED 0x10000U
#define DIAG_VERIFY_FAIL 0x20000U
static u32 gDiag = 0;

static u16 Rd16(const u8 *p) { return (u16)(p[0] | ((u16)p[1] << 8)); }

static void SetDiag(runtime_services_t *rt, u32 value)
{
    static const char tag[] = DIAG_VAR_NAME;
    u16 name[sizeof(tag)];
    uptr i;
    if (rt == 0 || rt->SetVariable == 0) return;
    for (i = 0; i < sizeof(tag); i++) name[i] = (u16)(u8)tag[i];
    rt->SetVariable(name, &gDiagGuid, 7U /* NV|BS|RT */, 4, &value);
}

#pragma pack(push, 1)
typedef struct {
    u32 magic;             /* 0x314F4D53 ('SMO1') */
    u16 version;           /* 1 */
    u16 struct_size;       /* 56 */
    u16 intel_setup_size;
    u8  eist;
    u8  turbo_mode;
    u8  xe_support;
    u8  oc_lock;
    u8  oc_feature;
    u8  core_max_ratio;
    u8  core_volt_mode;
    u8  core_volt_neg;
    u16 core_volt_ovrd;
    u16 core_volt_extra;
    u16 core_volt_off;
    u8  clr_max_ratio;
    u8  clr_min_ratio;
    u16 clr_volt_off;
    u8  clr_volt_neg;
    u8  sa_volt_neg;
    u16 sa_volt_off;
    u8  svid_support;
    u8  pwr_limit_lock;
    u16 svid_volt_mv;
    u8  pl1_en;
    u8  pl2_en;
    u16 pl1_val;
    u16 pl1_tau;
    u16 pl2_val;
    u8  pp0_cur_en;
    u8  oc_bins;
    u16 pp0_cur_lim;
    u8  xe_ratio[8];
} snowmod_oc_snap_t;
#pragma pack(pop)

static u8  SafeU8(const u8 *s, uptr sz, uptr off)  { return (off < sz) ? s[off] : 0U; }
static u16 SafeU16(const u8 *s, uptr sz, uptr off) { return (off + 2U <= sz) ? Rd16(s + off) : 0U; }

static void SetOcSnap(runtime_services_t *rt, const u8 *s, uptr sz, u8 ocBins)
{
    static const char tag[] = "SmOcSnap";
    u16 name[sizeof(tag)];
    snowmod_oc_snap_t snap;
    uptr i, xeBase;
    if (rt == 0 || rt->SetVariable == 0) return;
    for (i = 0; i < sizeof(tag); i++) name[i] = (u16)(u8)tag[i];

    snap.magic            = 0x314F4D53U;
    snap.version          = 1U;
    snap.struct_size      = (u16)sizeof(snowmod_oc_snap_t);
    snap.intel_setup_size = (u16)sz;
    snap.eist             = SafeU8(s, sz, 0x0063U);
    snap.turbo_mode       = SafeU8(s, sz, 0x00B4U);
    snap.xe_support       = SafeU8(s, sz, OFF_PL2_VAL + 0x1FU);
    snap.oc_lock          = SafeU8(s, sz, OFF_PL2_VAL + 0x20U);
    snap.oc_feature       = SafeU8(s, sz, OFF_OC_FEATURE);
    snap.core_max_ratio   = SafeU8(s, sz, OFF_CORE_MAX_RATIO);
    snap.core_volt_mode   = SafeU8(s, sz, OFF_CORE_MAX_RATIO + 1U);
    snap.core_volt_neg    = SafeU8(s, sz, OFF_CORE_VOLT_NEG);
    snap.core_volt_ovrd   = SafeU16(s, sz, OFF_CORE_MAX_RATIO + 2U);
    snap.core_volt_extra  = SafeU16(s, sz, OFF_CORE_VOLT_NEG + 1U);
    snap.core_volt_off    = SafeU16(s, sz, OFF_CORE_VOLT_MV);
    snap.clr_max_ratio    = SafeU8(s, sz, OFF_CLR_MAX_RATIO);
    snap.clr_min_ratio    = SafeU8(s, sz, OFF_CLR_MIN_RATIO);
    snap.clr_volt_off     = SafeU16(s, sz, OFF_CLR_VOLT_MV);
    snap.clr_volt_neg     = SafeU8(s, sz, OFF_CLR_VOLT_NEG);
    snap.sa_volt_neg      = SafeU8(s, sz, OFF_SA_VOLT_NEG);
    snap.sa_volt_off      = SafeU16(s, sz, OFF_SA_VOLT_MV);
    snap.svid_support     = SafeU8(s, sz, OFF_SVID_SUPPORT);
    snap.pwr_limit_lock   = SafeU8(s, sz, OFF_PL2_VAL + 3U);
    snap.svid_volt_mv     = SafeU16(s, sz, OFF_SVID_VOLT_MV);
    snap.pl1_en           = SafeU8(s, sz, OFF_PL1_EN);
    snap.pl2_en           = SafeU8(s, sz, OFF_PL2_EN);
    snap.pl1_val          = SafeU16(s, sz, OFF_PL1_VAL);
    snap.pl1_tau          = SafeU16(s, sz, OFF_PL1_TIME_WIN);
    snap.pl2_val          = SafeU16(s, sz, OFF_PL2_VAL);
    snap.pp0_cur_en       = SafeU8(s, sz, OFF_PP0_CUR_EN);
    snap.oc_bins          = ocBins;
    snap.pp0_cur_lim      = SafeU16(s, sz, OFF_PP0_CUR_LIM);
    xeBase = OFF_SVID_SUPPORT + 0x39U;
    for (i = 0; i < 8U; i++) {
        u16 r = SafeU16(s, sz, xeBase + i * 2U);
        snap.xe_ratio[i] = (r > 255U) ? 255U : (u8)r;
    }
    /* Volatile BS|RT (6U): RAM-only snapshot, zero SPI NVRAM wear. */
    rt->SetVariable(name, &gDiagGuid, 6U /* BS|RT */, sizeof(snap), &snap);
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
    if (mv < 5U || mv > 1000U) return 0U;
    units = (mv * 1024U + 500U) / 1000U;      /* 60 mV -> 61 */
    if (units == 0U) return 0U;
    if (units > 1023U) units = 1023U;          /* 11-bit signed guard: [-1023, -1] */
    field = (0x800U - units) & 0x7FFU;         /* negative -> two's complement */
    return field << 21;
}

static u32 EncodeSignedMv(u32 mv, u8 isNeg)
{
    u32 units, field;
    if (mv == 0U || mv > 1000U) return 0U;
    units = (mv * 1024U + 500U) / 1000U;
    if (units == 0U) return 0U;
    if (units > 1023U) units = 1023U;
    field = isNeg ? ((0x800U - units) & 0x7FFU) : (units & 0x3FFU);
    return field << 21;
}

static u32 EncodeU2_10(u32 mv)
{
    if (mv == 0U) return 0U;
    if (mv > 4095U) mv = 4095U;
    return (mv << 10) / 1000U;
}

/* Full OC Mailbox programming for unlocked XE / E5-16xx v3 (ocBins == 7). */
static int ApplyXeDomain(u32 domain, u32 maxRatio, u8 voltMode, u16 targetMv, u16 offsetMv, u8 offsetNeg)
{
    u64 cmd, resp;
    u32 origLow, low, i;

    cmd = ((u64)(0x80000010U | (domain << 8))) << 32;
    if (!WaitRunBusy()) return 0;
    __writemsr(0x150UL, cmd);
    if (!WaitRunBusy()) return 0;
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return 0;
    origLow = (u32)(resp & 0xFFFFFFFFULL);
    low = origLow;

    if (domain == DOMAIN_IA || domain == DOMAIN_CLR) {
        if (maxRatio >= 8U && maxRatio <= 80U) {
            u32 r = (domain == DOMAIN_CLR) ? (maxRatio & 0x7FU) : (maxRatio & 0xFFU);
            low = (low & ~0xFFU) | r;
        }
        if (voltMode == 1U) {
            if (targetMv >= 500U && targetMv <= 2000U) {
                u32 v = EncodeU2_10((u32)targetMv) & 0xFFFU;
                low = (low & ~0x1FFF00U) | (1U << 20) | (v << 8);
            }
        } else {
            low &= ~(1U << 20);
            if (targetMv >= 1U && targetMv <= 2000U) {
                u32 v = EncodeU2_10((u32)targetMv) & 0xFFFU;
                low = (low & ~0xFFF00U) | (v << 8);
            } else {
                low &= ~0xFFF00U;
            }
        }
    } else if (domain == DOMAIN_SA) {
        low &= ~0xFFU;
    }

    low = (low & 0x001FFFFFU) | EncodeSignedMv((u32)offsetMv, offsetNeg);
    if (low == origLow) return 0;

    cmd = ((u64)(0x80000011U | (domain << 8))) << 32 | (u64)low;
    for (i = 0U; i < 3U; i++) {
        if (!WaitRunBusy()) return 0;
        __writemsr(0x150UL, cmd);
        if (!WaitRunBusy()) return 0;
        resp = __readmsr(0x150UL);
        if (((resp >> 32) & 0xFFULL) == 0ULL) return 1;
    }
    return 0;
}

/* Returns 1 when the domain accepted the offset. */
static int ApplyDomain(u32 domain, u32 encoded)
{
    u64 cmd, resp;
    u32 low, i;

    if (encoded == 0U) return 0;

    cmd = ((u64)(0x80000010U | (domain << 8))) << 32;
    if (!WaitRunBusy()) return 0;
    __writemsr(0x150UL, cmd);
    if (!WaitRunBusy()) return 0;
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return 0;   /* DL != 0 -> unsupported */
    low = (u32)(resp & 0x1FFFFFULL);
    low |= encoded;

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

static u32 EncodeVccinU2_10(u32 mv)
{
    if (mv == 0U) return 0U;
    if (mv > 4095U) mv = 4095U;
    return (mv << 10) / 1000U;
}

static void ApplySvidConfig(const u8 *s, u32 *diag)
{
    uptr cfgSize = INTEL_SETUP_SIZE;
    if (OFF_SVID_SUPPORT >= cfgSize || OFF_SVID_VOLT_MV + 2U > cfgSize) return;
    u8 svidSup = s[OFF_SVID_SUPPORT];
    u16 svidMv = Rd16(s + OFF_SVID_VOLT_MV);
    u64 cmd, resp;
    u32 data = 0U, bit = 0U, i;

    if (svidSup == 0U) {
        data = (1U << 31) | 0x79AU;
        bit = DIAG_SVID_DIS;
    } else if (svidSup == 1U && svidMv >= 1200U && svidMv <= 2400U) {
        data = EncodeVccinU2_10((u32)svidMv) & 0xFFFU;
        bit = DIAG_SVID_VR;
    } else {
        return;
    }

    cmd = 0x80000012ULL << 32;
    if (!WaitRunBusy()) return;
    __writemsr(0x150UL, cmd);
    if (!WaitRunBusy()) return;
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return;

    cmd = (0x80000013ULL << 32) | (u64)data;
    for (i = 0U; i < 3U; i++) {
        if (!WaitRunBusy()) return;
        __writemsr(0x150UL, cmd);
        if (!WaitRunBusy()) return;
        resp = __readmsr(0x150UL);
        if (((resp >> 32) & 0xFFULL) == 0ULL) {
            *diag |= bit;
            return;
        }
    }
}

/* --------------------------------------------------------------- turbo ---- */
/* 224 字节，只读观测 BSP。stage 1 为写后，2 为 ReadyToBoot。 */
typedef struct {
    u64 ad, ae, af, ring, power, lock;
} sm_regs_t;
typedef struct {
    u32 magic, version, cpu, ucode, mode, stage, flags, diag;
    sm_regs_t before, target, after, ready;
} sm_perf_t;
typedef char sm_size_check[sizeof(sm_perf_t) == 224 ? 1 : -1];
static sm_perf_t gPerf;
static const efi_guid_t gReadyGuid =
    {0x7CE88FB3U,0x4BD7U,0x4679U,{0x87,0xA8,0xA8,0xD8,0xDE,0xE5,0x0D,0x2B}};

static void Capture(sm_regs_t *r)
{
    r->ad = __readmsr(0x1ADUL);
    r->ae = __readmsr(0x1AEUL);
    r->af = __readmsr(0x1AFUL);
    r->ring = __readmsr(0x620UL);
    r->power = __readmsr(0x610UL);
    r->lock = __readmsr(0x194UL);
}

static u32 Mismatch(const sm_regs_t *r)
{
    u32 diff = 0;
    if ((gPerf.flags & 1U) && (r->ad != gPerf.target.ad || r->ae != gPerf.target.ae ||
        ((r->af ^ gPerf.target.af) & SM_AF_MASK))) diff |= 4U;
    if ((gPerf.flags & 2U) && ((r->ring ^ gPerf.target.ring) & SM_RING_MASK)) diff |= 8U;
    return diff;
}

static void PublishPerf(runtime_services_t *rt)
{
    static const char tag[] = "SmPerfSnap";
    u16 name[sizeof(tag)];
    u32 i;
    for (i=0; i<sizeof(tag); ++i) name[i]=(u16)tag[i];
    if (rt->SetVariable) rt->SetVariable(name,&gDiagGuid,6U,sizeof(gPerf),&gPerf);
}

/* RC4 只观察，不在回调内重写倍率或锁位。标志位 9..13 保留给 EndOfDxe。 */
static const efi_guid_t gEndDxeGuid =
    {0x02CE967AU,0xDD7EU,0x4FFCU,{0x9E,0xE7,0x81,0x0C,0xF0,0x47,0x08,0x80}};

static void EFIAPI OnPerfEndDxe(void *event, void *context)
{
    u64 af;
    (void)event; (void)context;
    if (gPerf.stage != 1U || (gPerf.flags & 0x800U)) return;
    af = __readmsr(0x1AFUL);
    gPerf.flags |= 0x800U;
    if (af >> 63) gPerf.flags |= 0x1000U;
    if (__readmsr(0x1ADUL) != gPerf.target.ad ||
        __readmsr(0x1AEUL) != gPerf.target.ae ||
        ((af ^ gPerf.target.af) & 0xFFFFULL)) gPerf.flags |= 0x2000U;
}

static void EFIAPI OnPerfReady(void *event, void *context)
{
    (void)event;
    Capture(&gPerf.ready);
    /* 只复查本次已进入的 PP0 电流配置路径，保留旧快照布局。 */
    if (gPerf.flags & 256U)
        gPerf.target.lock = (u32)gPerf.target.lock | ((u64)(u32)__readmsr(0x601UL) << 32);
    gPerf.stage = 2U;
    gPerf.flags = (gPerf.flags & ~0x30U) | (Mismatch(&gPerf.ready) << 2);
    PublishPerf((runtime_services_t *)context);
}

static void FinishPerf(system_table_t *st, u32 diag)
{
    boot_services_t *bs = st->BootServices;
    void *event = 0;
    gPerf.stage = 1U;
    gPerf.diag = diag;
    if (!bs || bs->Hdr.HeaderSize < sizeof(*bs) || !bs->CreateEventEx ||
        bs->CreateEventEx(0x200U,8U,OnPerfReady,st->RuntimeServices,&gReadyGuid,&event) != EFI_SUCCESS)
        gPerf.flags |= 64U;
    else if ((gPerf.flags & 1U) && (gPerf.target.af >> 63)) {
        gPerf.flags |= 0x200U;
        if (bs->CreateEventEx(0x200U,8U,OnPerfEndDxe,st->RuntimeServices,&gEndDxeGuid,&event) != EFI_SUCCESS)
            gPerf.flags |= 0x400U;
    }
    PublishPerf(st->RuntimeServices);
}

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

static void ApplyRingRatio(const u8 *s)
{
    u64 msr620;
    u32 clrMax;
    u32 clrMin;
    if (OFF_CLR_MAX_RATIO >= INTEL_SETUP_SIZE || OFF_CLR_MIN_RATIO >= INTEL_SETUP_SIZE) return;
    msr620 = __readmsr(0x620UL);
    clrMax = SafeU8(s, INTEL_SETUP_SIZE, OFF_CLR_MAX_RATIO);
    clrMin = SafeU8(s, INTEL_SETUP_SIZE, OFF_CLR_MIN_RATIO);
    gPerf.target.ring = (msr620 & 0xFFFFFFFF00000000ULL) |
                        SmRing((u32)msr620, clrMin, clrMax, (u8)gPerf.mode);
    gPerf.flags |= 2U;
    if (gPerf.target.ring != msr620) __writemsr(0x620UL, gPerf.target.ring);
}

static void ApplyTurbo(const u8 *s, int enableOverride)
{
    u64 msr1ad = __readmsr(0x1ADUL);
    u64 msr1ae = __readmsr(0x1AEUL);
    u64 msr1af = __readmsr(0x1AFUL);
    u64 v1af;
    u32 ratio = MaxTurboRatio(msr1ad);
    u32 ocRatio = (u32)SafeU8(s, INTEL_SETUP_SIZE, OFF_CORE_MAX_RATIO);

    if (ratio == 0U) ratio = 0x1EU;
    if (ocRatio >= 8U && ocRatio <= 0x50U) ratio = ocRatio;

    gPerf.target.ad = FillTurboRatio(msr1ad, ratio);
    gPerf.target.ae = FillTurboRatio(msr1ae, ratio);
    v1af = SmTurboLast(msr1af, ratio, enableOverride);
    gPerf.target.af = v1af;
    gPerf.flags |= 1U;
    __writemsr(0x1ADUL, gPerf.target.ad);
    __writemsr(0x1AEUL, gPerf.target.ae);
    __writemsr(0x1AFUL, v1af);
}

static u32 ReadXeMaxRatio(const u8 *s, uptr sz)
{
    uptr xeSupOff = OFF_PL2_VAL + 0x1FU;
    uptr xeBase = OFF_SVID_SUPPORT + 0x39U;
    u32 r0;
    if (OFF_PL2_VAL >= sz || xeSupOff >= sz || s[xeSupOff] != 1U) return 0U;
    if (OFF_SVID_SUPPORT >= sz || xeBase + 36U > sz) return 0U;
    r0 = (u32)Rd16(s + xeBase);
    return (r0 >= 8U && r0 <= 0x50U) ? r0 : 0U;
}

static int ApplyXeTurbo(const u8 *s, uptr sz)
{
    uptr xeBase = OFF_SVID_SUPPORT + 0x39U;
    u32 r0 = ReadXeMaxRatio(s, sz);
    u32 coreCnt, i, prev, regIdx, shift, raw, origByte, v;
    u64 orig1ad, orig1ae, orig1af, m[3];

    if (r0 == 0U) return 0;
    coreCnt = (u32)((__readmsr(0x35UL) >> 16) & 0xFFULL);
    if (coreCnt == 0U || coreCnt > 18U) coreCnt = 18U;

    orig1ad = __readmsr(0x1ADUL);
    orig1ae = __readmsr(0x1AEUL);
    orig1af = __readmsr(0x1AFUL);
    m[0] = orig1ad;
    m[1] = orig1ae;
    m[2] = orig1af & ~(1ULL << 63);
    prev = r0;

    for (i = 0U; i < coreCnt; i++) {
        regIdx = i >> 3;
        shift = (i & 7U) * 8U;
        raw = (u32)Rd16(s + xeBase + (uptr)i * 2U);
        origByte = (u32)((m[regIdx] >> shift) & 0xFFULL);
        if (raw >= 8U && raw <= 0x50U) {
            v = (raw > prev) ? prev : raw;
        } else if (origByte != 0U) {
            v = (origByte > prev) ? prev : origByte;
        } else {
            v = 0U;
        }
        if (v != 0U) prev = v;
        m[regIdx] = (m[regIdx] & ~(0xFFULL << shift)) | ((u64)v << shift);
    }

    gPerf.target.ad = m[0];
    gPerf.target.ae = m[1];
    gPerf.target.af = m[2];
    gPerf.flags |= 1U;
    __writemsr(0x1ADUL, m[0]);
    if (m[1] != orig1ae) __writemsr(0x1AEUL, m[1]);
    if (m[2] != orig1af) __writemsr(0x1AFUL, m[2]);
    return 1;
}

/* -------------------------------------------------- MSR 0x601 (PP0 ICC) --- */
static void ApplyCurrentLimit(const u8 *s, u32 *diag)
{
    u16 curLim;
    u64 msr601;
    uptr cfgSize = INTEL_SETUP_SIZE;
    if (OFF_PP0_CUR_EN >= cfgSize || OFF_PP0_CUR_LIM + 2U > cfgSize) return;
    if (s[OFF_PP0_CUR_EN] != 1U) return;
    curLim = Rd16(s + OFF_PP0_CUR_LIM);
    if (curLim == 0U) return;
    if (curLim > 2040U) curLim = 2040U; /* VR12.5 SVID 8-bit ICC_MAX cap: 255 A (256 A = 2048 hangs POST 92) */

    msr601 = __readmsr(0x601UL);
    if (gPerf.magic) {
        gPerf.flags |= 256U;
        gPerf.target.power = (u32)msr601 | ((u64)curLim << 32);
        gPerf.target.lock = (u32)msr601;
    }
    if ((msr601 & (1ULL << 31)) != 0ULL) return;

    msr601 = (msr601 & ~0x1FFFULL) | (u64)(curLim & 0x1FFFU);
    __writemsr(0x601UL, msr601);
    if (gPerf.magic) gPerf.target.lock = (u32)__readmsr(0x601UL);
    *diag |= DIAG_CUR601;
}

/* ------------------------------------------------------------ 0x610 RMW --- */
static u32 EncodeTau7(u32 sec, u32 timeUnit)
{
    static const u8 secs[19] = { 1,2,3,4,5,6,7,8,10,12,14,16,20,24,28,32,40,48,56 };
    static const u8 codes[19] = {
        0x0A,0x0B,0x4B,0x0C,0x2C,0x4C,0x6C,0x0D,0x2D,0x4D,
        0x6D,0x0E,0x2E,0x4E,0x6E,0x0F,0x2F,0x4F,0x6F
    };
    u32 i, code = 0x0AU;
    int y;
    if (sec == 0U) return 0U;
    for (i = 0U; i < 19U; i++) {
        if (sec >= (u32)secs[i]) code = (u32)codes[i];
    }
    y = (int)(code & 0x1FU) + ((int)timeUnit - 10);
    if (y < 0) y = 0;
    if (y > 31) y = 31;
    return (code & 0x60U) | (u32)y;
}

static void ApplyPowerLimit(const u8 *s, u32 *diag, u32 *pl1Raw, u32 *pl2Raw, u32 *tauRaw)
{
    u64 msr610 = __readmsr(0x610UL);
    u64 msr606, msr614;
    u32 unit, timeUnit, tdpRaw, pl1, pl2, v1, v2, tau;
    u16 raw1 = Rd16(s + OFF_PL1_VAL);
    u16 raw2 = Rd16(s + OFF_PL2_VAL);

    *pl1Raw = 0U;
    *pl2Raw = 0U;
    *tauRaw = 0U;

    msr606 = __readmsr(0x606UL);
    msr614 = __readmsr(0x614UL);
    unit = (u32)(msr606 & 0xFULL);
    timeUnit = (u32)((msr606 >> 16) & 0xFULL);
    if (unit > 10U) unit = 10U;
    tdpRaw = (u32)(msr614 & 0x7FFFULL);

    if (s[OFF_PL1_EN] == 1U && raw1 != 0U) {
        pl1 = (u32)raw1;
        if (pl1 > 300U) pl1 = 300U;
        v1 = (u32)((u64)pl1 << unit);
        if (v1 == 0U) v1 = 1U;
    } else if (s[OFF_PL1_EN] == 1U) {
        v1 = (tdpRaw * 6U) / 5U;   /* 1.2x factory TDP */
    } else {
        v1 = tdpRaw;               /* 1.0x factory TDP */
    }
    if (s[OFF_PL2_EN] == 1U && raw2 != 0U) {
        pl2 = (u32)raw2;
        if (pl2 > 350U) pl2 = 350U;
        v2 = (u32)((u64)pl2 << unit);
        if (v2 == 0U) v2 = 1U;
    } else if (s[OFF_PL1_EN] == 1U) {
        v2 = (tdpRaw * 7U) / 5U;   /* 1.4x factory TDP */
    } else {
        v2 = (tdpRaw * 6U) / 5U;   /* 1.2x factory TDP */
    }
    if (v1 > 0x7FFFU) v1 = 0x7FFFU;
    if (v2 > 0x7FFFU) v2 = 0x7FFFU;
    if (v2 < v1) v2 = v1;

    if (v1 == 0U && v2 == 0U) {
        return;
    }

    tau = (s[OFF_PL1_EN] == 1U && s[OFF_PL1_TIME_WIN] > 0U)
              ? EncodeTau7((u32)s[OFF_PL1_TIME_WIN], timeUnit)
              : 0U;

    *pl1Raw = v1;
    *pl2Raw = v2;
    *tauRaw = tau;

    if ((msr610 & (1ULL << 63)) != 0ULL) {
        *diag |= DIAG_PL_LOCKED;
        return;
    }

    if (v1 != 0U) {
        msr610 &= ~((0x7FFFULL) | (1ULL << 15));
        msr610 |= (u64)v1 | (1ULL << 15);
    }
    if (tau != 0U) {
        msr610 &= ~(0x7FULL << 17);
        msr610 |= ((u64)(tau & 0x7FU)) << 17;
        *diag |= DIAG_TAU610;
    }
    if (v2 != 0U) {
        msr610 &= ~((0x7FFFULL << 32) | (1ULL << 47));
        msr610 |= ((u64)v2 << 32) | (1ULL << 47);
    }
    msr610 &= ~(1ULL << 63);
    __writemsr(0x610UL, msr610);
    *diag |= DIAG_PL610;
}

/* ------------------------------------------------- PCU CSR PL1/PL2 mirror -- */
static int ApplyCsrRapl(boot_services_t *bs, u32 pl1Raw, u32 pl2Raw, u32 tauRaw, u32 *diag)
{
    EFI_CPU_CSR_ACCESS_PROTOCOL *csr = 0;
    efi_status_t status;
    u32 ec, e8;

    if (bs == 0 || bs->LocateProtocol == 0) return 0;
    if (pl1Raw == 0U && pl2Raw == 0U) return 0;
    status = bs->LocateProtocol(gGuidTable[2], 0, (void **)&csr);
    if (status != EFI_SUCCESS || csr == 0) return 0;
    if (csr->ReadCpuCsr == 0 || csr->WriteCpuCsr == 0) return 0;

    ec = csr->ReadCpuCsr(0U, 0U, 0x0A0040ECU);
    if ((ec & 0x80000000U) != 0U) {
        *diag |= DIAG_CSR0_LOCK;
        return 0;
    }
    e8 = csr->ReadCpuCsr(0U, 0U, 0x0A0040E8U);
    e8 = (e8 & 0xFFFF0000U) | (1U << 15) | (pl1Raw & 0x7FFFU);
    if (tauRaw != 0U) {
        e8 = (e8 & ~(0x7FU << 17)) | ((tauRaw & 0x7FU) << 17);
    }
    csr->WriteCpuCsr(0U, 0U, 0x0A0040E8U, e8);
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
    u32 cpuidEax = 0, ucodeEdx = 0, ocBins = 0;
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
#ifdef SNOWMOD_DYNAMIC_CFG
    if (size == 0U || size > sizeof(gSetup)) {
        gDiag = 0x80000000U;
        SetDiag(rt, gDiag);
        return EFI_SUCCESS;
    }
#endif
    status = rt->GetVariable(varName, gGuidTable[0], &attr, &size, gSetup);
    if (status != EFI_SUCCESS || size != (uptr)INTEL_SETUP_SIZE) {
        gDiag = 0x80000000U;
        SetDiag(rt, gDiag);
        return EFI_SUCCESS;
    }

    msr194 = __readmsr(0x194UL);
    ocBins = (u32)((msr194 >> 17) & 7ULL);
    SetOcSnap(rt, gSetup, size, (u8)ocBins);

    __writemsr(0x8BUL, 0ULL);
    __cpuid(regs, 1);
    ucode = __readmsr(0x8BUL);
    cpuidEax = (u32)regs[0];
    ucodeEdx = (u32)(ucode >> 32);
    if (cpuidEax == 0x000306F2U) {
        u16 modeName[] = SM_MODE_NAME;
        uptr n = 1;
        u8 raw = 0;
        status = rt->GetVariable(modeName, &gDiagGuid, &attr, &n, &raw);
        gPerf.mode = SmMode(status == EFI_SUCCESS && n == 1 && attr == 7U, raw);
        gPerf.flags |= 128U; /* RC2 模式策略 */
        gPerf.magic = 0x31504653U;
        gPerf.version = 1U;
        gPerf.cpu = cpuidEax;
        gPerf.ucode = ucodeEdx;
        Capture(&gPerf.before);
    }
    if (OFF_OC_FEATURE >= size || gSetup[OFF_OC_FEATURE] != 1U) {
        diag = DIAG_OC_OFF;
        goto done;
    }
    if (msr194 & SM_OC_LOCK) {
        diag = DIAG_OC_SKIPPED;
        goto done;
    }
    if (cpuidEax == 0x000306F2U && ucodeEdx == 0U) {
        gate = 1;
        diag |= MC_GATE_OK;
    }

    if (ocBins == 7U) {
        /* Unlocked XE / E5-16xx v3: program MSR 0x150 (OcInit is skipped on non-CRB X99 boards). */
        u32 coreMax = (u32)SafeU8(gSetup, size, OFF_CORE_MAX_RATIO);
        u32 iaRatio = (coreMax >= 8U && coreMax <= 0x50U) ? coreMax : ReadXeMaxRatio(gSetup, size);
        u8  iaMode  = SafeU8(gSetup, size, OFF_CORE_MAX_RATIO + 1U);
        u16 iaTgt   = iaMode ? SafeU16(gSetup, size, OFF_CORE_MAX_RATIO + 2U)
                             : SafeU16(gSetup, size, OFF_CORE_VOLT_NEG + 1U);
        u8  clrMode = SafeU8(gSetup, size, OFF_CLR_MAX_RATIO + 1U);
        u16 clrTgt  = clrMode ? SafeU16(gSetup, size, OFF_CLR_MAX_RATIO + 2U)
                              : SafeU16(gSetup, size, OFF_CLR_VOLT_NEG + 1U);

        if (OFF_CORE_VOLT_NEG < size && OFF_CORE_VOLT_MV + 2U <= size &&
            ApplyXeDomain(DOMAIN_IA, iaRatio,
                          iaMode, iaTgt, SafeU16(gSetup, size, OFF_CORE_VOLT_MV),
                          SafeU8(gSetup, size, OFF_CORE_VOLT_NEG))) {
            diag |= DIAG_IA_UV;
        }
        if (OFF_CLR_VOLT_NEG < size && OFF_CLR_VOLT_MV + 2U <= size &&
            ApplyXeDomain(DOMAIN_CLR, (u32)SafeU8(gSetup, size, OFF_CLR_MAX_RATIO),
                          clrMode, clrTgt, SafeU16(gSetup, size, OFF_CLR_VOLT_MV),
                          SafeU8(gSetup, size, OFF_CLR_VOLT_NEG))) {
            diag |= DIAG_CLR_UV;
        }
        if (OFF_SA_VOLT_NEG < size && OFF_SA_VOLT_MV + 2U <= size &&
            ApplyXeDomain(DOMAIN_SA, 0U, 0U, 0U,
                          SafeU16(gSetup, size, OFF_SA_VOLT_MV),
                          SafeU8(gSetup, size, OFF_SA_VOLT_NEG))) {
            diag |= DIAG_SA_UV;
        }

        if (coreMax >= 8U && coreMax <= 0x50U) {
            /* Write 0x1AD..0x1AF without setting 0x1AF[63] override. */
            ApplyTurbo(gSetup, 0);
            diag |= DIAG_XE_BYPASS | DIAG_TURBO;
        } else if (ApplyXeTurbo(gSetup, size)) {
            /* Per-core XE Ratio Limit takeover (MSR 0x1AD..0x1AF, no 0x1AF[63] override). */
            diag |= DIAG_XE_BYPASS | DIAG_TURBO;
        } else {
            /* Preserve stock turbo ratios. */
            diag |= DIAG_XE_BYPASS;
        }
    } else {
        if (gate) {
            ApplyTurbo(gSetup, 1);
            diag |= DIAG_TURBO;
        }
        if (OFF_CORE_VOLT_NEG < size && OFF_CORE_VOLT_MV + 2U <= size && gSetup[OFF_CORE_VOLT_NEG] == 1U) {
            u32 mv = (u32)Rd16(gSetup + OFF_CORE_VOLT_MV);
            u32 enc = EncodeNegMv(mv);
            if (enc != 0U && ApplyDomain(DOMAIN_IA, enc)) diag |= DIAG_IA_UV;
        }
        if (OFF_CLR_VOLT_NEG < size && OFF_CLR_VOLT_MV + 2U <= size && gSetup[OFF_CLR_VOLT_NEG] == 1U) {
            u32 mv = (u32)Rd16(gSetup + OFF_CLR_VOLT_MV);
            u32 enc = EncodeNegMv(mv);
            if (enc != 0U && ApplyDomain(DOMAIN_CLR, enc)) diag |= DIAG_CLR_UV;
        }
        if (OFF_SA_VOLT_NEG < size && OFF_SA_VOLT_MV + 2U <= size && gSetup[OFF_SA_VOLT_NEG] == 1U) {
            u32 mv = (u32)Rd16(gSetup + OFF_SA_VOLT_MV);
            u32 enc = EncodeNegMv(mv);
            if (enc != 0U && ApplyDomain(DOMAIN_SA, enc)) diag |= DIAG_SA_UV;
        }
    }

    /* 有微码时仅响应明确的 Ring 请求，不开启倍率解锁。 */
    if (ocBins == 7U || gate || (cpuidEax == 0x306F2U &&
        SmRingRequested(SafeU8(gSetup,size,OFF_CLR_MIN_RATIO),
                        SafeU8(gSetup,size,OFF_CLR_MAX_RATIO), (u8)gPerf.mode))) ApplyRingRatio(gSetup);
    ApplySvidConfig(gSetup, &diag);
    ApplyCurrentLimit(gSetup, &diag);

    {
        u32 pl1Raw = 0U, pl2Raw = 0U, tauRaw = 0U;
        ApplyPowerLimit(gSetup, &diag, &pl1Raw, &pl2Raw, &tauRaw);
        ApplyCsrRapl(SystemTable->BootServices, pl1Raw, pl2Raw, tauRaw, &diag);
    }

    if (ocBins != 7U) {
        msr194 = __readmsr(0x194UL);
        if (!(msr194 & SM_OC_LOCK)) __writemsr(0x194UL, msr194 | SM_OC_LOCK);
        if (__readmsr(0x194UL) & SM_OC_LOCK) diag |= DIAG_OCLOCK;
    }
    if (gate == 0) diag |= 0x40000000U;

done:
    if (gPerf.magic) {
        Capture(&gPerf.after);
        gPerf.flags |= Mismatch(&gPerf.after);
        if (gPerf.flags & 4U) diag &= ~DIAG_TURBO;
        if (gPerf.flags & 12U) diag |= DIAG_VERIFY_FAIL;
        FinishPerf(SystemTable,diag);
    }
    gDiag = diag;
    SetDiag(rt, gDiag);
    return EFI_SUCCESS;
}
