/* ============================================================================
 * X99MpAll.c - Unified Dual-Socket Socket-1 Sync DXE Driver (v5 / Classic)
 *              Centralized parameterized source (common/src/X99MpAll.c)
 *
 * GUID : 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E
 * Covers: Dd41MpAll, Js8d3MpAll (X99-8D3 & X99-V1.0), F8dv2MpAll,
 *         J8d3MpAll (X99-8D3-2.5G), Dd31MpAll / Dd31MpAll_v5
 *
 * Override per board via compiler /D flags:
 *   INTEL_SETUP_SIZE, OFF_OC_FEATURE, OFF_PL1_VAL, OFF_CORE_VOLT_MV, OFF_CORE_VOLT_NEG,
 *   OFF_CLR_VOLT_MV, OFF_CLR_VOLT_NEG, OFF_SA_VOLT_MV, OFF_SA_VOLT_NEG,
 *   MP_VAR_PREFIX ("Dd41", "Js8d3", "F8dv2", "J8d3", "Dd31", "SmX10"),
 *   MP_ENABLE_SA_CSR (1 = v5 SA+CSR, 0 = Classic IA+CLR only)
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

unsigned __int64 __readmsr(unsigned long);
void             __writemsr(unsigned long, unsigned __int64);
void             __cpuid(int[4], int);
void             _mm_pause(void);

typedef struct { u32 a; u16 b; u16 c; u8 d[8]; } efi_guid_t;

static const efi_guid_t gMpServicesGuidFw =
    { 0x3FDDA605U, 0xA76EU, 0x4F46U, { 0xAD,0x29,0x12,0xF4,0x53,0x1B,0x3D,0x08 } };
static const efi_guid_t gMpServicesGuidStd =
    { 0x3FDDA605U, 0xA76EU, 0x4F46U, { 0xAD,0x29,0x12,0xF4,0x53,0x1B,0x3C,0x08 } };
static const efi_guid_t * volatile const gMpProbeOrder[2] = {
    &gMpServicesGuidFw,
    &gMpServicesGuidStd
};
static const efi_guid_t gReadyToBootGuid =
    { 0x7CE88FB3U, 0x4BD7U, 0x4679U, { 0x87,0xA8,0xA8,0xD8,0xDE,0xE5,0x0D,0x2B } };
static const efi_guid_t gIntelSetupGuid =
    { 0xEC87D643U, 0xEBA4U, 0x4BB5U, { 0xA1,0xE5,0x3F,0x3E,0x36,0xB2,0x0D,0xA9 } };
static const efi_guid_t gDiagGuid =
    { 0x425CA10DU, 0xE3B7U, 0x0A4FU, { 0x9C,0x3D,0x5E,0x7A,0x1B,0x2C,0x4D,0x6E } };
static const efi_guid_t gCpuCsrGuid =
    { 0x0067835FU, 0x9A50U, 0x433AU, { 0x8C,0xBB,0x85,0x20,0x78,0x19,0x78,0x14 } };

typedef struct {
    u64 Signature; u32 Revision; u32 HeaderSize; u32 Crc32; u32 Reserved;
} table_header_t;

typedef struct {
    table_header_t Hdr;
    void *GetTime; void *SetTime; void *GetWakeupTime; void *SetWakeupTime;
    void *SetVirtualAddressMap; void *ConvertPointer;
    efi_status_t (EFIAPI *GetVariable)(u16 *, const efi_guid_t *, u32 *, uptr *, void *);
    efi_status_t (EFIAPI *GetNextVariableName)(uptr *, u16 *, efi_guid_t *);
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

typedef struct { u32 Package; u32 Core; u32 Thread; } cpu_location_t;
typedef struct {
    u64            ProcessorId;
    u32            StatusFlag;
    cpu_location_t Location;
} efi_processor_info_t;

#define PROCESSOR_ENABLED_BIT 0x02U

typedef struct {
    efi_status_t (EFIAPI *GetNumberOfProcessors)(void *, uptr *, uptr *);
    efi_status_t (EFIAPI *GetProcessorInfo)(void *, uptr, efi_processor_info_t *);
    efi_status_t (EFIAPI *StartupAllAPs)(void *, void *, u32, void *, uptr, void *, uptr *);
    efi_status_t (EFIAPI *StartupThisAP)(void *, void *, uptr, void *, uptr, void *, u8 *);
    efi_status_t (EFIAPI *SwitchBSP)(void *, uptr, u32);
    efi_status_t (EFIAPI *EnableDisableAP)(void *, uptr, u32, u32 *);
    efi_status_t (EFIAPI *WhoAmI)(void *, uptr *);
} mp_services_t;

typedef u32 (EFIAPI *CPU_CSR_READ)(u8 SocId, u8 BoxInst, u32 RegOffset);
typedef void (EFIAPI *CPU_CSR_WRITE)(u8 SocId, u8 BoxInst, u32 RegOffset, u32 Data);
typedef struct {
    void          *GetCpuCsrAddress;
    CPU_CSR_READ   ReadCpuCsr;
    CPU_CSR_WRITE  WriteCpuCsr;
} EFI_CPU_CSR_ACCESS_PROTOCOL;

#ifdef SNOWMOD_DYNAMIC_CFG
#pragma pack(push, 1)
typedef struct {
    u8  magic[8];          /* "SNOWCFG1" */
    u16 version;           /* 1 */
    u16 struct_size;       /* 52 */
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

