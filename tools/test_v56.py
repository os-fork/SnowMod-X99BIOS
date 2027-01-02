"""MSVC 离线验证。只在进程内模拟 DXE 服务与寄存器，不执行特权指令。"""
import pathlib
import subprocess
import tempfile

import upgrade_v51 as u
import converge_roms as cr

HARNESS = r"""
#define __readmsr mockRead
#define __writemsr mockWrite
#define __cpuid mockCpu
#include "A134C001.c"
static u64 bank[0x800];
static u32 mockMin=12, mockMax;
static u32 revision, skipRing, locked, off, mode, fakeCpu=0x306F2;
static u32 ocDom[4], ocWrote[4], mockCoreMax, mockXeSup, mockXe[8];
static u32 mockPl1En, mockPl1Val, mockPl2En, mockPl2Val, mockPl1Tau;
static u32 writes[0x800], dropAf, drop601, pwrCount, ocCount, ppEn, ppRaw, csrReg[2], csrDrop, csrWrites;
static u32 mockSvidSup=1, mockSvidMv=0, svidCmd13Count=0, svidCmd13Resp[4], svidCmd12Resp=0;
static u32 svidRstVal=0, svidRstPresent=0, svidRstSetFail=0, svidRstVerifyBad=0, svidRstSetCount=0, svidRstLastVal=0;
static u32 resetArchReady=1, resetCalls=0, lastResetType=99;
static u32 csrRead(u8 soc,u8 box,u32 off) { return csrReg[(off>>2)&1]; }
static void csrWrite(u8 soc,u8 box,u32 off,u32 data) {
    csrWrites++; if (!csrDrop) csrReg[(off>>2)&1]=data;
}
static EFI_CPU_CSR_ACCESS_PROTOCOL csr={0,csrRead,csrWrite};
static u32 dummyResetArch=0;
static u64 locate(const efi_guid_t *id,void *reg,void **out) {
    if (id->a == 0x27CFAC88U) {
        if (!resetArchReady) return 14;
        *out=&dummyResetArch; return 0;
    }
    *out=&csr; return 0;
}
static void EFIAPI mockReset(u32 type, efi_status_t stCode, uptr sz, void *data) {
    resetCalls++; lastResetType=type;
}
static int callbacks, publications, bad, failEnd, failReady;
static void (*endCb)(void*,void*);
static void *endCtx;
static runtime_services_t rt;
static boot_services_t bs;
static system_table_t st;
static void (*cb)(void*,void*);
static void *ctx;
u64 mockRead(unsigned long i) { return i==0x8B ? ((u64)revision<<32) : bank[i]; }
void mockWrite(unsigned long i,u64 v) {
    writes[i]++;
    if (i==0x1AF) v^=dropAf==1?SM_AF_CTRL:dropAf==2?1ULL:dropAf==3?0x10000ULL:0ULL;
    if (i==0x601 && drop601) return;
    if(i!=0x8B && (locked || off)) bad=1;
    if(i==0x620 && skipRing) return;
    if(i==0x150) {
        u32 cmd = (u32)(v >> 32);
        u32 dom = (cmd >> 8) & 3U;
        if ((cmd & 0xFFU) == 0x10U) { bank[0x150] = (u64)ocDom[dom]; return; }
        if ((cmd & 0xFFU) == 0x11U) { ocDom[dom] = (u32)v; ocWrote[dom] = 1U; bank[0x150] = (u64)(u32)v; return; }
        if ((cmd & 0xFFU) == 0x12U) { bank[0x150] = (u64)svidCmd12Resp; return; }
        if ((cmd & 0xFFU) == 0x13U) {
            u32 idx = (svidCmd13Count < 4U) ? svidCmd13Count : 3U;
            svidCmd13Count++;
            bank[0x150] = ((u64)svidCmd13Resp[idx]) << 32;
            return;
        }
        bank[0x150] = 0ULL; return;
    }
    bank[i]=v;
}
void mockCpu(int r[4],int leaf) { r[0]=(int)fakeCpu; }
static u64 get(u16 *name,const efi_guid_t *guid,u32 *attrs,uptr *n,void *dst) {
    u8 *s=dst;
    uptr j;
    if(name[0]=='S' && name[1]=='m' && name[2]=='S' && name[6]=='R') {
        if(!svidRstPresent) return 14;
        *attrs=7; *n=1; s[0]=(u8)(svidRstVerifyBad ? 0U : svidRstVal); return 0;
    }
    if(name[0]=='S') {
        *attrs=7; *n=1; s[0]=(u8)mode; return 0;
    }
    for(j=0;j<*n;j++) s[j]=0;
    s[OFF_OC_FEATURE]=(u8)!off; s[OFF_CLR_MIN_RATIO]=(u8)mockMin; s[OFF_CLR_MAX_RATIO]=(u8)mockMax;
    if(mockMin==11){s[OFF_PP0_CUR_EN]=1; s[OFF_PP0_CUR_LIM]=123;}
    if(ppEn) {
        s[OFF_PP0_CUR_EN]=(u8)ppEn; s[OFF_PP0_CUR_LIM]=(u8)ppRaw; s[OFF_PP0_CUR_LIM+1]=(u8)(ppRaw>>8);
    }
    if(mockPl1En) {
        s[OFF_PL1_EN]=(u8)mockPl1En;
        s[OFF_PL1_VAL]=(u8)(mockPl1Val & 0xFFU);
        s[OFF_PL1_VAL+1U]=(u8)((mockPl1Val >> 8) & 0xFFU);
    }
    if(mockPl2En) {
        s[OFF_PL2_EN]=(u8)mockPl2En;
        s[OFF_PL2_VAL]=(u8)(mockPl2Val & 0xFFU);
        s[OFF_PL2_VAL+1U]=(u8)((mockPl2Val >> 8) & 0xFFU);
    }
    if(mockPl1Tau) {
        s[OFF_PL1_TIME_WIN]=(u8)(mockPl1Tau & 0xFFU);
        s[OFF_PL1_TIME_WIN+1U]=(u8)((mockPl1Tau >> 8) & 0xFFU);
    }
    s[OFF_SVID_SUPPORT]=(u8)mockSvidSup;
    s[OFF_SVID_VOLT_MV]=(u8)(mockSvidMv & 0xFFU);
    s[OFF_SVID_VOLT_MV+1U]=(u8)((mockSvidMv >> 8) & 0xFFU);
    s[OFF_CORE_MAX_RATIO]=(u8)mockCoreMax;
    s[OFF_PL2_VAL + 0x1FU]=(u8)mockXeSup;
    for(j=0;j<8U;j++) {
        uptr xeOff = OFF_SVID_SUPPORT + 0x39U + j * 2U;
        s[xeOff]=(u8)(mockXe[j] & 0xFFU);
        s[xeOff+1U]=(u8)((mockXe[j] >> 8) & 0xFFU);
    }
    return 0;
}
static u64 set(u16 *name,const efi_guid_t *guid,u32 attr,uptr n,const void *src) {
    if(n==1 && attr==7 && name[0]=='S' && name[1]=='m' && name[2]=='S' && name[6]=='R') {
        svidRstSetCount++;
        if (svidRstSetFail) return 1;
        svidRstLastVal = *(const u8*)src;
        svidRstVal = svidRstLastVal;
        svidRstPresent = 1;
        return 0;
    }
    if(n==224 && attr==6) publications++;
    if(n==56 && attr==6) ocCount++;
    if(n==sizeof(sm_power_t) && attr==6 && name[2]=='P' && name[3]=='w' &&
       ((sm_power_t*)src)->magic==0x31575053U && ((sm_power_t*)src)->version==2U) pwrCount++;
    return 0;
}
static u64 event(u32 t,uptr tpl,void (*fn)(void*,void*),void *c,const efi_guid_t *g,void **e) {
    if(t!=0x200 || tpl!=8) bad=1;
    if(g->a==0x02CE967AU) {
        if(failEnd) return 1;
        endCb=fn; endCtx=c; *e=c; return 0;
    }
    if(g->a!=0x7CE88FB3U) bad=1;
    if(failReady) return 1;
    callbacks++; cb=fn; ctx=c; *e=c; return 0;
}
#define CHECK(x) do { if(!(x)) return __LINE__; } while(0)
int mainCRTStartup(void) {
    u32 i;
    u64 af=0x123456789ABC0000ULL;
    CHECK(SmTurboLast(af,31,1)==0x923456789ABC1F1FULL);
    CHECK(SmTurboLast(af | (1ULL<<63),31,0)==0x123456789ABC1F1FULL);
    CHECK(SmRing(0x101E,12,0,0)==0x101E);
    CHECK(SmRing(0x101E,12,0,1)==0x181E);
    CHECK(SmRing(0x101E,12,0,2)==0x1B1E);
    CHECK(SmRing(0x101E,12,0,4)==0x0C1E);
    CHECK(SmRing(0x101E,22,0,2)==0x161E);
    CHECK(SmRing(0x101E,30,25,2)==0x1919);
    CHECK(SmRing(0xFFFF809E,12,0,2)==0xFFFF9B9E);
    CHECK(SmRing(0x0C1B,12,0,1)==0x161B && SmRing(0x0C1B,12,0,2)==0x181B);
    CHECK(SmRing(0,12,0,2)==0);
    CHECK(!SmRingRequested(12,0,0) && SmRingRequested(12,0,4));
    CHECK(!SmRingRequested(255,255,0) && SmRingRequested(8,0,0));
    CHECK(SmRingRequested(11,0,0) && SmRingRequested(0,27,0));
    CHECK(SmRing(0x0C1B,27,27,1)==0x1B1B && SmRing(0x0C1B,27,27,2)==0x1B1B);
    CHECK(!SmMode(0,2) && !SmMode(1,255) && !SmMode(1,3));
    rt.Hdr.HeaderSize=sizeof(rt);
    rt.GetVariable=get; rt.SetVariable=set; rt.ResetSystem=mockReset;
    st.RuntimeServices=&rt; st.BootServices=&bs;
    bs.Hdr.HeaderSize=sizeof(bs); bs.CreateEventEx=event;
    for(i=0;i<12;i++){
        u32 j;
        volatile u8 *mem=(volatile u8*)&gPerf;
        for(j=0;j<sizeof(gPerf);j++) mem[j]=0;
        for(j=0;j<0x800;j++) ((volatile u64*)bank)[j]=0;
        mode=i<3?i:1; locked=i==3; off=i==4; revision=i==5?42:0;
        endCb=0; failEnd=i==7; skipRing=i==6; callbacks=publications=0;
        if(i==7) mode=255;
        if(i==8) bs.CreateEventEx=0;
        if(i==9) fakeCpu=0x406F1;
        if(i>=10){
            fakeCpu=0x306F2; bs.CreateEventEx=event; revision=42; mode=0;
            mockMin=i==10?11:27; mockMax=i==10?0:27;
        }
        bank[0x1AD]=0x1A1F; bank[0x1AF]=af; bank[0x620]=0x0C1E;
        bank[0x194]=locked?SM_OC_LOCK:0;
        EfiDriverEntry(0,&st);
        CHECK(!bad);
        if(i==9){ CHECK(!publications && bank[0x620]==0x0C1E && bank[0x1AD]==0x1A1F); continue; }
        CHECK(publications==1 && gPerf.stage==1);
        if(locked || off) { CHECK(gPerf.flags==128 && gDiag==(locked?DIAG_OC_SKIPPED:DIAG_OC_OFF)); }
        else if(revision){ CHECK(gPerf.flags==(i==10?386:130) && bank[0x1AD]==0x1A1F && bank[0x620]==(i==10?0x0B1E:i==11?0x1B1B:0x181E)); }
        else {
            CHECK(bank[0x1AD]==0x1F1F1F1F1F1F1F1FULL && bank[0x1AE]==bank[0x1AD]);
            CHECK(bank[0x1AF]==0x923456789ABC1F1FULL);
            CHECK(bank[0x620]==((skipRing||i==7||!mode)?0x0C1E:mode==1?0x181E:0x1B1E));
            CHECK(!!(gDiag & DIAG_VERIFY_FAIL)==skipRing);
        }
        if(i==8){ CHECK(!callbacks && (gPerf.flags&64)); continue; }
        CHECK(callbacks==1);
        if(i==7) CHECK(!endCb && (gPerf.flags&0x600U)==0x600U && (gPower.csrStageValid & PWR_STAGE_END_REG_FAIL));
        else if(locked || off || revision) {
            CHECK(endCb && (gPerf.flags&0x600U)==0U);
            endCb(0,endCtx);
            CHECK((gPower.csrStageValid & PWR_STAGE_END_SEEN) && !(gPerf.flags&0x3800U));
        } else {
            CHECK(endCb && (gPerf.flags&0x600U)==0x200U);
            if(i==2) bank[0x1AF]&=~(1ULL<<63);
            if(i==6) bank[0x1AD]=0;
            endCb(0,endCtx);
            CHECK((gPower.csrStageValid & PWR_STAGE_END_SEEN) && (gPerf.flags&0x3800U)==(i==2?0x800U:i==6?0x3800U:0x1800U));
            if(i==0) bank[0x1AF]&=~(1ULL<<63);
        }
        if(i==1){bank[0x620]=0x0C1E; bank[0x1AD]=0;}
        cb(0,ctx);
        CHECK(publications==2 && gPerf.stage==2);
        if(i==0 || i==2) CHECK(!(gPerf.flags&16U) && (gPerf.flags&(SM_AF_CHANGED<<2)) && !(bank[0x1AF]>>63));
        if(i==10) CHECK(gPerf.target.power==(123ULL<<32) && gPerf.target.lock==0x7B0000007BULL);
        if(i==1) { CHECK((gPerf.flags&48)==48); }
    }
    mockMin=12; mockMax=0;
    /* ocBins == 7 per-core XE Ratio Limit tests */
    fakeCpu=0x306F2; revision=0; skipRing=0; locked=0; off=0; mode=0; bs.CreateEventEx=event;
    for(i=0;i<5;i++){
        u32 j;
        volatile u8 *mem=(volatile u8*)&gPerf;
        for(j=0;j<sizeof(gPerf);j++) mem[j]=0;
        for(j=0;j<0x800;j++) ((volatile u64*)bank)[j]=0;
        for(j=0;j<4;j++){ ocDom[j]=0; ocWrote[j]=0; }
        for(j=0;j<8;j++) mockXe[j]=0;
        callbacks=publications=0; bad=0; gDiag=0;
        bank[0x194] = 7ULL << 17;
        bank[0x35]  = 6ULL << 16;
        bank[0x1AD] = 0x0000242424252626ULL;
        bank[0x1AE] = 0ULL;
        bank[0x1AF] = 0ULL;
        ocDom[0] = 0x26U;
        if(i==0){
            mockCoreMax=0; mockXeSup=1;
            mockXe[0]=47; mockXe[1]=46; mockXe[2]=45; mockXe[3]=45; mockXe[4]=44; mockXe[5]=44;
        } else if(i==1){
            mockCoreMax=0; mockXeSup=1;
            mockXe[0]=45; mockXe[1]=47;
        } else if(i==2){
            mockCoreMax=46; mockXeSup=1;
            mockXe[0]=47; mockXe[1]=46; mockXe[2]=45; mockXe[3]=45; mockXe[4]=44; mockXe[5]=44;
        } else if(i==4){
            mockCoreMax=0; mockXeSup=1;
            mockXe[1]=36; mockXe[2]=34;
            ocDom[0]=40;
        } else {
            mockCoreMax=0; mockXeSup=0;
            mockXe[0]=47; mockXe[1]=46;
        }
        EfiDriverEntry(0,&st);
        CHECK(!bad);
        CHECK((bank[0x1AF] >> 63) == 0ULL);
        CHECK((bank[0x194] & SM_OC_LOCK) == 0ULL);
        CHECK(!(gDiag & DIAG_VERIFY_FAIL));
        if(i==0){
            CHECK(ocWrote[0]==1U && (ocDom[0]&0xFFU)==47U);
            CHECK(bank[0x1AD]==0x00002C2C2D2D2E2FULL);
            CHECK(bank[0x1AE]==0ULL);
            CHECK((gDiag & (DIAG_XE_BYPASS | DIAG_TURBO)) == (DIAG_XE_BYPASS | DIAG_TURBO));
        } else if(i==1){
            CHECK((ocDom[0]&0xFFU)==45U);
            CHECK(bank[0x1AD]==0x0000242424252D2DULL);
        } else if(i==2){
            CHECK((ocDom[0]&0xFFU)==46U);
            CHECK(bank[0x1AD]==0x2E2E2E2E2E2E2E2EULL);
        } else if(i==4){
            CHECK(!ocWrote[0] && ocDom[0]==40 && (gDiag & DIAG_TURBO));
            CHECK(bank[0x1AD]==0x0000222222222426ULL);
        } else {
            CHECK(ocWrote[0]==0U);
            CHECK(bank[0x1AD]==0x0000242424252626ULL);
            CHECK((gDiag & DIAG_XE_BYPASS) != 0U && (gDiag & DIAG_TURBO) == 0U);
        }
    }
    CHECK(sizeof(sm_perf_t)==224 && sizeof(snowmod_oc_snap_t)==56 && sizeof(sm_power_t)==168 && ocCount && pwrCount);
    mockXeSup=mockCoreMax=0;
    bs.LocateProtocol=locate;
    for(i=0;i<10;i++) {
        u32 j;
        for(j=0;j<sizeof(gPerf);j++) ((volatile u8*)&gPerf)[j]=0;
        bank[0x194]=0; bank[0x1AD]=0x2626; bank[0x1AF]=0;
        bank[0x610]=i==5||i==6?1ULL<<63:0;
        writes[0x610]=0;
        bank[0x606]=0xA0003; bank[0x614]=0x002F091002280488ULL; bank[0xCE]=0x20000000ULL;
        bank[0x601]=i==6 ? 0x80000438U : 1080;
        writes[0x601]=writes[0x1AF]=csrWrites=pwrCount=0;
        mockPl1En=mockPl1Val=mockPl2En=mockPl2Val=mockPl1Tau=0;
        ppEn=i==0?0:i==9?2:1;
        ppRaw=i==1?0:i==2?1080:i==3?2040:2048;
        dropAf=i<4?i:0; drop601=i==7;
        csrReg[0]=0; csrReg[1]=i==5?0x80000000U:0; csrDrop=i==4;
        EfiDriverEntry(0,&st);
        CHECK(writes[0x610]==(i!=5 && i!=6));
        CHECK(gPower.version==2U && gPower.units606==0xA0003 && gPower.info614==0x002F091002280488ULL);
        CHECK(gPower.platformInfoCE==0x20000000ULL && gPower.skuMaxTauRaw==0x2FU);
        CHECK(gPower.before601==(i==6?0x80000438U:1080));
        CHECK(gPower.after601==bank[0x601] && pwrCount==1);
        CHECK(writes[0x601]==(i>=2 && i!=6 && i!=9));
        CHECK(gPower.requested==(i<2||i==9?0:i==2?1080:2040));
        CHECK(gPower.pp0==(i<2||i==9?PWR_NONE:i==6?PWR_LOCK:i==7?PWR_DIFF:PWR_WRITTEN));
        CHECK(gPower.csr==(i==4?PWR_DIFF:i==5?PWR_LOCK:PWR_WRITTEN));
        CHECK(csrWrites==(i==5?0:2) && gPower.csrValid);
        CHECK(!!(gDiag & DIAG_TURBO)==(i!=2) && !!(gDiag & DIAG_VERIFY_FAIL)==(i==2));
        CHECK(!!(gPerf.flags & SM_AF_CHANGED)==(i==1));
        CHECK(!!(gPerf.flags & SM_AF_RESERVED)==(i==3));
        if (i==8) bank[0x1AE]^=1;
        bank[0x601]|=0x80000000U;
        cb(0,ctx);
        CHECK(gPower.ready601==bank[0x601] && (gPower.csrStageValid & PWR_STAGE_READY_CSR) && pwrCount==2 && writes[0x1AF]==1);
        CHECK(!!(gPerf.flags&16)==(i==2 || i==8));
        CHECK(!!(gPerf.flags&(SM_AF_RESERVED<<2))==(i==3));
    }
    /* TF V3.0 0x00430000 CSR vs MSR parity + EndOfDxe/ReadyToBoot readback & drift */
    {
        u32 j;
        for(j=0;j<sizeof(gPerf);j++) ((volatile u8*)&gPerf)[j]=0;
        bank[0x194]=0; bank[0x1AD]=0x2626; bank[0x1AF]=0;
        bank[0x606]=0xA0E03ULL; bank[0x614]=0x002F091002280488ULL; bank[0xCE]=0x20000000ULL;
        bank[0x610]=0x004385AA00148488ULL; bank[0x601]=0x580ULL;
        csrReg[0]=0; csrReg[1]=0; csrDrop=0; csrWrites=pwrCount=0; dropAf=0; drop601=0;
        ppEn=0; mockPl1En=1; mockPl1Val=230; mockPl2En=1; mockPl2Val=250; mockPl1Tau=56;
        gDiag=0;
        EfiDriverEntry(0,&st);
        CHECK(gPower.csr==PWR_WRITTEN && gPower.csrValid==1U);
        CHECK(gPower.before610==0x004385AA00148488ULL && gPower.after610==0x004387D000DE8730ULL);
        CHECK(gPower.afterE8==0x00DE8730U && gPower.afterEc==0x000087D0U);
        CHECK(gPower.requestedTauRaw==0x6FU && gPower.skuMaxTauRaw==0x2FU);
        CHECK((gPower.powerMismatch & PWR_MIS_AFTER_EC_HI)!=0U);
        CHECK((gPower.powerMismatch & (PWR_MIS_AFTER_E8 | PWR_MIS_AFTER_EC_LO | PWR_MIS_AFTER_LOCK))==0U);
        /* Mutate before EndOfDxe; verify EndOfDxe captures without clobbering before/after */
        bank[0x610]=0x004385AA00DE8488ULL;
        csrReg[0]=0x00DE8488U;
        bank[0x601]=0x80000580ULL;
        endCb(0,endCtx);
        CHECK(gPower.endE8==0x00DE8488U && gPower.endEc==0x000087D0U);
        CHECK(gPower.end610==0x004385AA00DE8488ULL && gPower.end601==0x80000580ULL);
        CHECK(gPower.beforeE8==0U && gPower.afterE8==0x00DE8730U && gPower.csr==PWR_WRITTEN);
        CHECK((gPower.csrStageValid & (PWR_STAGE_END_SEEN | PWR_STAGE_END_CSR))==(PWR_STAGE_END_SEEN | PWR_STAGE_END_CSR));
        CHECK((gPower.powerMismatch & (PWR_MIS_END_610_DRIFT | PWR_MIS_END_CSR_DRIFT | PWR_MIS_END_CSR_MSR))==
              (PWR_MIS_END_610_DRIFT | PWR_MIS_END_CSR_DRIFT | PWR_MIS_END_CSR_MSR));
        /* Mutate again before ReadyToBoot */
        bank[0x610]=0x004385AA00148488ULL;
        csrReg[0]=0x00148488U;
        cb(0,ctx);
        CHECK(gPower.readyE8==0x00148488U && gPower.readyEc==0x000087D0U);
        CHECK(gPower.ready610==0x004385AA00148488ULL);
        CHECK((gPower.csrStageValid & PWR_STAGE_READY_CSR)!=0U);
        CHECK((gPower.powerMismatch & (PWR_MIS_READY_610_DRIFT | PWR_MIS_READY_CSR_DRIFT | PWR_MIS_READY_CSR_MSR))==
              (PWR_MIS_READY_610_DRIFT | PWR_MIS_READY_CSR_DRIFT | PWR_MIS_READY_CSR_MSR));
        CHECK(pwrCount==3);
    }
    /* 16-bit Tau read width in DXE (0x0100: low byte 0, high byte 1 -> max 56s = 0x6F) */
    {
        u32 j;
        for(j=0;j<sizeof(gPerf);j++) ((volatile u8*)&gPerf)[j]=0;
        bank[0x194]=0; bank[0x1AD]=0x2626; bank[0x1AF]=0;
        bank[0x606]=0xA0E03ULL; bank[0x614]=0x002F091002280488ULL;
        bank[0x610]=0x004385AA00148488ULL;
        csrReg[0]=0; csrReg[1]=0; csrDrop=0; gDiag=0;
        mockPl1En=1; mockPl1Val=230; mockPl2En=1; mockPl2Val=250; mockPl1Tau=0x0100U;
        EfiDriverEntry(0,&st);
        CHECK((gDiag & DIAG_TAU610)!=0U);
        CHECK(((bank[0x610] >> 17) & 0x7FU)==0x6FU);
        CHECK(((csrReg[0] >> 17) & 0x7FU)==0x6FU);
        CHECK(gPower.requestedTauRaw==0x6FU);
        mockPl1En=mockPl1Val=mockPl2En=mockPl2Val=mockPl1Tau=0;
    }
    failReady=1; gPerf.flags=1; callbacks=0;
    FinishPerf(&st,0);
    CHECK(gPerf.flags==65 && gPerf.stage==1 && !callbacks);
    csrWrites=0;
    CHECK(!ApplyCsrRapl(&bs,0,0,0,&gDiag) && !csrWrites && gPower.csr==PWR_NONE && gPower.csrValid);
    bs.LocateProtocol=0;
    CHECK(!ApplyCsrRapl(&bs,1,2,0,&gDiag) && !csrWrites && gPower.csr==PWR_UNAVAILABLE && !gPower.csrValid);
    /* Adaptive Extra Turbo Voltage (<500 mV) regression check */
    ocDom[0] = (1U << 20) | (0x555U << 8) | 0x2DU;
    ocWrote[0] = 0U;
    CHECK(ApplyXeDomain(DOMAIN_IA, 45U, 0U, 100U, 0U, 0U) == 1);
    CHECK(ocWrote[0] == 1U && (ocDom[0] & (1U << 20)) == 0U && ((ocDom[0] >> 8) & 0xFFFU) == ((100U << 10) / 1000U));
    ocWrote[0] = 0U;
    CHECK(ApplyXeDomain(DOMAIN_IA, 45U, 0U, 0U, 0U, 0U) == 1);
    CHECK(ocWrote[0] == 1U && (ocDom[0] & 0x1FFF00U) == 0U);
    /* SVID CC=0x07 auto warm-reset & single-shot anti-loop guard tests */
    {
        u32 sc, j;
        for (sc = 0; sc < 9U; sc++) {
            for (j = 0; j < sizeof(gPerf); j++) ((volatile u8*)&gPerf)[j] = 0;
            for (j = 0; j < 0x800; j++) ((volatile u64*)bank)[j] = 0;
            bank[0x194] = 0; bank[0x1AD] = 0x2626; bank[0x1AF] = 0;
            bank[0x606] = 0xA0E03ULL; bank[0x614] = 0x002F091002280488ULL;
            bank[0x610] = 0x004385AA00148488ULL;
            csrReg[0] = csrReg[1] = 0; csrDrop = 0; csrWrites = 0;
            gDiag = 0; gPendingSvidReset = 0;
            failReady = 0; failEnd = 0; locked = 0; off = 0; mode = 0;
            fakeCpu = 0x306F2; revision = 0; endCb = cb = 0;
            bs.LocateProtocol = locate; bs.CreateEventEx = event;
            mockSvidSup = 0; mockSvidMv = 0;
            svidCmd12Resp = 0; svidCmd13Count = 0;
            svidCmd13Resp[0] = svidCmd13Resp[1] = svidCmd13Resp[2] = svidCmd13Resp[3] = 0x07U;
            svidRstVal = 0; svidRstPresent = 0; svidRstSetFail = 0; svidRstVerifyBad = 0;
            svidRstSetCount = 0; svidRstLastVal = 0;
            resetArchReady = 1; resetCalls = 0; lastResetType = 99;
            if (sc == 1) {
                /* 2nd boot after warm reset: guard==1, CC=0x00 succeeds */
                svidRstVal = 1; svidRstPresent = 1;
                svidCmd13Resp[0] = 0x00U;
            } else if (sc == 2) {
                /* Worst-case anti-loop: guard==1 and CC=0x07 still returned */
                svidRstVal = 1; svidRstPresent = 1;
            } else if (sc == 3) {
                /* NVRAM write fails -> refuse to reset */
                svidRstSetFail = 1;
            } else if (sc == 4) {
                /* NVRAM readback mismatch -> refuse to reset */
                svidRstVerifyBad = 1;
            } else if (sc == 5) {
                /* ResetArch not ready at entry -> defer to EndOfDxe */
                resetArchReady = 0;
            } else if (sc == 6) {
                /* Non-0x07 error (0x05) retries 3x, never resets */
                svidCmd13Resp[0] = svidCmd13Resp[1] = svidCmd13Resp[2] = 0x05U;
            } else if (sc == 7) {
                /* SVID enabled with stale guard==1 -> clears guard, never resets */
                mockSvidSup = 1; mockSvidMv = 0;
                svidRstVal = 1; svidRstPresent = 1;
            } else if (sc == 8) {
                /* Deferred reset still registers EndOfDxe even when ReadyToBoot registration fails */
                resetArchReady = 0;
                failReady = 1;
            }
            EfiDriverEntry(0, &st);
            if (sc == 0) {
                CHECK(svidCmd13Count == 1U && resetCalls == 1U && lastResetType == EFI_RESET_WARM);
                CHECK(svidRstSetCount == 1U && svidRstLastVal == 1U && svidRstVal == 1U);
                CHECK((bank[0x194] & SM_OC_LOCK) == 0ULL);
            } else if (sc == 1) {
                CHECK(svidCmd13Count == 1U && resetCalls == 0U);
                CHECK(svidRstSetCount == 1U && svidRstLastVal == 0U && svidRstVal == 0U);
                CHECK((gDiag & (DIAG_SVID_DIS | DIAG_SVID_RST)) == (DIAG_SVID_DIS | DIAG_SVID_RST));
                CHECK((bank[0x194] & SM_OC_LOCK) != 0ULL);
            } else if (sc == 2) {
                CHECK(svidCmd13Count == 1U && resetCalls == 0U);
                CHECK(svidRstSetCount == 1U && svidRstLastVal == 0U && svidRstVal == 0U);
                CHECK((gDiag & DIAG_SVID_RST) != 0U && (gDiag & DIAG_SVID_DIS) == 0U);
            } else if (sc == 3 || sc == 4) {
                CHECK(svidCmd13Count == 1U && resetCalls == 0U && svidRstSetCount == 1U);
                CHECK((gDiag & DIAG_SVID_DIS) == 0U);
            } else if (sc == 5) {
                CHECK(svidCmd13Count == 1U && resetCalls == 0U && gPendingSvidReset == 1);
                CHECK((bank[0x194] & SM_OC_LOCK) == 0ULL && (gDiag & DIAG_OCLOCK) == 0U);
                resetArchReady = 1;
                endCb(0, endCtx);
                CHECK(resetCalls == 1U && lastResetType == EFI_RESET_WARM && svidRstVal == 1U);
            } else if (sc == 6) {
                CHECK(svidCmd13Count == 3U && resetCalls == 0U && svidRstSetCount == 0U);
            } else if (sc == 7) {
                CHECK(svidCmd13Count == 0U && resetCalls == 0U);
                CHECK(svidRstSetCount == 1U && svidRstLastVal == 0U && svidRstVal == 0U);
                CHECK((gDiag & DIAG_SVID_RST) != 0U);
            } else if (sc == 8) {
                CHECK(svidCmd13Count == 1U && resetCalls == 0U && gPendingSvidReset == 1);
                CHECK((bank[0x194] & SM_OC_LOCK) == 0ULL && (gDiag & DIAG_OCLOCK) == 0U);
                CHECK(endCb != 0 && (gPerf.flags & 64U) != 0U);
                resetArchReady = 1;
                endCb(0, endCtx);
                CHECK(resetCalls == 1U && lastResetType == EFI_RESET_WARM && svidRstVal == 1U);
            }
        }
        /* Restore default SVID enabled, and verify E5 v4 / ucode!=0 never reset */
        mockSvidSup = 1; mockSvidMv = 0; resetArchReady = 1;
        for (sc = 0; sc < 2U; sc++) {
            for (j = 0; j < sizeof(gPerf); j++) ((volatile u8*)&gPerf)[j] = 0;
            for (j = 0; j < 0x800; j++) ((volatile u64*)bank)[j] = 0;
            mockSvidSup = 0; svidCmd13Count = 0; resetCalls = 0; svidRstSetCount = 0;
            svidRstVal = 0; svidRstPresent = 0; svidRstSetFail = 0; svidRstVerifyBad = 0;
            svidCmd13Resp[0] = 0x07U;
            fakeCpu = (sc == 0) ? 0x406F1U : 0x306F2U;
            revision = (sc == 0) ? 0U : 0x44U;
            EfiDriverEntry(0, &st);
            CHECK(resetCalls == 0U && svidRstSetCount == 0U);
        }
        mockSvidSup = 1; fakeCpu = 0x306F2U; revision = 0U;
    }
    return 0;
}
"""


