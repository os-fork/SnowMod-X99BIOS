/* SnowMod v5.6：DXE 与 IA32 S3 共用。仅依赖 u8/u32/u64，不访问硬件。 */
#ifndef SNOW_PERF_H
#define SNOW_PERF_H
#define SM_AF_MASK 0x800000000000FFFFULL
#define SM_RING_MASK 0x7F7FU
#define SM_OC_LOCK (1U << 20)
#define SM_MODE_NAME { 'S','m','P','e','r','f','M','o','d','e',0 }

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