#define INTEL_SETUP_SIZE   ((uptr)gSnowCfg.intel_setup_size)
#define OFF_OC_FEATURE     ((uptr)gSnowCfg.off_oc_feature)
#define OFF_CORE_VOLT_MV   ((uptr)gSnowCfg.off_core_volt_mv)
#define OFF_CORE_VOLT_NEG  ((uptr)gSnowCfg.off_core_volt_neg)
#define OFF_CLR_VOLT_MV    ((uptr)gSnowCfg.off_clr_volt_mv)
#define OFF_CLR_VOLT_NEG   ((uptr)gSnowCfg.off_clr_volt_neg)
#define OFF_SA_VOLT_MV     ((uptr)gSnowCfg.off_sa_volt_mv)
#define OFF_SA_VOLT_NEG    ((uptr)gSnowCfg.off_sa_volt_neg)
#ifndef MP_VAR_PREFIX
#define MP_VAR_PREFIX      "Snow"
#endif
#ifndef MP_ENABLE_SA_CSR
#define MP_ENABLE_SA_CSR   1
#endif
#else
#ifndef INTEL_SETUP_SIZE
#define INTEL_SETUP_SIZE   0x17ECULL
#endif
#ifndef OFF_OC_FEATURE
#define OFF_OC_FEATURE     0x163FU
#endif
#ifndef OFF_CORE_VOLT_MV
#define OFF_CORE_VOLT_MV   0x1665U
#endif
#ifndef OFF_CORE_VOLT_NEG
#define OFF_CORE_VOLT_NEG  0x1667U
#endif
#ifndef OFF_CLR_VOLT_MV
#define OFF_CLR_VOLT_MV    0x16A0U
#endif
#ifndef OFF_CLR_VOLT_NEG
#define OFF_CLR_VOLT_NEG   0x16A2U
#endif
#ifndef OFF_SA_VOLT_MV
#define OFF_SA_VOLT_MV     0x16A5U
#endif
#ifndef OFF_SA_VOLT_NEG
#define OFF_SA_VOLT_NEG    0x16A7U
#endif
#ifndef MP_VAR_PREFIX
#define MP_VAR_PREFIX      "Dd41"
#endif
#ifndef MP_ENABLE_SA_CSR
#define MP_ENABLE_SA_CSR   1
#endif
#endif /* SNOWMOD_DYNAMIC_CFG */

#include "SnowPerf.h"
#ifdef SNOWMOD_DYNAMIC_CFG
#define OFF_PP0_CUR_EN  ((uptr)gSnowCfg.off_pp0_cur_en)
#define OFF_PP0_CUR_LIM ((uptr)gSnowCfg.off_pp0_cur_lim)
#else
#ifndef OFF_PP0_CUR_EN
#define OFF_PP0_CUR_EN (OFF_OC_FEATURE - 0x12U)
#endif
#ifndef OFF_PP0_CUR_LIM
#ifdef OFF_PL1_VAL
#define OFF_PP0_CUR_LIM (OFF_PL1_VAL - 3U)
#else
#define OFF_PP0_CUR_LIM 0xFFFFU /* 未传映射时不猜测 */
#endif
#endif
#endif

#define OC_DOMAIN_IA       0U
#define OC_DOMAIN_CLR      2U
#define OC_DOMAIN_SA       3U