MOCK = r"""
#define __readmsr mockRead
#define __writemsr mockWrite
#define __cpuid mockCpu
#define __indword mockIn
#define __outdword mockOut
#ifdef S3_TEST
#include "A134S3Pei.c"
#elif defined(MP_TEST)
#include "X99MpAll.c"
#else
#include "A134C001.c"
#endif
#define CHECK(x) do { if(!(x)) return __LINE__; } while(0)
static u64 bank[0x800];
static u32 cpu=0x306F2, rev, writes, curWrites, domainValue, domainWrites;
static u32 pciAddr, pciE8, pciEc, pciE8Writes, pciEcWrites;
static u8 setup[0x2000];
void mockCpu(int r[4],int leaf) { r[0]=cpu; }
unsigned long mockIn(unsigned short p) {
    u32 bus, dev, fun, reg;
    if (p != 0xCFCU) return 0;
    bus = (pciAddr >> 16) & 0xFFU;
    dev = (pciAddr >> 11) & 0x1FU;
    fun = (pciAddr >> 8) & 7U;
    reg = pciAddr & 0xFCU;
    if (bus == 0xFFU && dev == 30U && fun == 0U) {
        if (reg == 0x00U) return 0x00008086U;
        if (reg == 0x08U) return 0x08800000U;
        if (reg == 0xE8U) return pciE8;
        if (reg == 0xECU) return pciEc;
    }
    return 0xFFFFFFFFU;
}
void mockOut(unsigned short p,unsigned long v) {
    u32 bus, dev, fun, reg;
    if (p == 0xCF8U) { pciAddr = v; return; }
    if (p != 0xCFCU) return;
    bus = (pciAddr >> 16) & 0xFFU;
    dev = (pciAddr >> 11) & 0x1FU;
    fun = (pciAddr >> 8) & 7U;
    reg = pciAddr & 0xFCU;
    if (bus == 0xFFU && dev == 30U && fun == 0U) {
        if (reg == 0xE8U) { pciE8 = v; pciE8Writes++; }
        if (reg == 0xECU) { pciEc = v; pciEcWrites++; }
    }
}
u64 mockRead(unsigned long i) { return i==0x8B ? ((u64)rev<<32) : bank[i]; }
void mockWrite(unsigned long i,u64 v) {
    if(i==0x8B) return;
    ++writes;
    if (i==0x601) curWrites++;
    if (i==0x150) {
        if (((v>>32)&255)==0x11) {domainValue=(u32)v; domainWrites++;}
        bank[i]=domainValue;
    } else bank[i]=v;
}
"""

