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
static int callbacks, publications, bad, failEnd;
static void (*endCb)(void*,void*);
static runtime_services_t rt;
static boot_services_t bs;
static system_table_t st;
static void (*cb)(void*,void*);
static void *ctx;
u64 mockRead(unsigned long i) { return i==0x8B ? ((u64)revision<<32) : bank[i]; }
void mockWrite(unsigned long i,u64 v) {
    if(i!=0x8B && (locked || off)) bad=1;
    if(i==0x620 && skipRing) return;
    if(i==0x150) {
        u32 cmd = (u32)(v >> 32);
        u32 dom = (cmd >> 8) & 3U;
        if ((cmd & 0xFFU) == 0x10U) { bank[0x150] = (u64)ocDom[dom]; return; }
        if ((cmd & 0xFFU) == 0x11U) { ocDom[dom] = (u32)v; ocWrote[dom] = 1U; bank[0x150] = (u64)(u32)v; return; }
        bank[0x150] = 0ULL; return;
    }
    bank[i]=v;
}
void mockCpu(int r[4],int leaf) { r[0]=(int)fakeCpu; }
static u64 get(u16 *name,const efi_guid_t *guid,u32 *attrs,uptr *n,void *dst) {
    u8 *s=dst;
    uptr j;
    if(name[0]=='S') {
        *attrs=7; *n=1; s[0]=(u8)mode; return 0;
    }
    for(j=0;j<*n;j++) s[j]=0;
    s[OFF_OC_FEATURE]=(u8)!off; s[OFF_CLR_MIN_RATIO]=(u8)mockMin; s[OFF_CLR_MAX_RATIO]=(u8)mockMax;
    if(mockMin==11){s[OFF_PP0_CUR_EN]=1; s[OFF_PP0_CUR_LIM]=123;}
    s[OFF_SVID_SUPPORT]=1;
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
    if(n==224 && attr==6) publications++;
    return 0;
}
static u64 event(u32 t,uptr tpl,void (*fn)(void*,void*),void *c,const efi_guid_t *g,void **e) {
    if(t!=0x200 || tpl!=8) bad=1;
    if(g->a==0x02CE967AU) {
        if(failEnd) return 1;
        endCb=fn; *e=c; return 0;
    }
    if(g->a!=0x7CE88FB3U) bad=1;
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
    rt.GetVariable=get; rt.SetVariable=set;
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
        if(i==7) CHECK(!endCb && (gPerf.flags&0x600U)==0x600U);
        else if(locked || off || revision) CHECK(!endCb);
        else {
            CHECK(endCb && (gPerf.flags&0x600U)==0x200U);
            if(i==2) bank[0x1AF]&=~(1ULL<<63);
            if(i==6) bank[0x1AD]=0;
            endCb(0,ctx);
            CHECK((gPerf.flags&0x3800U)==(i==2?0x800U:i==6?0x3800U:0x1800U));
            if(i==0) bank[0x1AF]&=~(1ULL<<63);
        }
        if(i==1){bank[0x620]=0x0C1E; bank[0x1AD]=0;}
        cb(0,ctx);
        CHECK(publications==2 && gPerf.stage==2);
        if(i==0 || i==2) CHECK((gPerf.flags&16U) && !(bank[0x1AF]>>63));
        if(i==10) CHECK(gPerf.target.power==(123ULL<<32) && gPerf.target.lock==0x7B0000007BULL);
        if(i==1) { CHECK((gPerf.flags&48)==48); }
    }
    mockMin=12; mockMax=0;
    /* ocBins == 7 per-core XE Ratio Limit tests */
    fakeCpu=0x306F2; revision=0; skipRing=0; locked=0; off=0; mode=0; bs.CreateEventEx=event;
    for(i=0;i<4;i++){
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
        } else {
            CHECK(ocWrote[0]==0U);
            CHECK(bank[0x1AD]==0x0000242424252626ULL);
            CHECK((gDiag & DIAG_XE_BYPASS) != 0U && (gDiag & DIAG_TURBO) == 0U);
        }
    }
    /* Adaptive Extra Turbo Voltage (<500 mV) regression check */
    ocDom[0] = (1U << 20) | (0x555U << 8) | 0x2DU;
    ocWrote[0] = 0U;
    CHECK(ApplyXeDomain(DOMAIN_IA, 45U, 0U, 100U, 0U, 0U) == 1);
    CHECK(ocWrote[0] == 1U && (ocDom[0] & (1U << 20)) == 0U && ((ocDom[0] >> 8) & 0xFFFU) == ((100U << 10) / 1000U));
    ocWrote[0] = 0U;
    CHECK(ApplyXeDomain(DOMAIN_IA, 45U, 0U, 0U, 0U, 0U) == 1);
    CHECK(ocWrote[0] == 1U && (ocDom[0] & 0x1FFF00U) == 0U);
    return 0;
}
"""


def main():
    with tempfile.TemporaryDirectory() as work:
        tmp = pathlib.Path(work)
        for size in cr.INTEL_SETUP_PROFILES:
            for pe in (cr.compile_a134(size,"AngxuA134Dig",{},tmp),
                       u.compile_a134s3_base(size,{},tmp),u.compile_mpall(size,"Test",{},tmp)):
                if not cr.ac.pe_checksum_valid(pe)[0]:
                    raise ValueError("checksum")
            print(hex(size), "DXE, S3, MpAll PASS")
        (tmp/"mock.c").write_text(HARNESS,encoding="utf8")
        subprocess.run([cr.find_msvc_tool("cl.exe"),"/nologo","/TC","/c","/GS-","/utf-8",
                        "/Zl","/O1",f"/I{cr.TEMPLATE_C.parent}","mock.c"],cwd=work,check=True)
        subprocess.run([cr.find_msvc_tool("link.exe"),"/nologo","/nodefaultlib",
                        "/entry:mainCRTStartup","/subsystem:console","mock.obj"],cwd=work,check=True)
        subprocess.run([str(tmp/"mock.exe")],cwd=work,check=True)
        print("Mocked DXE and ReadyToBoot PASS")


if __name__ == "__main__":
    main()