typedef struct {
    u32 ApplyTurboAndLimits, BspCores, BspBins, Reason, CurrentState;
    u64 Ap1AeAfter, Ap1AfAfter;
    u32 CoreOffsetEncoded;
    u32 ClrOffsetEncoded;
    u32 SaOffsetEncoded;
    u32 ApCpuid;
    u64 Msr610;
    u64 Msr601;
    u64 Msr1AD;
    u64 Msr1AE;
    u64 Msr1AF;
    u64 Msr620;
    u64 Msr194;
    u64 Ap194Before;
    u64 Ap194After;
    u64 Ap1AdBefore;
    u64 Ap1AdAfter;
    u64 Ap610After;
    u64 Ap8B;
} msr_payload_t;

typedef struct {
    u8  Phase;
    u8  Diag;
    u8  LockedSkip;
    u8  ApUnlocked;
    u32 CoreEnc;
    u32 ClrEnc;
    u32 SaEnc;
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
    u32 CsrEcSocket1;
    u32 CsrE8Socket1;
    u32 CsrAppliedS1;
} diag_log_t;

static u32 EncodeNegativeOffsetMv(u32 mv)
{
    u32 units, field;
    if (mv < 5U || mv > 1000U) return 0U;
    units = (mv * 1024U + 500U) / 1000U;
    if (units == 0U) return 0U;
    if (units > 1023U) units = 1023U;          /* 11-bit signed guard: [-1023, -1] */
    field = (0x800U - units) & 0x7FFU;
    return field << 21;
}

static int IsUnlockedHaswellEp(u32 *cpuidOut, u64 *ucodeOut)
{
    int regs[4] = { 0, 0, 0, 0 };
    u64 ucode;
    __cpuid(regs, 1);
    if (cpuidOut) *cpuidOut = (u32)regs[0];
    if (ucodeOut) *ucodeOut = 0;
    if ((u32)regs[0] != 0x000306F2U) return 0;
    __writemsr(0x8BUL, 0ULL);
    __cpuid(regs, 1);
    ucode = __readmsr(0x8BUL);
    if (ucodeOut) *ucodeOut = ucode;
    return ((ucode >> 32) == 0ULL) ? 1 : 0;
}

#define OC_MBX_READ(domain)  (0x80000010U | ((u32)(domain) << 8))
#define OC_MBX_WRITE(domain) (0x80000011U | ((u32)(domain) << 8))

static int WaitRunBusy(void)
{
    u32 spins;
    for (spins = 0; spins < 1000000U; spins++) {
        if ((__readmsr(0x150UL) & (1ULL << 63)) == 0ULL) return 1;
        _mm_pause();
    }
    return 0;
}

static int WriteOcMailboxOffset(u32 domain, u32 encodedOffset)
{
    u64 cmd, resp;
    u32 low, i;

    if (encodedOffset == 0U) return 0;

    cmd = ((u64)OC_MBX_READ(domain)) << 32;
    if (!WaitRunBusy()) return 0;
    __writemsr(0x150UL, cmd);
    if (!WaitRunBusy()) return 0;
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return 0;

    low = (u32)(resp & 0x1FFFFFULL) | encodedOffset;
    cmd = ((u64)OC_MBX_WRITE(domain)) << 32 | (u64)low;
    for (i = 0; i < 3U; i++) {
        if (!WaitRunBusy()) return 0;
        __writemsr(0x150UL, cmd);
        if (!WaitRunBusy()) return 0;
        resp = __readmsr(0x150UL);
        if (((resp >> 32) & 0xFFULL) == 0ULL) return 1;
        cmd = ((u64)OC_MBX_WRITE(domain)) << 32 |
              (u64)((u32)(resp & 0x1FFFFFULL) | encodedOffset);
    }
    return 0;
}

#if MP_ENABLE_SA_CSR
static int ApplyCsrRaplOnSocket(boot_services_t *bs, u8 socId, u32 pl1Raw, u32 pl2Raw, u32 tauRaw,
                                u32 *ecOut, u32 *e8Out)
{
    EFI_CPU_CSR_ACCESS_PROTOCOL *csr = 0;
    u32 ec, e8, newE8;

    if (bs == 0 || bs->LocateProtocol == 0) return 0;
    if (pl1Raw == 0U && pl2Raw == 0U) return 0;
    if (bs->LocateProtocol(&gCpuCsrGuid, 0, (void **)&csr) != EFI_SUCCESS || csr == 0) return 0;
    if (csr->ReadCpuCsr == 0 || csr->WriteCpuCsr == 0) return 0;

    ec = csr->ReadCpuCsr(socId, 0, 0x0A0040ECU);
    if (ecOut) *ecOut = ec;
    if ((ec & 0x80000000U) != 0U) return 0;

    e8 = csr->ReadCpuCsr(socId, 0, 0x0A0040E8U);
    if (e8Out) *e8Out = e8;
    if (pl1Raw != 0U) {
        newE8 = (e8 & 0xFFFF0000U) | (1U << 15) | (pl1Raw & 0x7FFFU);
        if (tauRaw != 0U) {
            newE8 = (newE8 & ~(0x7FU << 17)) | ((tauRaw & 0x7FU) << 17);
        }
        csr->WriteCpuCsr(socId, 0, 0x0A0040E8U, newE8);
    }
    if (pl2Raw != 0U) {
        csr->WriteCpuCsr(socId, 0, 0x0A0040ECU,
                         (ec & 0x7FFF0000U) | (1U << 15) | (pl2Raw & 0x7FFFU));
    }
    return 1;
}
#endif