XE = r"""
#ifdef SNOWMOD_DYNAMIC_CFG
static u32 dynGetVarCalls;
#ifdef S3_TEST
static efi_status_t EFIAPI dynPeiGetVar(const pei_read_only_var2_ppi_t *t,const u16 *n,const efi_guid_t *g,u32 *a,u32 *sz,void *d) {
    (void)t; (void)n; (void)g; (void)a; (void)sz; (void)d;
    dynGetVarCalls++;
    return 1U;
}
static efi_status_t EFIAPI dynPeiLocate(const pei_services_t **ps,const efi_guid_t *g,u32 idx,void **desc,void **ppi) {
    static pei_read_only_var2_ppi_t v2 = { dynPeiGetVar, 0 };
    (void)ps; (void)g; (void)idx; (void)desc;
    *ppi = &v2;
    return EFI_SUCCESS;
}
static efi_status_t EFIAPI dynPeiMode(const pei_services_t **ps,u32 *bm) {
    (void)ps; *bm = BOOT_ON_S3_RESUME; return EFI_SUCCESS;
}
#else
static efi_status_t EFIAPI dynDxeGetVar(u16 *n,const efi_guid_t *g,u32 *a,uptr *sz,void *d) {
    (void)n; (void)g; (void)a; (void)sz; (void)d;
    dynGetVarCalls++;
    return 1ULL;
}
static efi_status_t EFIAPI dynDxeSetVar(u16 *n,const efi_guid_t *g,u32 a,uptr sz,const void *d) {
    (void)n; (void)g; (void)a; (void)sz; (void)d;
    return EFI_SUCCESS;
}
#endif
#endif
int mainCRTStartup(void) {
    u32 base=OFF_SVID_SUPPORT+57, sup=OFF_PL2_VAL+31, i, j;
    u32 w[6]={0}, max, at;
    u32 requests[]={0,1080,2040,2048,2048,2048,2048};
    u32 vals[]={7,8,80,81};
    u32 counts[]={0,1,8,9,16,17,18,19};
    setup[sup]=1;
    bank[0x1AD]=0x242526;
    bank[0x1AF]=0xABCDEF1234562626ULL;
    CHECK(!ApplyXeTurbo(setup,INTEL_SETUP_SIZE,3) && !writes);
    setup[base+2]=36; setup[base+4]=34;
    CHECK(!ReadXeMaxRatio(setup,INTEL_SETUP_SIZE,3));
    CHECK(!ApplyXeTurbo(setup,INTEL_SETUP_SIZE,1));
    CHECK(!ApplyXeTurbo(setup,base+35,3));
    CHECK(!SmXeFields(setup,INTEL_SETUP_SIZE,0xFFFF,OFF_SVID_SUPPORT,3,&at,&max));
    CHECK(!SmXePack(setup,INTEL_SETUP_SIZE,OFF_PL2_VAL,0xFFFF,3,w));
    setup[sup]=0;
    CHECK(!ApplyXeTurbo(setup,INTEL_SETUP_SIZE,3));
    setup[sup]=1; bank[0x1AD]=0;
    CHECK(!ApplyXeTurbo(setup,INTEL_SETUP_SIZE,3) && !writes);
    bank[0x1AD]=0x242526;
    CHECK(ApplyXeTurbo(setup,INTEL_SETUP_SIZE,3));
    CHECK(bank[0x1AD]==0x222426 && bank[0x1AF]==0x2BCDEF1234562626ULL);
    setup[base]=38; setup[base+2]=0; setup[base+4]=35;
    bank[0x1AD]=0x242526;
    CHECK(ApplyXeTurbo(setup,INTEL_SETUP_SIZE,3) && bank[0x1AD]==0x232526);
    for(i=0;i<4;i++){
        setup[base]=(u8)vals[i]; setup[base+2]=0;
        CHECK(ApplyXeTurbo(setup,INTEL_SETUP_SIZE,3)==(i==1||i==2));
        setup[base]=38; setup[base+2]=(u8)vals[i];
        CHECK(ApplyXeTurbo(setup,INTEL_SETUP_SIZE,3)==(i==1||i==2));
    }
    for(i=0;i<8;i++){
        u32 n=counts[i];
        for(j=0;j<18;j++) setup[base+2*j]=(u8)(50-j);
        bank[0x1AD]=bank[0x1AE]=0; bank[0x1AF]=0xABCDEF1234560000ULL;
        CHECK(ApplyXeTurbo(setup,INTEL_SETUP_SIZE,n)==(n>0 && n<=18));
        if(n>0 && n<=18) {
            for(j=0;j<18;j++)
                CHECK(((u8*)&bank[0x1AD])[j]==(j<n?50-j:0));
            CHECK((bank[0x1AF]&~SM_AF_RATIOS)==0x2BCDEF1234560000ULL);
        }
    }
    domainValue=0xA5A00026U;
    ApplyXeDomain(0,46,2,900,50,1);
    CHECK(!domainWrites && domainValue==0xA5A00026U);
    ApplyXeDomain(0,46,0,0,1001,1);
    CHECK(domainValue==0xA5A0002EU);
    ApplyXeDomain(0,38,0,0,0,0);
    CHECK(domainValue==0xA5A00026U);
    ApplyXeDomain(0,0,1,1000,1000,1);
    CHECK((domainValue & 0x1FFFFFU)==0x140026U && (domainValue>>21)==1025);
    for(i=0;i<7;i++) {
        u32 raw=requests[i];
        setup[OFF_PP0_CUR_LIM]=(u8)raw;
        setup[OFF_PP0_CUR_LIM+1]=(u8)(raw>>8);
        setup[OFF_PP0_CUR_EN]=i==4?0:i==5?2:1;
        curWrites=0; bank[0x601]=i==6?0x80000005U:5;
        CHECK(!SmRequestedCurrent(setup,INTEL_SETUP_SIZE,0xFFFF,OFF_PP0_CUR_LIM));
        CHECK(!SmRequestedCurrent(setup,INTEL_SETUP_SIZE,OFF_PP0_CUR_EN,0xFFFF));
#ifdef S3_TEST
        ApplyCurrentLimit(setup);
#else
        ApplyCurrentLimit(setup,&j);
#endif
        CHECK(curWrites==(i>=1 && i<=3));
        CHECK(bank[0x601]==(i==6?0x80000005U:!curWrites?5:i==1?1080:2040));
    }
#ifdef S3_TEST
    /* S3 16-bit Tau read width & CSR write boundaries (E8==0, non-zero, EC lock, 0xFFFFFFFF) */
    bank[0x300]=0xFF00ULL;
    bank[0x606]=0xA0E03ULL;
    bank[0x614]=0x002F091002280488ULL;
    bank[0x610]=0x004385AA00148488ULL;
    setup[OFF_PL1_EN]=1; setup[OFF_PL1_VAL]=230; setup[OFF_PL1_VAL+1]=0;
    setup[OFF_PL2_EN]=1; setup[OFF_PL2_VAL]=250; setup[OFF_PL2_VAL+1]=0;
    setup[OFF_PL1_TIME_WIN]=0x00U; setup[OFF_PL1_TIME_WIN+1]=0x01U; /* 0x0100 -> 56s (0x6F) */
    pciE8=0U; pciEc=0U; pciE8Writes=pciEcWrites=0U;
    ApplyPowerAndCsr(setup);
    CHECK(((bank[0x610] >> 17) & 0x7FU)==0x6FU);
    CHECK(pciE8Writes==1U && pciEcWrites==1U);
    CHECK(pciE8==0x00DE8730U && pciEc==0x000087D0U);

    setup[OFF_PL1_TIME_WIN]=56U; setup[OFF_PL1_TIME_WIN+1]=0U;
    pciE8=0x00148488U; pciEc=0x000085AAU; pciE8Writes=pciEcWrites=0U;
    ApplyPowerAndCsr(setup);
    CHECK(pciE8Writes==1U && pciEcWrites==1U);
    CHECK(pciE8==0x00DE8730U && pciEc==0x000087D0U);

    pciE8=0U; pciEc=0x80000000U; pciE8Writes=pciEcWrites=0U;
    ApplyPowerAndCsr(setup);
    CHECK(pciE8Writes==0U && pciEcWrites==0U);

    pciE8=0xFFFFFFFFU; pciEc=0U; pciE8Writes=pciEcWrites=0U;
    ApplyPowerAndCsr(setup);
    CHECK(pciE8Writes==0U && pciEcWrites==0U);
#endif
#ifdef SNOWMOD_DYNAMIC_CFG
    /* Reject off_pl1_time_win == intel_setup_size - 1 (cannot hold 16-bit Tau) before GetVariable */
    {
        u16 savedTau = gSnowCfg.off_pl1_time_win;
        dynGetVarCalls = 0U;
        ((volatile snowmod_cfg_t *)&gSnowCfg)->off_pl1_time_win = (u16)(gSnowCfg.intel_setup_size - 1U);
#ifdef S3_TEST
        {
            pei_services_t ps = { {0}, 0, 0, dynPeiLocate, 0, dynPeiMode };
            const pei_services_t *psp = &ps;
            CHECK(PeiEntry(0, &psp) == EFI_SUCCESS && dynGetVarCalls == 0U);
        }
#else
        {
            runtime_services_t drt = { {0}, 0, 0, 0, 0, 0, 0, dynDxeGetVar, 0, dynDxeSetVar };
            system_table_t dst = { {0}, 0, 0, 0, 0, 0, 0, 0, 0, &drt, 0 };
            gDiag = 0U;
            CHECK(EfiDriverEntry(0, &dst) == EFI_SUCCESS && gDiag == 0x80000000U && dynGetVarCalls == 0U);
        }
#endif
        ((volatile snowmod_cfg_t *)&gSnowCfg)->off_pl1_time_win = savedTau;
    }
#endif
    return 0;
}
"""

