/* SnowMod v5.6：DXE 与 IA32 S3 共用。仅依赖 u8/u16/u32/u64，不访问硬件。 */
#ifndef SNOW_PERF_H
#define SNOW_PERF_H
#define SM_AF_MASK 0x800000000000FFFFULL
#define SM_RING_MASK 0x7F7FU
#define SM_OC_LOCK (1U << 20)
#define SM_MODE_NAME { 'S','m','P','e','r','f','M','o','d','e',0 }

/* 224 字节，只读观测 BSP。stage 1 为写后，2 为 ReadyToBoot。 */
typedef struct {
    u64 ad, ae, af, ring, power, lock;
} sm_regs_t;
typedef struct {
    u32 magic, version, cpu, ucode, mode, stage, flags, diag;
    sm_regs_t before, target, after, ready;
} sm_perf_t;
typedef char sm_size_check[sizeof(sm_perf_t) == 224 ? 1 : -1];

#define SM_AF_RATIOS 0xFFFFULL
#define SM_AF_CTRL (1ULL << 63)
#define SM_AF_CHANGED 0x4000U  /* 写后，Ready 时左移两位 */
#define SM_AF_RESERVED 0x8000U

static int SmRatio(u32 r) { return r >= 8U && r <= 80U; }

/* 显式开启才允许写。VR12.5 ICC_MAX 上限 255 A，2048 曾导致 POST 92。 */
static u32 SmRequestedCurrent(const u8 *s, u32 size, u32 en, u32 lim)
{
    u32 raw;
    if (en == 0xFFFFU || lim == 0xFFFFU || en >= size ||
        lim >= size || size - lim < 2U || s[en] != 1U) return 0;
    raw = s[lim] | ((u32)s[lim+1] << 8);
    return raw > 2040U ? 2040U : raw;
}

/* 先检查整个有效区，非法输入不产生部分写入。Auto 不充当手动 Mailbox 请求。 */
static int SmXeFields(const u8 *s, u32 size, u32 pl2, u32 svid,
                      u32 cores, u32 *base, u32 *manualMax)
{
    u32 i, any = 0;
    *manualMax = 0;
    if (!cores || cores > 18 || pl2 >= size || svid >= size ||
        pl2 == 0xFFFFU || svid == 0xFFFFU ||
        size - pl2 <= 0x1FU || size - svid < 0x39U + 36U ||
        s[pl2 + 0x1FU] != 1U) return 0;
    *base = svid + 0x39U;
    for (i=0; i<cores; ++i) {
        const u8 *p = s + *base + i*2;
        u32 raw = p[0] | ((u32)p[1] << 8);
        if (raw && !SmRatio(raw)) return 0;
        if (raw) any = 1;
    }
    if (any) *manualMax = s[*base];
    return any;
}

/* 以 6 个 DWORD 打包，IA32 不依赖 64 位变长移位运行库。 */
static int SmXePack(const u8 *s, u32 size, u32 pl2, u32 svid, u32 cores, u32 w[6])
{
    u32 base, prev, i;
    if (!SmXeFields(s,size,pl2,svid,cores,&base,&prev)) return 0;
    if (!prev) {
        prev = w[0] & 255U;
        if (!SmRatio(prev)) return 0;
    }
    for (i=0; i<cores; ++i) {
        u32 k=i/4, sh=(i%4)*8, v=s[base+2*i];
        if (!v) v=(w[k] >> sh) & 255U;
        if (v > prev) v=prev;
        if (v) prev=v;
        w[k]=(w[k] & ~(255U << sh)) | (v << sh);
    }
    w[5] &= 0x7FFFFFFFU;
    return 1;
}

#define DOMAIN_IA   0U
#define DOMAIN_CLR  2U
#define DOMAIN_SA   3U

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

/* 由两条路径共用，调用方先拒绝非法模式，避免发出 Mailbox 命令。 */
static u32 SmXeDomainLow(u32 low, u32 domain, u32 maxRatio, u8 voltMode,
                         u16 targetMv, u16 offsetMv, u8 offsetNeg)
{
    if (voltMode > 1U) return low;
    if (domain == DOMAIN_IA || domain == DOMAIN_CLR) {
        if (SmRatio(maxRatio)) {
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

    if (offsetMv && offsetMv <= 1000U && offsetNeg <= 1U)
        low = (low & 0x001FFFFFU) | EncodeSignedMv((u32)offsetMv, offsetNeg);
    return low;
}

/* bit2 明确指定 12x。未设置时沿用旧版菜单的 12=自动。 */
static u8 SmMode(u32 ok, u32 value)
{
    return (ok && value < 7U && (value & 3U) != 3U) ? (u8)value : 0U;
}

static u64 SmTurboLast(u64 old, u32 ratio, int enableOverride)
{
    return (old & ~SM_AF_MASK) | ((ratio & 255U) * 0x101U)
         | (enableOverride ? (1ULL << 63) : 0ULL);
}

/* 有微码时，仅合法的手动请求或已选模式触发 Ring 路径。 */
static int SmRingRequested(u32 lower, u32 upper, u8 mode)
{
    return mode || (upper >= 8U && upper <= 80U) ||
           (lower >= 8U && lower <= 80U && lower != 12U);
}

/* 手动下限优先。增强模式只在已有上限内提高自动下限，不推高最高倍率。 */
static u32 SmRing(u32 old, u32 lower, u32 upper, u8 mode)
{
    u32 mx = old & 127U, mn = (old >> 8) & 127U;
    u32 floor;
    if (upper >= 8U && upper <= 80U) mx = upper;
    if (mx == 0U) return old;
    if (lower >= 8U && lower <= 80U && (lower != 12U || (mode & 4U))) {
        mn = lower;
    } else if (lower == 12U || lower == 0U) {
        if (!mn && lower == 12U) mn = 12U;
        if (mode & 3U) {
            floor = ((mode & 3U) == 1U) ? ((mx * 4U + 4U) / 5U) : (mx * 9U / 10U);
            if (floor > 30U) floor = 30U;
            if (mn < floor) mn = floor;
        }
    }
    if (mn > mx) mn = mx;
    return (old & ~SM_RING_MASK) | mx | (mn << 8);
}
#endif