/* 新诊断独立于历史 NV Log，避免旧工具按固定大小读取失败。 */
enum { MP_OK, MP_CONFIG, MP_BSP, MP_REQUEST, MP_CPU, MP_UCODE,
       MP_LOCKED, MP_BINS, MP_CORES, MP_DISPATCH, MP_READBACK };
typedef struct {
    u32 magic, version, reason, current, valid, package;
    u64 ae, af, readyAe, readyAf;
} mp_snap_t;
static mp_snap_t gMpSnap = { 0x31504D53U, 1, MP_DISPATCH };

static void PublishMp(runtime_services_t *rt)
{
    u16 name[] = { 'S','m','M','p','S','n','a','p',0 };
    if (rt && rt->SetVariable) rt->SetVariable(name,&gDiagGuid,6U,sizeof(gMpSnap),&gMpSnap);
}

static void EFIAPI ApplyMsrOnAp(void *ctx)
{
    msr_payload_t *p = (msr_payload_t *)ctx;
    u64 cur, af;
    p->CurrentState = 0;
    p->Ap1AdBefore = p->Ap194Before = 0;
    p->Ap1AdAfter = p->Ap1AeAfter = p->Ap1AfAfter = 0;
    p->Ap610After = p->Ap194After = 0;
    p->Ap194Before = __readmsr(0x194UL);
    p->Ap1AdBefore = __readmsr(0x1ADUL);
    if (!p->ApplyTurboAndLimits) {
        if (p->Ap194Before & SM_OC_LOCK) { p->Reason=MP_LOCKED; goto report; }
        WriteOcMailboxOffset(OC_DOMAIN_IA, p->CoreOffsetEncoded);
        WriteOcMailboxOffset(OC_DOMAIN_CLR,p->ClrOffsetEncoded);
#if MP_ENABLE_SA_CSR
        WriteOcMailboxOffset(OC_DOMAIN_SA,p->SaOffsetEncoded);
#endif
        if (p->Msr601) {
            cur = __readmsr(0x601UL);
            p->CurrentState = 1;
            if (!(cur & (1ULL<<31))) {
                __writemsr(0x601UL,(cur & ~0x1FFFULL) | p->Msr601);
                p->CurrentState = (__readmsr(0x601UL) & 0x1FFFU) == p->Msr601 ? 2U : 3U;
            }
        }
        goto report;
    }
    if (!IsUnlockedHaswellEp(&p->ApCpuid,&p->Ap8B)) {
        p->Reason = p->ApCpuid != 0x306F2U ? MP_CPU : MP_UCODE;
        return;
    }
    if (p->Ap194Before & SM_OC_LOCK) { p->Reason=MP_LOCKED; goto report; }
    if (((p->Ap194Before >> 17) & 7U) != p->BspBins) { p->Reason=MP_BINS; goto report; }
    if (!p->BspCores || p->BspCores > 18 ||
        ((__readmsr(0x35UL) >> 16) & 255U) != p->BspCores) { p->Reason=MP_CORES; goto report; }

    p->Reason=MP_OK;
    WriteOcMailboxOffset(OC_DOMAIN_IA, p->CoreOffsetEncoded);
    WriteOcMailboxOffset(OC_DOMAIN_CLR,p->ClrOffsetEncoded);
#if MP_ENABLE_SA_CSR
    WriteOcMailboxOffset(OC_DOMAIN_SA,p->SaOffsetEncoded);
#endif
    if (p->Msr601) {
        cur = __readmsr(0x601UL);
        p->CurrentState = 1;
        if (!(cur & (1ULL<<31))) {
            __writemsr(0x601UL,(cur & ~0x1FFFULL) | p->Msr601);
            p->CurrentState = (__readmsr(0x601UL) & 0x1FFFU) == p->Msr601 ? 2U : 3U;
        }
    }
    cur = __readmsr(0x610UL);
    if (!(cur >> 63)) {
        const u64 mask = 0x00FFFFFF00FFFFFFULL;
        __writemsr(0x610UL,(cur & ~mask) | (p->Msr610 & mask));
    }
    /* 仅使用请求语义生成控制位，保留 AP 本地保留位。 */
    af = (__readmsr(0x1AFUL) & ~SM_AF_MASK) | (p->Msr1AF & SM_AF_RATIOS);
    if (p->BspBins != 7U) af |= SM_AF_CTRL;
    __writemsr(0x1ADUL,p->Msr1AD);
    __writemsr(0x1AEUL,p->Msr1AE);
    __writemsr(0x1AFUL,af);
    __writemsr(0x620UL,(__readmsr(0x620UL) & ~0x7F7FULL) | (p->Msr620 & SM_RING_MASK));
    if (p->BspBins != 7U && (p->Msr194 & SM_OC_LOCK))
        __writemsr(0x194UL,p->Ap194Before | SM_OC_LOCK);
report:
    p->Ap1AdAfter = __readmsr(0x1ADUL);
    p->Ap1AeAfter = __readmsr(0x1AEUL);
    p->Ap1AfAfter = __readmsr(0x1AFUL);
    p->Ap610After = __readmsr(0x610UL);
    p->Ap194After = __readmsr(0x194UL);
    if (p->Reason == MP_OK && (p->Ap1AdAfter != p->Msr1AD ||
        p->Ap1AeAfter != p->Msr1AE || ((p->Ap1AfAfter ^ p->Msr1AF) & SM_AF_RATIOS)))
        p->Reason=MP_READBACK;
}