MP = r"""
static sm_perf_t snap;
static runtime_services_t rt;
static boot_services_t bs;
static u32 enabled=1,pp,attr=6;
static mp_services_t mp;
static system_table_t sys;
static u32 syncCalls, probes, published, oldLogs, csrCount, apLocked, uvMv;
static u32 csrRead(u8 socket,u8 box,u32 off) { return 0; }
static void csrWrite(u8 socket,u8 box,u32 off,u32 value) { csrCount+=socket==1?1:100; }
static EFI_CPU_CSR_ACCESS_PROTOCOL csr={0,csrRead,csrWrite};
static u64 locate(const efi_guid_t *guid,void *reg,void **v) {
    *v=guid==&gCpuCsrGuid?(void*)&csr:(void*)&mp; return 0;
}
static u64 count(void *obj,uptr *n,uptr *en) { *n=*en=3; return 0; }
static u64 who(void *obj,uptr *id) { *id=0; return 0; }
static u64 info(void *obj,uptr i,efi_processor_info_t *data) {
    data->Location.Package=i!=0; data->StatusFlag=PROCESSOR_ENABLED_BIT; return 0;
}
static u64 start(void *obj,void *fn,uptr i,void *event,uptr timeout,void *arg,u8 *done) {
    if(fn==ApplyMsrOnAp) {
        syncCalls++;
        bank[0x194]=apLocked?SM_OC_LOCK:0;
        bank[0x1AF]=0;
        ApplyMsrOnAp(arg);
    } else {
        probes++;
        bank[0x1AF]&=~SM_AF_CTRL;
        ProbeMsrOnAp(arg);
    }
    return 0;
}
static u64 set(u16 *name,const efi_guid_t *id,u32 a,uptr n,const void *data) {
    if(a==6 && n==56 && name[2]=='M') published++;
    if(a==7 && n==120) oldLogs++;
    return 0;
}
static u64 get(u16 *name,const efi_guid_t *id,u32 *a,uptr *n,void *dst) {
    u32 i;
    if (name[0]=='I') {
        setup[OFF_OC_FEATURE]=(u8)enabled;
        setup[OFF_PP0_CUR_EN]=(u8)pp;
        setup[OFF_PP0_CUR_LIM+1]=8;
        setup[OFF_CORE_VOLT_MV]=(u8)uvMv;
        setup[OFF_CORE_VOLT_NEG]=uvMv?1:0;
        setup[OFF_CLR_VOLT_MV]=(u8)(uvMv?30:0);
        setup[OFF_CLR_VOLT_NEG]=uvMv?1:0;
        setup[OFF_SA_VOLT_MV]=(u8)(uvMv?20:0);
        setup[OFF_SA_VOLT_NEG]=uvMv?1:0;
        return 0;
    }
    *a=attr;
    for(i=0;i<sizeof(snap);i++) ((volatile u8*)dst)[i]=((volatile u8*)&snap)[i];
    return 0;
}
static u64 alloc(u32 type,uptr size,void **p) { *p=setup; return 0; }
static u64 release(void *p) { return 0; }
int mainCRTStartup(void) {
    u32 i;
    msr_payload_t *p=&gPayload;
    rt.GetVariable=get; bs.AllocatePool=alloc; bs.FreePool=release;
    snap.magic=0x31504653; snap.version=1; snap.cpu=cpu; snap.stage=1; snap.flags=1;
    snap.target.ad=snap.after.ad=0x2626262626262626ULL;
    snap.target.ae=snap.after.ae=snap.target.ad;
    snap.after.af=0x2626;
    CHECK(sizeof(mp_snap_t)==56);
    for(i=0;i<13;i++) {
        enabled=i!=10; pp=i==2||i==3?1:i==9?2:0;
        CHECK(ReadSetupOffsets(&rt,&bs,&p->CoreOffsetEncoded,&p->ClrOffsetEncoded,&p->SaOffsetEncoded,&p->Msr601)==enabled);
        if(!enabled) continue;
        cpu=0x306F2; rev=0; attr=i==11?7:6;
        snap.flags=i==12?0:1;
        bank[0x35]=18<<16;
        bank[0x194]=snap.before.lock=i==1?7<<17:0;
        bank[0x1AD]=bank[0x1AE]=snap.target.ad;
        bank[0x1AF]=0x2626; snap.target.af=i==1?0x2626:SM_AF_CTRL|0x2626;
        CHECK(SnapshotPackageMsrsFromBsp(p,&rt)==(i>=11?MP_REQUEST:MP_OK));
        if(i>=11) continue;
        bank[0x1AF]=0xFEDCBA9876540000ULL;
        bank[0x601]=i==3?0x80000005:5;
        if(i==4) bank[0x194]=SM_OC_LOCK;
        if(i==5) cpu=0x406F1;
        if(i==6) rev=1;
        if(i==7) bank[0x194]=7<<17;
        if(i==8) bank[0x35]=16<<16;
        writes=curWrites=0;
        ApplyMsrOnAp(p);
        if(i>=4 && i<=8) {
            CHECK(!writes && p->Reason==(i==4?MP_LOCKED:i==5?MP_CPU:i==6?MP_UCODE:i==7?MP_BINS:MP_CORES));
        } else {
            CHECK(p->Reason==MP_OK && p->Ap1AeAfter==snap.target.ae);
            CHECK(p->Ap1AfAfter==(i==1?0x7EDCBA9876542626ULL:0xFEDCBA9876542626ULL));
            CHECK(curWrites==(i==2) && (i!=2 || bank[0x601]==2040));
            CHECK(p->CurrentState==(i==3?1:i==2?2:0));
        }
    }
    /* 先于 DXE 启动时无有效请求，之后只同步一次，同包第二线程不重复写。 */
    sys.BootServices=&bs; sys.RuntimeServices=&rt;
    bs.LocateProtocol=locate; rt.SetVariable=set;
    mp.WhoAmI=who; mp.GetNumberOfProcessors=count; mp.GetProcessorInfo=info; mp.StartupThisAP=start;
    bank[0x610]=0x0043865800DE8570ULL;
    writes=0;
    CHECK(RunSync(&sys,1) && gMpSnap.reason==MP_REQUEST && !syncCalls && !writes && !csrCount);
    snap.flags=1;
    OnReadyToBoot(0,&sys);
    CHECK(syncCalls==1 && probes==1 && gMpSnap.valid==3 && gMpSnap.reason==MP_OK);
    CHECK(gMpSnap.af==(SM_AF_CTRL|0x2626) && gMpSnap.readyAf==0x2626 && gMpSnap.readyAe==snap.target.ae);
    CHECK(csrCount==2 && published==3 && oldLogs==3);
    i=writes;
    OnReadyToBoot(0,&sys);
    CHECK(syncCalls==1 && probes==2 && writes==i && csrCount==2);
    gSyncState[1]=0; apLocked=1;
    CHECK(RunSync(&sys,1) && gMpSnap.reason==MP_LOCKED && writes==i && csrCount==2);
    /* 双路有微码 / Broadwell-EP 仅降压与 PP0 同步回归 */
    apLocked=0; enabled=1; pp=0; uvMv=50; attr=6; snap.flags=1;
    bank[0x610]=0x0043865800DE8570ULL; bank[0x620]=0x0C1EULL;
    bank[0x1AD]=0x1A1B1C1DULL; bank[0x1AE]=0x11121314ULL; bank[0x1AF]=0x1C1CULL;
    for(i=0;i<3;i++) {
        cpu=i==1?0x406F1:0x306F2; rev=i==1?0:42;
        apLocked=i==2; gSyncState[1]=0; csrCount=0; domainWrites=0; writes=0; syncCalls=0;
        bank[0x194]=apLocked?SM_OC_LOCK:0;
        CHECK(RunSync(&sys,1) && syncCalls==1 && !csrCount);
        CHECK(gMpSnap.reason==(apLocked?MP_LOCKED:MP_BSP));
        CHECK(domainWrites==(apLocked?0:3));
        CHECK(bank[0x1AD]==0x1A1B1C1DULL && bank[0x1AE]==0x11121314ULL && bank[0x1AF]==0 &&
              bank[0x610]==0x0043865800DE8570ULL && bank[0x620]==0x0C1EULL);
        CHECK(writes==(apLocked?0:6));
    }
    /* phase != 3 且 MP_REQUEST 即使有降压也延迟到 ReadyToBoot；phase == 3 则降压回退 */
    cpu=0x306F2; rev=0; apLocked=0; snap.flags=0; gSyncState[1]=0;
    csrCount=0; domainWrites=0; writes=0; syncCalls=0;
    bank[0x194]=0;
    CHECK(RunSync(&sys,1) && gMpSnap.reason==MP_REQUEST && !syncCalls && !domainWrites && !csrCount && !gSyncState[1]);
    OnReadyToBoot(0,&sys);
    CHECK(syncCalls==1 && gMpSnap.reason==MP_REQUEST && domainWrites==3 && !csrCount &&
          bank[0x1AD]==0x1A1B1C1DULL && bank[0x610]==0x0043865800DE8570ULL && bank[0x620]==0x0C1EULL);
    return 0;
}
"""