typedef struct { u64 Msr1AD, Msr610, Msr194, Msr1AE, Msr1AF; u32 valid; } rtb_probe_t;
static void EFIAPI ProbeMsrOnAp(void *ctx)
{
    rtb_probe_t *r = (rtb_probe_t *)ctx;
    int regs[4];
    __cpuid(regs,1);
    if (regs[0]!=0x306F2) return;
    r->Msr1AD = __readmsr(0x1ADUL);
    r->Msr1AE = __readmsr(0x1AEUL);
    r->Msr1AF = __readmsr(0x1AFUL);
    r->Msr610 = __readmsr(0x610UL);
    r->Msr194 = __readmsr(0x194UL);
    r->valid=1;
}

static u32 SnapshotPackageMsrsFromBsp(msr_payload_t *p, runtime_services_t *rt)
{
    static const efi_guid_t id = {0xA134C001U,1,0x4C34,{0x9A,0,0,0,0,0,0,1}};
    u16 name[] = { 'S','m','P','e','r','f','S','n','a','p',0 };
    sm_perf_t snap;
    uptr len=sizeof(snap);
    u32 attr=0, i;
    p->ApplyTurboAndLimits=0;
    if (!IsUnlockedHaswellEp(0,0)) return MP_BSP;
    p->BspCores=(u32)(__readmsr(0x35UL)>>16)&255U;
    if (!p->BspCores || p->BspCores>18) return MP_CORES;
    p->Msr194=__readmsr(0x194UL);
    p->BspBins=(u32)(p->Msr194>>17)&7U;
    /* 只接受本次启动的易失请求。即便旧 DXE 将单独 bit63 变化算作失配，
     * 仍按真实倍率字段核验。不给来自变量的任意数据直接写 MSR。 */
    if (rt->GetVariable(name,&id,&attr,&len,&snap)!=EFI_SUCCESS ||
        len!=sizeof(snap) || attr!=6 || snap.magic!=0x31504653U || snap.version!=1 ||
        (snap.stage!=1 && snap.stage!=2) || snap.cpu!=0x306F2U || snap.ucode ||
        !(snap.flags & 1U) || ((snap.before.lock>>17)&7U)!=p->BspBins ||
        (snap.target.af>>63)!=(p->BspBins!=7U)) return MP_REQUEST;
    p->Msr1AD=__readmsr(0x1ADUL);
    p->Msr1AE=__readmsr(0x1AEUL);
    p->Msr1AF=__readmsr(0x1AFUL) & SM_AF_RATIOS;
    if (snap.target.ad!=p->Msr1AD || snap.target.ae!=p->Msr1AE ||
        (snap.target.af & SM_AF_RATIOS)!=p->Msr1AF ||
        snap.after.ad!=p->Msr1AD || snap.after.ae!=p->Msr1AE ||
        (snap.after.af & SM_AF_RATIOS)!=p->Msr1AF) return MP_REQUEST;
    for (i=0; i<p->BspCores; ++i) {
        u64 reg=i<8 ? p->Msr1AD : i<16 ? p->Msr1AE : p->Msr1AF;
        u32 ratio=(u32)(reg>>((i&7)*8)) & 255U;
        if (!SmRatio(ratio) || (p->BspBins!=7 && ratio!=(p->Msr1AD & 255U)))
            return MP_REQUEST;
    }
    p->Msr610=__readmsr(0x610UL) & ~(1ULL<<63);
    p->Msr620=__readmsr(0x620UL);
    p->ApplyTurboAndLimits=1;
    return MP_OK;
}

static int ReadSetupOffsets(runtime_services_t *rt, boot_services_t *bs,
                            u32 *coreEncOut, u32 *clrEncOut, u32 *saEncOut, u64 *current)
{
    static const char vtag[] = "IntelSetup";
    u16 varName[sizeof(vtag)];
    u8 *buf = 0;
    u32 attrs = 0;
    uptr cfgSize = INTEL_SETUP_SIZE;
    uptr size = cfgSize;
    efi_status_t status;
    int ocEnabled = 0;
    uptr i;

    *current = 0;
    *coreEncOut = 0U;
    *clrEncOut  = 0U;
    *saEncOut   = 0U;
    if (rt == 0 || rt->GetVariable == 0) return 0;
    if (!cfgSize || cfgSize > 0x4000U || OFF_OC_FEATURE >= cfgSize ||
        OFF_CORE_VOLT_MV+2 > cfgSize || OFF_CORE_VOLT_NEG >= cfgSize ||
        OFF_CLR_VOLT_MV+2 > cfgSize || OFF_CLR_VOLT_NEG >= cfgSize ||
        OFF_SA_VOLT_MV+2 > cfgSize || OFF_SA_VOLT_NEG >= cfgSize) return 0;

    for (i = 0; i < sizeof(vtag); i++) varName[i] = (u16)(u8)vtag[i];

    if (bs->AllocatePool(EFI_LOADER_DATA, cfgSize, (void **)&buf) != EFI_SUCCESS || buf == 0) {
        return 0;
    }

    status = rt->GetVariable(varName, &gIntelSetupGuid, &attrs, &size, buf);
    if (status == EFI_SUCCESS && size == cfgSize && buf[OFF_OC_FEATURE] == 1U) {
        u16 coreMv  = *(u16 *)(buf + OFF_CORE_VOLT_MV);
        u8  coreNeg = buf[OFF_CORE_VOLT_NEG];
        u16 clrMv   = *(u16 *)(buf + OFF_CLR_VOLT_MV);
        u8  clrNeg  = buf[OFF_CLR_VOLT_NEG];
        u16 saMv    = *(u16 *)(buf + OFF_SA_VOLT_MV);
        u8  saNeg   = buf[OFF_SA_VOLT_NEG];

        ocEnabled = 1;
        *current = SmRequestedCurrent(buf, (u32)size, (u32)OFF_PP0_CUR_EN, (u32)OFF_PP0_CUR_LIM);
        if (coreMv != 0U && coreNeg == 1U) *coreEncOut = EncodeNegativeOffsetMv((u32)coreMv);
        if (clrMv != 0U  && clrNeg == 1U)  *clrEncOut  = EncodeNegativeOffsetMv((u32)clrMv);
        if (saMv != 0U   && saNeg == 1U)   *saEncOut   = EncodeNegativeOffsetMv((u32)saMv);
    }

    bs->FreePool(buf);
    return ocEnabled;
}

static void WriteDiag(runtime_services_t *rt, u8 value)
{
    static const char tag[] = MP_VAR_PREFIX "Dig";
    u16 name[sizeof(tag)];
    uptr i;
    if (rt == 0 || rt->SetVariable == 0) return;
    for (i = 0; i < sizeof(tag); i++) name[i] = (u16)(u8)tag[i];
    rt->SetVariable(name, &gDiagGuid, 7U /* NV|BS|RT */, 1, &value);
}