def run_mock(tmp, name, source, ia32=False):
    tool = u.find_msvc_x86_tool if ia32 else cr.find_msvc_tool
    (tmp/f"{name}.c").write_text(source,encoding="utf8")
    subprocess.run([tool("cl.exe"),"/nologo","/TC","/c","/GS-","/Gs999999","/utf-8",
                    "/Zl","/O1",f"/I{cr.TEMPLATE_C.parent}",f"{name}.c"],cwd=tmp,check=True)
    link_args = [tool("link.exe"),"/nologo","/nodefaultlib","/opt:ref",
                 "/entry:mainCRTStartup","/subsystem:console",f"{name}.obj"]
    if name in ("dyn64", "dyn32"):
        link_args.append("/SECTION:.rdata,RWE")
    subprocess.run(link_args,cwd=tmp,check=True)
    status=subprocess.run([str(tmp/f"{name}.exe")],cwd=tmp)
    if status.returncode:
        raise AssertionError(f"{name}.c:{status.returncode} mock failed")


def main():
    offsets = {0x17EC:(0x13FC,0x16E7), 0x17CB:(0x13DB,0x16C6),
               0x17CA:(0x13DB,0x16C6), 0x17C5:(0x13D6,0x16C1), 0x17A4:(0x13B5,0x16A0)}
    assert offsets.keys()==cr.INTEL_SETUP_PROFILES.keys()
    with tempfile.TemporaryDirectory() as work:
        tmp = pathlib.Path(work)
        for size, profile in cr.INTEL_SETUP_PROFILES.items():
            assert (profile["OFF_PL2_VAL"]+31,profile["OFF_SVID_SUPPORT"]+57)==offsets[size]
            assert offsets[size][1]+36<=size
            dxe=cr.compile_a134(size,"AngxuA134Dig",{},tmp)
            assert cr.ac.analyze_a134(dxe)["end_of_dxe"]
            assert not cr.ac.analyze_a134(b"SmPerfSnap")["end_of_dxe"]
            for pe in (dxe,u.compile_a134s3_base(size,{},tmp),
                       u.compile_mpall(size,"SmX10" if size==0x17CA else "Test",{},tmp)):
                if not cr.ac.pe_checksum_valid(pe)[0]:
                    raise ValueError("checksum")
            print(hex(size), "DXE, S3, MpAll PE and XE offsets PASS",flush=True)
        run_mock(tmp,"mock",HARNESS)
        run_mock(tmp,"xe64",MOCK+XE)
        run_mock(tmp,"xe32","#define S3_TEST\n"+MOCK+XE,True)
        run_mock(tmp,"dyn64","#define SNOWMOD_DYNAMIC_CFG\n"+MOCK+XE)
        run_mock(tmp,"dyn32","#define SNOWMOD_DYNAMIC_CFG\n#define S3_TEST\n"+MOCK+XE,True)
        run_mock(tmp,"mp","#define MP_TEST\n#define OFF_PL1_VAL 0x13D6U\n"+MOCK+MP)
        run_mock(tmp,"dynmp","#define MP_TEST\n#define SNOWMOD_DYNAMIC_CFG\n"+MOCK+MP)
        print("Mocked DXE, ReadyToBoot, power, XE x64/IA32 and MpAll PASS")


if __name__ == "__main__":
    main()