static void WriteDiagLog(runtime_services_t *rt, const diag_log_t *logData)
{
    static const char tag[] = MP_VAR_PREFIX "Log";
    u16 name[sizeof(tag)];
    uptr i;
    if (rt == 0 || rt->SetVariable == 0 || logData == 0) return;
    for (i = 0; i < sizeof(tag); i++) name[i] = (u16)(u8)tag[i];
    rt->SetVariable(name, &gDiagGuid, 7U /* NV|BS|RT */, sizeof(*logData), logData);
}

static u32           gSyncState[2] = { 1U, 0U };
static diag_log_t    gDiagLog      = { 1U };
static msr_payload_t gPayload      = { 1U };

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

static int RunSync(system_table_t *st, u8 phase)
{
    boot_services_t *bs;
    mp_services_t *mp = 0;
    efi_status_t status;
    uptr total = 0, enabled = 0, bsp = 0, i;
    efi_processor_info_t bspInfo, info;
    u32 donePkgs[16];
    u32 doneCount = 0;
    u8 diag = 0;

    if (gSyncState[1] != 0U) return 1;
    if (st == 0 || st->BootServices == 0) return 0;
    bs = st->BootServices;

    if (!TryLocateMp(bs, &mp)) return 0;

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

    gPayload.CoreOffsetEncoded   = 0U;
    gPayload.ClrOffsetEncoded    = 0U;
    gPayload.SaOffsetEncoded     = 0U;
    gPayload.ApplyTurboAndLimits = 0U;
    gPayload.Msr601              = 0ULL;
    gPayload.Msr610              = 0ULL;
    gPayload.Msr1AD              = 0ULL;
    gPayload.Msr1AE              = 0ULL;
    gPayload.Msr1AF              = 0ULL;
    gPayload.Msr620              = 0ULL;
    gPayload.Msr194              = 0ULL;
    gPayload.ApCpuid             = 0U;
    gPayload.Ap194Before         = 0ULL;
    gPayload.Ap194After          = 0ULL;
    gPayload.Ap1AdBefore         = 0ULL;
    gPayload.Ap1AdAfter          = 0ULL;
    gPayload.Ap610After          = 0ULL;
    gPayload.Ap8B                = 0ULL;

    if (!ReadSetupOffsets(st->RuntimeServices, bs,
                          &gPayload.CoreOffsetEncoded, &gPayload.ClrOffsetEncoded,
                          &gPayload.SaOffsetEncoded, &gPayload.Msr601)) {
        gMpSnap.reason=MP_CONFIG;
        PublishMp(st->RuntimeServices);
        gDiagLog.Diag = 0x04;
        WriteDiag(st->RuntimeServices, 0x04);
        WriteDiagLog(st->RuntimeServices, &gDiagLog);
        return 1;
    }

    {
        u32 bspReason = SnapshotPackageMsrsFromBsp(&gPayload,st->RuntimeServices);
        int hasAuxSync = (gPayload.CoreOffsetEncoded != 0U || gPayload.ClrOffsetEncoded != 0U ||
                          gPayload.SaOffsetEncoded != 0U || gPayload.Msr601 != 0ULL);
        gMpSnap.reason = bspReason;
        gDiagLog.CoreEnc = gPayload.CoreOffsetEncoded;
        gDiagLog.ClrEnc  = gPayload.ClrOffsetEncoded;
        gDiagLog.SaEnc   = gPayload.SaOffsetEncoded;
        gDiagLog.Bsp1Ad  = gPayload.Msr1AD;
        gDiagLog.Bsp610  = gPayload.Msr610;
        gDiagLog.Bsp194  = gPayload.Msr194;

        if (bspReason != MP_OK) {
            if (phase != 3 && bspReason == MP_REQUEST) {
                PublishMp(st->RuntimeServices);
                /* 若 MP 比主 DXE 先派发，只在 Ready 时再尝试一次。 */
                gSyncState[1]=0;
                gDiagLog.Diag = 0x05;
                WriteDiag(st->RuntimeServices, 0x05);
                WriteDiagLog(st->RuntimeServices, &gDiagLog);
                return 1;
            }
            if (!hasAuxSync) {
                PublishMp(st->RuntimeServices);
                gDiagLog.Diag = 0x05;
                WriteDiag(st->RuntimeServices, 0x05);
                WriteDiagLog(st->RuntimeServices, &gDiagLog);
                return 1;
            }
        }

        gMpSnap.reason = (bspReason == MP_OK) ? MP_DISPATCH : bspReason;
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
                if (donePkgs[pIdx] == info.Location.Package) { alreadyDone = 1; break; }
            }
            if (alreadyDone) continue;

            gPayload.Reason = bspReason;
            status = mp->StartupThisAP(mp, ApplyMsrOnAp, i, 0, 100000, (void *)&gPayload, 0);
        if (status == EFI_SUCCESS && doneCount < 16U) {
            donePkgs[doneCount++] = info.Location.Package;
            if (doneCount == 1U) {
                gMpSnap.package=info.Location.Package;
                gMpSnap.reason=gPayload.Reason;
                gMpSnap.current=gPayload.CurrentState;
                gMpSnap.valid=(gPayload.ApCpuid==0x306F2U && !(gPayload.Ap8B>>32));
                gMpSnap.ae=gPayload.Ap1AeAfter;
                gMpSnap.af=gPayload.Ap1AfAfter;
                if (gPayload.Reason==MP_OK && info.Location.Package <= 255U) {
#if MP_ENABLE_SA_CSR
#ifdef SNOWMOD_DYNAMIC_CFG
                    if ((gSnowCfg.flags & 1U) != 0U)
#endif
                    {
                        u32 pl1Raw = (u32)(gPayload.Msr610 & 0x7FFFU);
                        u32 pl2Raw = (u32)((gPayload.Msr610 >> 32) & 0x7FFFU);
                        u32 tauRaw = (u32)((gPayload.Msr610 >> 17) & 0x7FU);
                        gDiagLog.CsrEcSocket1 = 0U;
                        gDiagLog.CsrE8Socket1 = 0U;
                        gDiagLog.CsrAppliedS1 = (u32)ApplyCsrRaplOnSocket(
                            bs, (u8)info.Location.Package, pl1Raw, pl2Raw, tauRaw, &gDiagLog.CsrEcSocket1, &gDiagLog.CsrE8Socket1);
                    }
#endif
                }
                gDiagLog.Ap194Before = gPayload.Ap194Before;
                gDiagLog.Ap194After  = gPayload.Ap194After;
                gDiagLog.Ap1AdBefore = gPayload.Ap1AdBefore;
                gDiagLog.Ap1AdAfter  = gPayload.Ap1AdAfter;
                gDiagLog.Ap610After  = gPayload.Ap610After;
                gDiagLog.ApUnlocked  = (gPayload.ApCpuid == 0x000306F2U && (gPayload.Ap8B >> 32) == 0ULL) ? 1U : 0U;
                gDiagLog.LockedSkip  = ((gPayload.Ap194Before & (1ULL << 20)) != 0ULL &&
                                        (gPayload.Ap194After  & (1ULL << 20)) != 0ULL &&
                                        gPayload.Ap1AdBefore == gPayload.Ap1AdAfter) ? 1U : 0U;
            }
        }
    }

    PublishMp(st->RuntimeServices);
    diag = (u8)(0x10U + (doneCount > 0x0FU ? 0x0FU : doneCount));
    gDiagLog.Diag = diag;
    WriteDiag(st->RuntimeServices, diag);
    WriteDiagLog(st->RuntimeServices, &gDiagLog);
    }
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

        if (!(gMpSnap.valid & 1U) || info.Location.Package != gMpSnap.package) continue;
        probe.valid=0;
        probe.Msr1AD = 0ULL; probe.Msr610 = 0ULL; probe.Msr194 = 0ULL;
        if (mp->StartupThisAP(mp, ProbeMsrOnAp, i, 0, 100000, &probe, 0) == EFI_SUCCESS && probe.valid) {
            gMpSnap.readyAe=probe.Msr1AE;
            gMpSnap.readyAf=probe.Msr1AF;
            gMpSnap.valid |= 2;
            PublishMp(st->RuntimeServices);
            gDiagLog.Rtb1AdSocket1 = probe.Msr1AD;
            gDiagLog.Rtb610Socket1 = probe.Msr610;
            gDiagLog.Rtb194Socket1 = probe.Msr194;
            WriteDiagLog(st->RuntimeServices, &gDiagLog);
        }
        break;
    }
}

efi_status_t EFIAPI EfiDriverEntry(void *ImageHandle, system_table_t *SystemTable)
{
    boot_services_t *bs;
    void *evFw = 0, *evStd = 0, *evRtb = 0;
    void *regFw = 0, *regStd = 0;

    (void)ImageHandle;
    if (SystemTable == 0 || SystemTable->BootServices == 0) return EFI_SUCCESS;
    bs = SystemTable->BootServices;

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
