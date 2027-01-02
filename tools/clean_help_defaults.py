#!/usr/bin/env python3
"""
Clean outdated "[本固件]" / "默认设为 xxx" / "甜点版默认" help & banner strings
across SnowMod-X99BIOS firmware images (both sweet-spot and *_DEF, .ROM + _8M.bin).

Why:
  Sweet-spot and *_DEF images share the same HII string packages, and users can
  also change settings. Claiming "[本固件] 默认设为 C2 / 禁用 / -30 mV" in item help
  text misleads users and goes stale across firmware revisions (e.g. v5.1 -> v5.5).
  This tool replaces those strings with neutral, accurate explanations of each
  option and its values, while preserving:
    - [Original English Name] first line
    - True functional constraints (e.g. [-] negative-only offset, reverse OC Lock,
      Above 4G CSM anti-garble warning, unconsumed knobs, dual-socket MpAll sync,
      bound Above 4G+ReBAR toggle, A134S3Pei wake support)
    - Byte-for-byte identical x-UEFI-AMI string package
    - Exact printf format specifiers (%s, %x, %04x, %d, etc.)
    - AMITSE SimSun 16px SimpleFont coverage (rebuilt only if a new glyph is missing)
    - Exact outer FFS sections (DXE_DEPEX, LZMA ProcessingRequired, nested FV)
    - PE DataDir[2].Size and PE CheckSum
    - Exact board.json layout (including non-standard 14 MB BIOS offset on ASRock)

Usage:
    python tools/clean_help_defaults.py --dry-run --board Huananzhi-X99-TF-V3.0
    python tools/clean_help_defaults.py --apply   --board Huananzhi-X99-TF-V3.0
    python tools/clean_help_defaults.py --dry-run
    python tools/clean_help_defaults.py --apply
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import struct
import sys
import uuid

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

# Reuse battle-tested FFS/FV/LZMA/PE/HII helpers from tools/x99bios.py
import audit_convergence as ac  # noqa: E402
import x99_bios_localize as xbl  # noqa: E402
import x99bios as xb  # noqa: E402

GUID_AMITSE = xbl.GUID_AMITSE.upper()
GUID_SETUP = xbl.GUID_SETUP.upper()
GUID_PLATFORM = xbl.GUID_PLATFORM.upper()
GUID_A134S3 = "A134C001-0002-4C34-9A00-000000000001"
TARGET_GUIDS = {GUID_AMITSE, GUID_SETUP, GUID_PLATFORM}

FMT_RE = re.compile(r"%(?:[-+0 #]*\d*(?:\.\d+)?[hlL]?[diuxXcsa%]|%s)")

# Explicit SnowMod firmware tags / default claims / sweet-spot claims we MUST eliminate.
OUTDATED_RE = re.compile(
    r"本固件|默认仅|默认设为|默认已|甜点版默认|甜点默认|"
    r"甜点版已|甜点版保持|甜点版封装|甜点版 PL1|甜点配置|默认放宽|默认不降压|"
    r"原版默认关闭|出厂默认已设为|出厂默认已改为|默认 Disabled|默认 Enabled|"
    r"默认 Auto|默认 Disable|默认 Enable|默认 C2|默认 C0/C1|默认 1 秒|默认 56|"
    r"默认 Tau|默认使用 12x|默认使用 30x|默认 12x|默认动态节能|默认不生效|"
    r"默认 S3|默认关闭 S3|默认已关闭|默认已开启|默认已启用|默认已禁用|"
    r"默认开启（主板原生|默认启用，清 CMOS|默认启用，|默认开启|"
    r"默认保持 Disabled|默认保持|默认 0 不生效|甜点版|"
    r"5-110 mV 负压（5 mV 步进）|仅 \[-\] 负压 5-110 mV 生效|支持 5-110 mV 负压（\[\+\] 跳过）|"
    r"范围 -500 至 \+500 mV|范围 -1000 至 \+1000 mV|"
    r"A134C001 仅执行 \[-\] 负压|支持 5-1000 mV 负压（建议 5-110 mV 起调），\[\+\] 跳过|"
    r"仅 \[-\] 负压生效，支持 5-1000 mV|配合偏移符号 \[-\] 生效，支持 5-1000 mV 负压（建议 5-110 mV 起调）|"
    r"A134C001 不消费额外睿频电压|A134C001 不消费固定电压模式|"
    r"A134C001 仅读取电压偏移与偏移符号，不消费此项设置|"
    r"A134C001 仅消费电压偏移与偏移符号，此项不生效|"
    r"A134C001 不消费固定电压|A134C001 不读取固定电压|"
    r"0 = 自动（通常为 12x 动态节能）|0x0C 为 Auto 默认值|"
    r"向操作系统报告 CPU C3 \(ACPI C2\) 状态。建议保持禁用|"
    r"Pkg C0/C1 \| PL1 Auto 1\.2x/1\.4x TDP \| Tau 56s|"
    r"Core -30mV / CLR -20mV / SA 0mV"
)

# Strings that are pure upstream hardware defaults (identical in stock BIOS, not
# sweet-spot vs _DEF claims) and should be left untouched.
UPSTREAM_SKIP_HEADERS = {
    "CAP ERR FLOW feature Control",
    "CECC WA Control",
    "Platform type input for SPD page selection.",
    "SRAT Memory Hot Plug",
    "WR CRC feature Control",
    "ARI Forwarding",
    "Azalia",
    "Bootup NumLock State",
    "Dark Mode",
    "ERP Mode",
    "Hyper-Threading",
    "Intel(R) Virtualization Technology",
    "Legacy USB Support",
    "Speaker Beep",
}

UPSTREAM_EXACT_SKIP = {
    "此开关控制 CAP ERR FLOW 功能。默认禁用。",
}

# Headers unified unconditionally across all boards (not gated by OUTDATED_RE).
UNIFIED_HEADERS = {
    "CLR Min Ratio",
    "CLR Max OC Ratio",
    "Core Max OC Ratio",
    "CPU C3 report",
    "CPU C3 Report",
    "CPU C6 report",
    "CPU C6 Report",
    "CPU C State",
    "CPU C states",
    "Package C State limit",
    "Long Dur Pwr Limit",
    "Short Dur Pwr Limit",
    "Power Limit 1 Value(Watt)",
    "Power Limit 2 Value(Watt)",
    "Long Pwr Limit Ovrd",
    "Short Dur Pwr Limit En",
    "Power Limit 2 Switch",
    "Long Dur Time Window",
    "Power Limit 1 Time(Second)",
    "Turbo Pwr Limit Lock",
    "OverClocking Feature",
    "Overclocking Lock",
    "Core Voltage Mode",
    "CLR Voltage Mode",
    "CPU Voltage Mode",
    "RING Voltage Mode",
    "Core Voltage Override",
    "CLR Voltage Override",
    "CPU Override Voltage Target(mV)",
    "RING Override Voltage Target(mV)",
    "Core Extra Turbo Voltage",
    "CLR Extra Turbo Voltage",
    "CPU Adaptive Voltage Target(mV)",
    "RING Adaptive Voltage Target(mV)",
    "Core Voltage Offset",
    "CLR Voltage Offset",
    "Uncore Voltage Offset",
    "Offset Prefix",
    "CPU Offset Voltage",
    "CPU Voltage Offset(mV)",
    "RING Offset Voltage",
    "RING Voltage Offset(mV)",
    "System Agent Voltage Offset(mV)",
    "VSA Voltage Offset",
    "Current Limitation",
    "SVID Support",
    "SVID Control Enable",
    "SVID Voltage Override",
    "SVID Override Voltage Target(mV)",
    "FIVR Faults",
    "FIVR Faults Enable",
    "FIVR Efficiency Management",
    "FIVR Efficiency Enable",
    "Above 4G Decoding",
    "Re-Size BAR Support",
    "CSM Support",
    "Launch CSM",
    "ACPI Sleep State",
    "MemTest",
    "Command Timing",
    "Quiet Boot",
    "Reserved Memory",
    "Reserved Memory Alignment",
    "Prefetchable Memory Alignment",
    "Change PllTrim Value",
    "Workload Configuration",
    "P-state coordination",
    "Fast String",
    "Thermal Monitor",
}


def detect_oc_lock_reversed(pkgs: list[tuple[int, bytes]], smap: dict[int, str]) -> dict[int, bool]:
    """Detect reverse Overclocking Lock (Disable/Disabled/禁用 == 1, Enable/Enabled/启用 == 0) from IFR."""
    res: dict[int, bool] = {}
    dis_labels = {"disable", "disabled", "禁用"}
    en_labels = {"enable", "enabled", "启用"}
    for pt, pb in pkgs:
        if pt != 0x02 or len(pb) <= 4:
            continue
        ifr = pb[4:]
        i = 0
        n = len(ifr)
        cur_hid: int | None = None
        cur_opts: dict[str, int] = {}
        depth = 0
        while i + 2 <= n:
            op = ifr[i]
            ls = ifr[i + 1]
            length = ls & 0x7F
            scope = bool(ls & 0x80)
            if length < 2 or i + length > n:
                break
            rec = ifr[i : i + length]
            if op == 0x05 and length >= 14:  # EFI_IFR_ONE_OF
                pid, hid = struct.unpack_from("<HH", rec, 2)
                p_txt = smap.get(pid, "")
                h_txt = smap.get(hid, "")
                if "Overclocking Lock" in h_txt or "Overclocking Lock" in p_txt or "超频锁" in p_txt:
                    cur_hid = hid
                    cur_opts = {}
                    depth = 1 if scope else 0
                else:
                    cur_hid = None
                    depth = 0
            elif op == 0x09 and cur_hid is not None and length >= 7:  # EFI_IFR_ONE_OF_OPTION
                oid = struct.unpack_from("<H", rec, 2)[0]
                vt = rec[5]
                if vt == 0:
                    val = rec[6]
                elif vt == 1 and length >= 8:
                    val = struct.unpack_from("<H", rec, 6)[0]
                elif vt == 2 and length >= 10:
                    val = struct.unpack_from("<I", rec, 6)[0]
                else:
                    val = -1
                lbl = smap.get(oid, "").strip().lower()
                if lbl in dis_labels:
                    cur_opts["dis"] = val
                elif lbl in en_labels:
                    cur_opts["en"] = val
            elif op == 0x29:  # EFI_IFR_END
                if depth > 0:
                    depth -= 1
                    if depth == 0 and cur_hid is not None:
                        if cur_opts.get("dis") == 1 and cur_opts.get("en") == 0:
                            res[cur_hid] = True
                        elif cur_opts.get("dis") == 0 and cur_opts.get("en") == 1:
                            res[cur_hid] = False
                        cur_hid = None
                        cur_opts = {}
            elif scope and depth > 0:
                depth += 1
            i += length
    return res


def has_a134_s3(buf: bytes) -> bool:
    """Detect whether A134S3Pei exists inside the BIOS buffer."""
    g_le = uuid.UUID(GUID_A134S3).bytes_le
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(buf):
        fv_sub = buf[fv_s : fv_s + fv_l]
        for _, fg, ft, _ in ac.iter_ffs(fv_sub, fv_hl):
            if ft != 0xF0 and fg == g_le:
                return True
    return False


def _clean_amitse(s: str) -> str | None:
    if (
        "[本固件]" not in s
        and "甜点" not in s
        and "Pkg C0/C1 | PL1 Auto 1.2x/1.4x TDP | Tau 56s" not in s
        and "Core -30mV / CLR -20mV / SA 0mV" not in s
    ):
        return None
    # Strip the "[本固件] ..." segment and EVGA sweet-spot parameter lines cleanly
    if "项目名称" in s:
        parts = s.split("\r\n")
        drop_exact = {
            "Pkg C0/C1 | PL1 Auto 1.2x/1.4x TDP | Tau 56s",
            "Core -30mV / CLR -20mV / SA 0mV",
        }
        out_parts = [p for p in parts if not p.startswith("[本固件]") and p.strip() not in drop_exact]
        res = "\r\n".join(out_parts)
        if "SnowMod-E097-v5.5" in s and "SnowMod-E097-v5.5" not in res:
            res = res.replace(
                "编译日期 : %s %s\r\n",
                "编译日期 : %s %s\r\nSnowMod-X99BIOS | SnowMod-E097-v5.5\r\n",
                1,
            )
        return res
    parts = [p.strip() for p in s.split("|")]
    kept = [p for p in parts if not p.startswith("[本固件]")]
    return " | ".join(kept)


def rewrite_string(
    mod: str,
    s: str,
    s3_present: bool,
    is_dual_socket: bool = False,
    rev_lock_override: bool | None = None,
) -> str | None:
    """Return cleaned replacement string, or None if string should stay untouched."""
    if mod == "AMITSE":
        return _clean_amitse(s)

    if s in UPSTREAM_EXACT_SKIP:
        return None

    # Non-help left-pane prompts tagged with [本固件] or known IFR alignment typos
    if not s.startswith("["):
        if "[本固件]" in s:
            return s.replace(" [本固件]", "").replace("[本固件]", "").rstrip()
        if s in ("保留内存对齐 (0-31 位)", "可预取内存对齐 (0-31 位)"):
            return s.replace("(0-31 位)", "(1-31 位)")
        return None

    m = re.match(r"^\[([^\]]+)\]", s)
    if not m:
        return None
    hdr = m.group(1)

    if hdr in UPSTREAM_SKIP_HEADERS:
        return None

    if hdr not in UNIFIED_HEADERS and not OUTDATED_RE.search(s):
        return None

    has_mpall = is_dual_socket and ("MpAll" in s or "两颗" in s or "Socket 0/1" in s or "双路" in s)
    bound_rebar = any(k in s for k in ("无独立", "无需独立开关", "直接绑定", "同步绑定", "同时作为", "复用此项", "复用 Above 4G", "联动开启原生 ReBAR"))
    if rev_lock_override is not None:
        rev_lock = rev_lock_override
    else:
        rev_lock = any(k in s for k in ("反向", "raw=1", "RAW=1", "raw 1"))
    has_orig_gt_typo = "GT" in s

    def _ret(out: str | None) -> str | None:
        return None if (out is None or out == s) else out

    # --- Platform & Setup canonical option explanations (zero default claims) ---
    if hdr == "ACPI Sleep State":
        if s3_present:
            return _ret(
                "[ACPI Sleep State]\r\n"
                "选择系统挂起时进入的最高 ACPI 睡眠状态。\r\n"
                "Suspend Disabled：关闭 S3 睡眠；S3 (Suspend to RAM)：挂起到内存，本板已含 A134S3Pei 唤醒恢复全核睿频、负压与功耗墙。"
            )
        return _ret(
            "[ACPI Sleep State]\r\n"
            "选择系统挂起时进入的最高 ACPI 睡眠状态。\r\n"
            "Suspend Disabled：关闭 S3 睡眠（负压超频更稳）；S3 (Suspend to RAM)：挂起到内存。"
        )

    if hdr == "ASPM Support":
        return _ret(
            "[ASPM Support]\r\n"
            "设置 PCIe 主动状态电源管理 (ASPM) 级别：\r\n"
            "强制 L0s：启用 L0s 节能；自动：由 BIOS 配置；禁用：关闭节能（可减少掉卡/掉盘或高延迟）。"
        )

    if hdr == "Above 4G Decoding":
        if bound_rebar:
            return _ret(
                "[Above 4G Decoding]\r\n"
                "允许 64 位 PCIe 设备在 4GB 以上地址空间解码，并与原生 ReBAR 共用此开关（无独立选项）。\r\n"
                "启用：支持大显存与 ReBAR（需 CSM 关闭）；禁用：兼容无 UEFI GOP 老显卡。\r\n"
                "注意：开启前必须先将视频改为 UEFI 重启并禁用 CSM，否则中文界面会乱码。"
            )
        return _ret(
            "[Above 4G Decoding]\r\n"
            "允许 64 位 PCIe 设备在 4GB 以上地址空间解码（原生 ReBAR 前置条件）。\r\n"
            "启用：支持大显存与 ReBAR（需 CSM 关闭）；禁用：兼容无 UEFI GOP 老显卡。\r\n"
            "注意：开启前必须先将视频改为 UEFI 重启并禁用 CSM，否则中文界面会乱码。"
        )

    if hdr == "Re-Size BAR Support":
        return _ret(
            "[Re-Size BAR Support]\r\n"
            "控制 PCIe 原生 Resizable BAR (显存智取) 支持。\r\n"
            "启用：允许 CPU 一次访问全部显存（需同时开启 Above 4G Decoding 并关闭 CSM，免 ReBarState）；禁用：回退 256 MB 传统 BAR。"
        )

    if hdr in ("CSM Support", "Launch CSM"):
        return _ret(
            f"[{hdr}]\r\n"
            "传统 BIOS 兼容支持模块 (CSM) 开关。\r\n"
            "禁用：纯 UEFI 引导（原生 ReBAR 必需）；启用：兼容传统 MBR 引导与无 UEFI GOP 老显卡。"
        )

    if hdr == "Core Max OC Ratio":
        tail = "双路同步两颗 CPU。" if has_mpall else ""
        return _ret(
            "[Core Max OC Ratio]\r\n"
            "设置 CPU 核心最大倍频（OC Mailbox MSR 0x150，选项范围 0-80）。\r\n"
            f"0 = 自动（E5 v3 按出厂熔丝最高全核睿频解锁）；8-80 为手动封顶倍频；1-7 忽略跳过。{tail}"
        )

    if hdr == "CLR Max OC Ratio":
        return _ret(
            "[CLR Max OC Ratio]\r\n"
            "设置环形总线/缓存 (CLR/Ring) 最大倍频上限（写入 MSR 0x620，选项范围 0-80）。\r\n"
            "0 = 自动使用硬件上限；8-80 为手动上限倍频；1-7 忽略跳过。"
        )

    if hdr == "CLR Min Ratio":
        return _ret(
            "[CLR Min Ratio]\r\n"
            "设置环形总线/缓存 (CLR/Ring) 最小倍频下限（有效范围 12-30，Pcode 信箱命令 0xA4）。\r\n"
            "12 = 自动动态节能（出厂基准）；13-30 可手动抬高或锁定下限倍频（不高于最大倍频）。"
        )

    if hdr in ("Core Voltage Offset", "CPU Offset Voltage", "CPU Voltage Offset(mV)"):
        tail = "双路同步两颗 CPU。" if (hdr == "Core Voltage Offset" and has_mpall) else ""
        return _ret(
            f"[{hdr}]\r\n"
            "设置 IA 核心域偏移电压（mV），经 OC Mailbox (MSR 0x150，命令 0x11) 下发。\r\n"
            "0 = 不偏移；锁倍频（E5-26xx 等）：仅 [-] 负压 5-1000 mV（1-4 mV 忽略，[+] 跳过）；\r\n"
            f"不锁倍频（XE / E5-16xx）：[-] / [+] 均生效，范围 1-1000 mV。{tail}"
        )

    if hdr in ("CLR Voltage Offset", "RING Offset Voltage", "RING Voltage Offset(mV)"):
        typo_note = "（原厂误写为 GT 域，实际作用于 CLR 域）" if (hdr == "CLR Voltage Offset" and has_orig_gt_typo) else ""
        tail = "双路同步两颗 CPU。" if (hdr == "CLR Voltage Offset" and has_mpall) else ""
        return _ret(
            f"[{hdr}]\r\n"
            f"设置环形总线 (CLR/Ring) 域偏移电压（mV）{typo_note}，经 OC Mailbox (MSR 0x150) 下发。\r\n"
            "0 = 不偏移；锁倍频（E5-26xx 等）：仅 [-] 负压 5-1000 mV（1-4 mV 忽略，[+] 跳过）；\r\n"
            f"不锁倍频（XE / E5-16xx）：[-] / [+] 均生效，范围 1-1000 mV。{tail}"
        )

    if hdr in ("Uncore Voltage Offset", "System Agent Voltage Offset(mV)", "VSA Voltage Offset"):
        tail = "双路同步两颗 CPU。" if (hdr == "Uncore Voltage Offset" and has_mpall) else ""
        return _ret(
            f"[{hdr}]\r\n"
            "设置非核心/系统代理 (Uncore/SA) 域偏移电压（mV），经 OC Mailbox (MSR 0x150) 下发。\r\n"
            "0 = 不偏移；锁倍频仅 [-] 5-1000 mV（1-4 mV 忽略，[+] 跳过）；不锁倍频 [-] / [+] 1-1000 mV；\r\n"
            f"先探测 0x80000310，硬件屏蔽该域时自动跳过。{tail}"
        )

    if hdr == "Offset Prefix":
        tail = "双路同步两颗 CPU。" if has_mpall else ""
        return _ret(
            "[Offset Prefix]\r\n"
            "选择上方电压偏移的方向符号：[-] = 降压（负偏移），[+] = 加压（正偏移）。\r\n"
            "锁倍频（E5-26xx 等）：仅 [-] 负压生效，选 [+] 跳过；\r\n"
            f"不锁倍频（XE / E5-16xx）：[-] 与 [+] 均生效，注意加压风险。{tail}"
        )

    if hdr in ("Core Voltage Mode", "CLR Voltage Mode", "CPU Voltage Mode", "RING Voltage Mode"):
        dom_mode = "IA 核心电压模式" if hdr.startswith(("Core", "CPU")) else "环形总线 (CLR/Ring) 电压模式"
        return _ret(
            f"[{hdr}]\r\n"
            f"{dom_mode}（自适应 / 固定模式）。\r\n"
            "固定模式：全频段强制指定电压；自适应模式：睿频区间按频率动态调节电压。\r\n"
            "锁倍频 CPU 不生效；不锁倍频（XE / E5-16xx）按所选模式写入 MSR 0x150。"
        )

    if hdr in ("Core Voltage Override", "CLR Voltage Override", "CPU Override Voltage Target(mV)", "RING Override Voltage Target(mV)"):
        dom_spec = " IA 核心域" if hdr.startswith(("Core", "CPU")) else "环形总线 (CLR/Ring) 域"
        return _ret(
            f"[{hdr}]\r\n"
            f"指定{dom_spec}固定电压目标（mV，有效范围 500-2000 mV，0 = 不修改）。\r\n"
            "锁倍频 CPU 不生效；不锁倍频（XE / E5-16xx）仅固定模式生效。"
        )

    if hdr in ("CPU Adaptive Voltage Target(mV)", "RING Adaptive Voltage Target(mV)"):
        dom_spec = " IA 核心域" if hdr.startswith("CPU") else "环形总线 (CLR/Ring) 域"
        return _ret(
            f"[{hdr}]\r\n"
            f"指定{dom_spec}自适应电压目标（mV，有效范围 1-2000 mV，0 = 清除/不设置）。\r\n"
            "锁倍频 CPU 不生效；不锁倍频（XE / E5-16xx）仅自适应模式生效。"
        )

    if hdr in ("Core Extra Turbo Voltage", "CLR Extra Turbo Voltage"):
        dom_spec = " IA 核心域" if hdr.startswith("Core") else "环形总线 (CLR/Ring) 域"
        return _ret(
            f"[{hdr}]\r\n"
            f"指定{dom_spec}睿频额外电压目标（mV，有效范围 1-2000 mV，0 = 清除/不设置）。\r\n"
            "锁倍频 CPU 不生效；不锁倍频（XE / E5-16xx）仅自适应模式生效。"
        )

    if hdr == "Current Limitation":
        return _ret(
            "[Current Limitation]\r\n"
            "核心电流上限（步进 1/8 A，手动模式生效，受 MSR 0x601 锁定位保护）。\r\n"
            "A134C001 最高钳位至 2040（255 A），因 2048 曾触发 VR12.5 POST 92；部分主板选项上限更低（如 1024）。"
        )

    if hdr in ("IOA Voltage Offset(mV)", "IOD Voltage Offset(mV)"):
        tag = "IOA" if hdr.startswith("IOA") else "IOD"
        return _ret(
            f"[{hdr}]\r\n"
            f"设置 {tag} 域偏移电压（mV，范围 -1000 至 +998 mV）。\r\n"
            "0 = 不偏移；调节时注意核对偏移符号方向。"
        )

    if hdr == "VCCU Voltage Offset":
        return _ret(
            "[VCCU Voltage Offset]\r\n"
            "指定 VCCU 域偏移电压（mV）。\r\n"
            "A134C001 仅处理 IA/CLR/SA 三路偏移，此项不生效，仅保留原厂定义。"
        )

    if hdr == "CPU VIN":
        return _ret(
            "[CPU VIN]\r\n"
            "设置 CPU 输入电压 (VIN，即主板 VRM 送入 CPU FIVR 的主供电，范围 1.500-3.050 V)。\r\n"
            "Auto = 使用平台出厂自动配置；手动修改前需确保散热与供电充足。"
        )

    if hdr in ("FIVR Efficiency Management", "FIVR Efficiency Enable"):
        return _ret(
            f"[{hdr}]\r\n"
            "FIVR 能效管理开关，可提升轻载供电效率，但在高负载或超频时可能影响供电响应。\r\n"
            "A134C001 不消费此项设置。"
        )

    if hdr in ("FIVR Faults", "FIVR Faults Enable"):
        return _ret(
            f"[{hdr}]\r\n"
            "FIVR 故障保护开关；禁用会屏蔽过压 (OVP) 与过流 (OCP) 保护，存在烧毁风险。\r\n"
            "A134C001 不消费此项设置。"
        )

    if hdr == "SVID Support":
        return _ret(
            "[SVID Support]\r\n"
            "启用或禁用 CPU 与主板供电芯片间的 SVID 通信（MSR 0x150 命令 0x13）。\r\n"
            "启用：正常上报功耗并允许下发输入电压目标（1200-2400 mV）；禁用：触发 PowerCut 功耗欺骗（高风险，仅供电与散热充足时使用），冷启首次生效前会自动热复位额外重启一次（含单次防死循环保护）。"
        )

    if hdr == "SVID Control Enable":
        return _ret(
            "[SVID Control Enable]\r\n"
            "SVID 控制开关，禁用后需 CPU 断电再上电才会恢复。\r\n"
            "A134C001 经 MSR 0x150 命令 0x13 下发；禁用时冷启首次生效前会自动热复位额外重启一次（含单次防死循环保护）。"
        )

    if hdr in ("SVID Voltage Override", "SVID Override Voltage Target(mV)"):
        return _ret(
            f"[{hdr}]\r\n"
            "手动指定 CPU 输入电压 VCCIN（选项范围 0-2500 mV）。\r\n"
            "SVID 启用时，A134C001 仅对 1200-2400 mV 经 OC Mailbox (MSR 0x150 命令 0x13) 下发，其余值跳过。"
        )

    if hdr in ("CPU C State", "CPU C states"):
        return _ret(
            f"[{hdr}]\r\n"
            "处理器空闲节能状态 (C-States) 总开关（重启后生效）。\r\n"
            "启用：允许 CPU 按封装限制进入空闲节能并辅助触发睿频；禁用：CPU 持续保持 C0 运行。"
        )

    if hdr == "Package C State limit":
        return _ret(
            "[Package C State limit]\r\n"
            "限制 CPU 封装可进入的最深 C 空闲状态。\r\n"
            "C0/C1：响应快、负压稳，待机功耗略高；C2：折中省电；C6 及更深：最省电，负压下易掉压不稳。"
        )

    if hdr.lower() == "cpu c3 report":
        return _ret(
            f"[{hdr}]\r\n"
            "控制是否向操作系统报告 CPU C3 (ACPI C2) 空闲状态。\r\n"
            "启用：允许系统切入 C3 降低轻载功耗；禁用：提升负压与轻重载切换稳定性。"
        )

    if hdr.lower() == "cpu c6 report":
        return _ret(
            f"[{hdr}]\r\n"
            "控制是否向操作系统报告 CPU C6 空闲状态。\r\n"
            "启用：允许系统切入深度 C6 降功耗；禁用：避免轻载与高低载切换掉压不稳。"
        )

    if hdr == "OverClocking Feature":
        tail = "双路同步两颗 CPU。" if has_mpall else ""
        return _ret(
            "[OverClocking Feature]\r\n"
            "处理器超频、倍频、功耗墙与电压偏移总开关。\r\n"
            f"启用：A134C001 下发全核睿频、功耗墙与负压；禁用：跳过全部 MSR 写入（一键旁路）。{tail}"
        )

    if hdr == "XE Ratio Limit":
        return _ret(
            "[XE Ratio Limit]\r\n"
            "手动设置不同核心负载数对应的 XE 睿频倍频上限。\r\n"
            "Haswell-EP 锁频至强需经 A134C001 驱动通过“超频设置”生效。"
        )

    if hdr == "Disable OverClocking Lock":
        if "反向逻辑" in s:
            return _ret(
                "[Disable OverClocking Lock]\r\n"
                "控制 MSR 0x194 超频锁定位（反向逻辑项）。\r\n"
                "禁用 (RAW=0)：清除锁定位，允许 A134C001 调节倍频与负压；启用 (RAW=1)：置位锁定位，超频设置不生效。"
            )
        return _ret(
            "[Disable OverClocking Lock]\r\n"
            "解除超频锁定，允许修改倍频与电压等超频设置。"
        )

    if hdr == "Overclocking Lock":
        if rev_lock:
            return _ret(
                "[Overclocking Lock]\r\n"
                "控制 MSR 0x194 超频锁定位。注意本板为反向定义：\r\n"
                "禁用 (RAW=1)：解除锁定，允许 A134C001 调节倍频与负压；启用 (RAW=0)：锁死超频设置。"
            )
        return _ret(
            "[Overclocking Lock]\r\n"
            "控制 MSR 0x194 超频锁定位。\r\n"
            "禁用：允许调节倍频与负压；启用：锁定超频寄存器，修改将无法生效。"
        )

    if hdr in ("Long Dur Pwr Limit", "Power Limit 1 Value(Watt)"):
        tail = "双路同步两颗 CPU。" if has_mpall else ""
        return _ret(
            f"[{hdr}]\r\n"
            "长期功耗限制 (PL1，单位 W)。0 = Auto（随“长期功耗限制手动指定”："
            "启用按 1.2x 出厂熔丝 TDP，关闭按 1.0x）；\r\n"
            f"手动值上限安全钳位 300 W，并保证 PL2 ≥ PL1（不置 Lock 位）。{tail}"
        )

    if hdr in ("Short Dur Pwr Limit", "Power Limit 2 Value(Watt)"):
        tail = "双路同步两颗 CPU。" if has_mpall else ""
        return _ret(
            f"[{hdr}]\r\n"
            "短时爆发功耗限制 (PL2，单位 W)。0 = Auto（随 PL1 手动指定："
            "启用按 1.4x 出厂熔丝 TDP，关闭按 1.2x）；\r\n"
            f"手动值上限安全钳位 350 W，且不低于 PL1（不置 Lock 位）。{tail}"
        )

    if hdr == "Long Pwr Limit Ovrd":
        return _ret(
            "[Long Pwr Limit Ovrd]\r\n"
            "长期功耗限制 (PL1) 手动指定开关。\r\n"
            "启用：PL1/PL2 设为 0 时按 1.2x/1.4x 出厂熔丝 TDP 运行（可手设）；关闭：按 1.0x/1.2x 保守 TDP 运行。"
        )

    if hdr in ("Short Dur Pwr Limit En", "Power Limit 2 Switch"):
        return _ret(
            f"[{hdr}]\r\n"
            "启用或禁用手动短时爆发功耗限制 (PL2)。\r\n"
            "启用且 PL2 > 0 时按手设值下发（上限钳位 350 W）；禁用或 PL2 = 0 时并非关闭 PL2，而是回退为 1.4x（PL1 手动指定开启）或 1.2x 出厂熔丝 TDP（关闭）。"
        )

    if hdr in ("Long Dur Time Window", "Power Limit 1 Time(Second)"):
        return _ret(
            f"[{hdr}]\r\n"
            "长期功耗限制 (PL1) 平均统计时间窗口 (Tau，单位：秒)。\r\n"
            "仅在“长期功耗限制手动指定”启用且大于 0 时写入；驱动按 19 个离散档位映射（1/2/3/4/5/6/7/8/10/12/14/16/20/24/28/32/40/48/56 秒）。"
        )

    if hdr == "Turbo Pwr Limit Lock":
        return _ret(
            "[Turbo Pwr Limit Lock]\r\n"
            "控制是否锁定 MSR 0x610 (TURBO_POWER_LIMIT)，锁定后需复位才可解锁。\r\n"
            "禁用：允许调整功耗墙；启用：锁死功耗墙（A134C001 自身绝不置位 bit63 Lock）。"
        )

    if hdr == "Reserved Memory":
        if "(1-20MB)" in s:
            return _ret(
                "[Reserved Memory]\r\n"
                "为此根桥保留内存和可预取内存范围。"
            )
        return None

    if hdr == "Reserved Memory Alignment":
        return _ret(
            "[Reserved Memory Alignment]\r\n"
            "保留内存对齐（1-31 位）。"
        )

    if hdr == "Prefetchable Memory Alignment":
        return _ret(
            "[Prefetchable Memory Alignment]\r\n"
            "可预取内存对齐（1-31 位）。"
        )

    if hdr == "Change PllTrim Value":
        return _ret(
            "[Change PllTrim Value]\r\n"
            "设置 PLL 微调幅值（范围 0-15，配合 PLL 微调符号组成 -15 至 +15）。"
        )

    if hdr == "Workload Configuration":
        return _ret(
            "[Workload Configuration]\r\n"
            "针对工作负载特征进行调度优化（如平衡、I/O 敏感等）。"
        )

    if hdr == "P-state coordination":
        return _ret(
            "[P-state coordination]\r\n"
            "设置多核 P-State 频率协调方式：硬件协调 (HW_ALL) 或软件协调 (SW_ALL / SW_ANY)。"
        )

    if hdr == "Fast String":
        return _ret(
            "[Fast String]\r\n"
            "控制是否启用 REP MOVS/STOS 指令的快速内存块拷贝 (Fast Strings) 优化。"
        )

    if hdr == "Thermal Monitor":
        return _ret(
            "[Thermal Monitor]\r\n"
            "控制处理器内置过热降频保护监控 (TM1/TM2)；禁用后失去硬件过热降频保护，存在过热损坏风险。"
        )

    if hdr == "L1 Substates":
        return _ret(
            "[L1 Substates]\r\n"
            "控制 PCIe 根端口 L1 深度节能子状态 (L1.1/L1.2)。\r\n"
            "禁用：降低显卡与 NVMe 休眠唤醒掉盘/卡顿风险；启用：降低待机功耗。"
        )

    if hdr == "PCH DMI ASPM":
        return _ret(
            "[PCH DMI ASPM]\r\n"
            "控制 CPU 与 PCH 间 DMI 链路的 ASPM 节能状态。\r\n"
            "禁用：降低延迟抖动与设备异常风险；启用：降低待机功耗。"
        )

    if hdr == "PCH-PCIE ASPM":
        return _ret(
            "[PCH-PCIE ASPM]\r\n"
            "控制 PCH PCIe 根端口的 ASPM 节能状态。\r\n"
            "禁用：适合 NVMe、网卡、采集卡等低延迟敏感设备；启用：降低空闲功耗。"
        )

    if hdr in ("PCI-E ASPM (Global)", "PCI-E ASPM Support (Global)"):
        return _ret(
            f"[{hdr}]\r\n"
            "控制所有下游 PCIe 设备的全局 ASPM 节能策略。\r\n"
            "L1 Only / 自动：启用链路节能；Disable：关闭节能（遇掉卡或高延迟可禁用）。"
        )

    if hdr == "MemTest":
        return _ret(
            "[MemTest]\r\n"
            "控制正常开机自检 (POST) 期间是否执行基础内存读写测试。\r\n"
            "禁用：显著加快大容量内存启动；启用：用于排查内存稳定性问题。"
        )

    if hdr == "Command Timing":
        return _ret(
            "[Command Timing]\r\n"
            "选择内存控制器命令时序 (Command Rate / CR)。\r\n"
            "Auto：自动兼容多通道大容量内存；1N/2N/3N：手动指定命令周期（越低延迟越小，要求体质越高）。"
        )

    if hdr == "ECC Support":
        return _ret(
            "[ECC Support]\r\n"
            "控制 DDR ECC 内存纠错校验支持（需 CPU 与内存同时支持 ECC 才会实际生效）。"
        )

    if hdr == "Quiet Boot":
        return _ret(
            "[Quiet Boot]\r\n"
            "控制开机自检 (POST) 时是否隐藏详细信息。\r\n"
            "启用：直接显示开机 Logo；禁用：显示完整自检文本信息。"
        )

    if hdr == "Restore Defaults":
        return _ret(
            "[Restore Defaults]\r\n"
            "将全部 BIOS 选项恢复为本镜像内置的优化默认值。"
        )

    if hdr == "Setup":
        return _ret(
            "[Setup]\r\n"
            "BIOS 系统设置主界面。\r\n"
            "SnowMod-X99BIOS 系列 | github.com/snow930/SnowMod-X99BIOS"
        )

    if hdr == "System Language":
        return _ret(
            "[System Language]\r\n"
            "选择 BIOS 界面默认显示语言（本汉化版复用原厂 en-US 语言包，选项显示 English 属正常）。\r\n"
            "SnowMod-X99BIOS 系列 | github.com/snow930/SnowMod-X99BIOS"
        )

    return None


def patch_string_pkg(
    pkg_bytes: bytes,
    mod: str,
    s3_present: bool,
    is_dual_socket: bool = False,
    rev_lock_by_sid: dict[int, bool] | None = None,
) -> tuple[bytes, int, list[tuple[str, str]]]:
    """Rewrite matching en-US strings inside an HII string package."""
    lang, hdr, smap = xb.parse_string_pkg(pkg_bytes)
    if lang != "en-US":
        return pkg_bytes, 0, []
    new_smap = dict(smap)
    changes: list[tuple[str, str]] = []
    for sid, old_s in smap.items():
        rev_ov = rev_lock_by_sid.get(sid) if rev_lock_by_sid else None
        new_s = rewrite_string(
            mod,
            old_s,
            s3_present,
            is_dual_socket=is_dual_socket,
            rev_lock_override=rev_ov,
        )
        if new_s is not None and new_s != old_s:
            old_fmt = FMT_RE.findall(old_s)
            new_fmt = FMT_RE.findall(new_s)
            assert old_fmt == new_fmt, f"Format specifier mismatch in {mod} sid={sid}: {old_fmt} != {new_fmt}"
            new_smap[sid] = new_s
            changes.append((old_s, new_s))
    if not changes:
        return pkg_bytes, 0, []
    rebuilt = xb.build_string_pkg(hdr, new_smap)
    return rebuilt, len(changes), changes


def rebuild_pe_with_pkgs_fixed(pe: bytes, ri: dict, de_off: int, foff: int, pkg_guid: bytes, new_pkgs: list[tuple[int, bytes]]) -> tuple[bytes, str]:
    """Wrapper over x99bios.rebuild_pe_with_pkgs that also updates DataDir[2].Size."""
    new_pe_bytes, mode = xb.rebuild_pe_with_pkgs(pe, ri, de_off, foff, pkg_guid, new_pkgs)
    out_pe = bytearray(new_pe_bytes)
    orig_ck = xb.u32(pe, ri["e_lfanew"] + 24 + 64)
    new_rsrc_vs = xb.u32(out_pe, ri["sh_off"] + 8)
    dd2_sz_off = ri["dd_off"] + 2 * 8 + 4
    if xb.u32(out_pe, dd2_sz_off) != new_rsrc_vs:
        struct.pack_into("<I", out_pe, dd2_sz_off, new_rsrc_vs)
        if orig_ck:
            struct.pack_into("<I", out_pe, ri["e_lfanew"] + 24 + 64, xb.pe_checksum(out_pe))
    return bytes(out_pe), mode


def find_module_locations(buf: bytes) -> dict[str, dict]:
    """Locate AMITSE / Setup / Platform FFS inside top-level or nested compressed FV."""
    found: dict[str, dict] = {}
    fvs = xb.find_top_fvs(buf)
    for fv_i, fv in enumerate(fvs):
        for f in fv["files"]:
            g = f["guid"].upper()
            if g in TARGET_GUIDS and g not in found:
                info = xb.unpack_ffs_pe_info(f["raw"])
                if info is not None:
                    found[g] = {"fv_idx": fv_i, "nested": False, "file": f, "info": info}
            # Search nested FV inside FFS
            ninfo = xb.find_nested_fv_in_ffs(f["raw"])
            if ninfo is not None:
                nfvs = xb.find_top_fvs(ninfo["fv_bytes"])
                for nfv_i, nfv in enumerate(nfvs):
                    for nf in nfv["files"]:
                        ng = nf["guid"].upper()
                        if ng in TARGET_GUIDS and ng not in found:
                            info = xb.unpack_ffs_pe_info(nf["raw"])
                            if info is not None:
                                found[ng] = {
                                    "fv_idx": fv_i,
                                    "nested": True,
                                    "outer_file": f,
                                    "ninfo": ninfo,
                                    "nfv_idx": nfv_i,
                                    "nfv": nfv,
                                    "file": nf,
                                    "info": info,
                                }
    return found


_ALIGN_TABLE = (1, 16, 128, 512, 1024, 4096, 32768, 65536)


def make_pad_ffs(pad_len: int) -> bytes:
    """Build a valid UEFI PI PAD (0xF0) FFS file (GUID all 0xFF, State=0xF8)."""
    assert pad_len >= 24 and (pad_len & 7) == 0 and pad_len < 0x1000000
    hdr = bytearray(24)
    hdr[0:16] = b"\xff" * 16
    hdr[18] = 0xF0  # EFI_FV_FILETYPE_FFS_PAD
    hdr[19] = 0x00  # Attributes (checksum bit = 0 -> data checksum = 0xAA)
    hdr[20] = pad_len & 0xFF
    hdr[21] = (pad_len >> 8) & 0xFF
    hdr[22] = (pad_len >> 16) & 0xFF
    hdr[23] = 0xF8  # EFI_FILE_HEADER_CONSTRUCTION | VALID | DATA_VALID (inverted)
    hdr[16] = xb.ffs_hdr_checksum(hdr)
    hdr[17] = 0xAA
    return bytes(hdr) + b"\xff" * (pad_len - 24)


def _ffs_req_align(attr: int) -> int:
    code = (attr >> 3) & 7
    if attr & 0x02:  # FFS_ATTRIB_DATA_ALIGNMENT_2
        return 1 << (16 + code)
    return _ALIGN_TABLE[code]


def repack_fv_bytes_aligned(fv: dict, updated_by_guid: dict[str, bytes]) -> bytes:
    """Repack an FV preserving FFS DataAlignment with valid PAD (0xF0) files."""
    files = fv["files"]
    for f in files:
        fg = f["guid"].upper()
        if fg == "17088572-377F-44EF-8F4E-B09FFF46A070" or b"MPDT" in f["raw"][-64:]:
            raise RuntimeError(f"Refusing to repack FV at {hex(fv['off'])}: contains microcode/MPDT file {f['guid']}")
        if f["type"] == 0x00 or b"_FIT_   " in f["raw"]:
            raise RuntimeError(f"Refusing to repack FV at {hex(fv['off'])}: contains bare _FIT_ / type 0x00 entry")
        if f["type"] != 0xF0 and (f["raw"][0x13] & 0x04) != 0:
            raise RuntimeError(f"Refusing to repack FV at {hex(fv['off'])}: contains FFS_ATTRIB_FIXED file {f['guid']}")

    def _try_pack(drop_old_pads_before_aligned: bool) -> bytes:
        buf = bytearray(fv["hdr_bytes"])
        for idx, f in enumerate(files):
            blob = updated_by_guid.get(f["guid"], f["raw"])
            if (
                drop_old_pads_before_aligned
                and idx > 0
                and f["type"] == 0xF0
                and f["guid"] not in updated_by_guid
            ):
                if idx + 1 < len(files):
                    nxt_blob = updated_by_guid.get(files[idx + 1]["guid"], files[idx + 1]["raw"])
                    nxt_align = _ffs_req_align(nxt_blob[0x13])
                    if nxt_align > 1:
                        continue
            # 8-byte boundary between FFS files
            buf += b"\xff" * ((-len(buf)) & 7)
            if blob[0x12] != 0xF0:
                req_align = _ffs_req_align(blob[0x13])
                if req_align > 1 and (len(buf) + 24) % req_align != 0:
                    # Need PAD >= 24 bytes, multiple of 8, such that (len(buf) + pad + 24) % req_align == 0
                    rem = (-(len(buf) + 24)) % req_align
                    # rem % 8 == 0 because len(buf), 24, and req_align (>=16) are multiples of 8
                    pad_len = rem if rem >= 24 else rem + ((24 - rem + req_align - 1) // req_align) * req_align
                    buf += make_pad_ffs(pad_len)
                    assert (len(buf) + 24) % req_align == 0
            buf += blob
        buf += b"\xff" * ((-len(buf)) & 7)
        return bytes(buf)

    packed = _try_pack(drop_old_pads_before_aligned=False)
    if len(packed) > fv["len"]:
        packed = _try_pack(drop_old_pads_before_aligned=True)
    if len(packed) > fv["len"]:
        raise RuntimeError(f"FV at {hex(fv['off'])} overflowed: {hex(len(packed))} > {hex(fv['len'])}")
    return packed + b"\xff" * (fv["len"] - len(packed))


def merge_missing_wide_glyphs(orig_font_pkg: bytes, missing_chars: list[str]) -> bytes:
    """Preserve ALL original narrow & wide glyph bitmaps byte-for-byte, only adding missing wide glyphs."""
    assert orig_font_pkg[3] == 0x07, "Not an EFI_HII_SIMPLE_FONT_PACKAGE"
    nn, nw = struct.unpack_from("<HH", orig_font_pkg, 4)
    narrow_end = 8 + nn * 22
    wide_end = narrow_end + nw * 44
    assert wide_end <= len(orig_font_pkg)
    narrow_raw = orig_font_pkg[8:narrow_end]
    wide_map: dict[int, bytes] = {}
    for k in range(nw):
        entry = orig_font_pkg[narrow_end + k * 44 : narrow_end + (k + 1) * 44]
        uc = struct.unpack_from("<H", entry, 0)[0]
        wide_map[uc] = entry

    to_render = sorted({c for c in missing_chars if ord(c) >= 0x80 and ord(c) not in wide_map})
    if to_render:
        tmp_pkg = xbl.render_simsun_simple_font(to_render)
        tnn, tnw = struct.unpack_from("<HH", tmp_pkg, 4)
        tw_start = 8 + tnn * 22
        for k in range(tnw):
            entry = tmp_pkg[tw_start + k * 44 : tw_start + (k + 1) * 44]
            uc = struct.unpack_from("<H", entry, 0)[0]
            if uc not in wide_map:
                wide_map[uc] = entry

    sorted_wide = b"".join(wide_map[uc] for uc in sorted(wide_map.keys()))
    new_nw = len(wide_map)
    total_len = 8 + len(narrow_raw) + len(sorted_wide)
    assert total_len < 0x1000000
    hdr = struct.pack("<I", total_len)[:3] + bytes([0x07]) + struct.pack("<HH", nn, new_nw)
    return hdr + narrow_raw + sorted_wide


def sanitize_bios_buf(buf: bytes, dry_run: bool = True, is_dual_socket: bool = False) -> dict:
    """Sanitize AMITSE/Setup/Platform en-US help strings inside a BIOS slice."""
    s3_present = has_a134_s3(buf)
    locs = find_module_locations(buf)
    guid_to_label = {GUID_AMITSE: "AMITSE", GUID_SETUP: "Setup", GUID_PLATFORM: "Platform"}

    updated_pes: dict[str, bytes] = {}
    updated_pkgs_cache: dict[str, tuple] = {}
    all_changes: list[tuple[str, str, str]] = []
    used_chars: set[str] = {chr(c) for c in range(0x20, 0x7F)}
    x_uefi_hashes_before: dict[str, bytes] = {}

    for g in (GUID_AMITSE, GUID_SETUP, GUID_PLATFORM):
        if g not in locs:
            continue
        lbl = guid_to_label[g]
        pe = locs[g]["info"]["pe"]
        ri, de_off, foff, pkg_guid, pkgs = xb.parse_hii_pkglist(pe)
        en_smap: dict[int, str] = {}
        for pt, pb in pkgs:
            if pt == 0x04:
                lang, _, smap = xb.parse_string_pkg(pb)
                if lang == "en-US":
                    en_smap = smap
                    break
        rev_lock_by_sid = detect_oc_lock_reversed(pkgs, en_smap)
        new_pkgs: list[tuple[int, bytes]] = []
        mod_changed = 0
        for pt, pb in pkgs:
            if pt == 0x04:
                lang, _, smap = xb.parse_string_pkg(pb)
                if lang == "x-UEFI-AMI":
                    x_uefi_hashes_before[lbl] = pb
                    new_pkgs.append((pt, pb))
                    continue
                if lang == "en-US":
                    npb, nchg, chgs = patch_string_pkg(
                        pb,
                        lbl,
                        s3_present,
                        is_dual_socket=is_dual_socket,
                        rev_lock_by_sid=rev_lock_by_sid,
                    )
                    new_pkgs.append((pt, npb))
                    mod_changed += nchg
                    for o, n in chgs:
                        all_changes.append((lbl, o, n))
                    # Collect chars from resulting en-US strings for font check
                    _, _, final_smap = xb.parse_string_pkg(npb)
                    for sv in final_smap.values():
                        used_chars.update(sv)
                    continue
            new_pkgs.append((pt, pb))
        updated_pkgs_cache[g] = (ri, de_off, foff, pkg_guid, new_pkgs, mod_changed, rev_lock_by_sid)

    if not all_changes:
        return {"changed": 0, "changes": [], "font_rebuilt": False, "new_buf": buf}

    # Check whether AMITSE SimpleFont covers every non-ASCII char in final strings
    font_rebuilt = False
    if GUID_AMITSE in locs:
        ri_a, de_a, fo_a, pg_a, pkgs_a, chg_a, rev_a = updated_pkgs_cache[GUID_AMITSE]
        ami_pe = locs[GUID_AMITSE]["info"]["pe"]
        font_info = xbl.find_simple_font_package(ami_pe)
        existing_set = set(font_info["narrow_chars"]) | set(font_info["wide_chars"]) if font_info else set()
        missing = sorted(c for c in used_chars if ord(c) >= 0x80 and c not in existing_set)
        if missing:
            font_rebuilt = True
            rebuilt_pkgs_a: list[tuple[int, bytes]] = []
            replaced_font = False
            for pt, pb in pkgs_a:
                if pt == 0x07 and not replaced_font:
                    rebuilt_pkgs_a.append((0x07, merge_missing_wide_glyphs(pb, missing)))
                    replaced_font = True
                else:
                    rebuilt_pkgs_a.append((pt, pb))
            assert replaced_font, "AMITSE SimpleFont package (0x07) not found in HII package list!"
            updated_pkgs_cache[GUID_AMITSE] = (ri_a, de_a, fo_a, pg_a, rebuilt_pkgs_a, chg_a + 1, rev_a)

    if dry_run:
        return {"changed": len(all_changes), "changes": all_changes, "font_rebuilt": font_rebuilt, "new_buf": buf}

    # Rebuild modified PE modules
    for g in (GUID_AMITSE, GUID_SETUP, GUID_PLATFORM):
        if g not in updated_pkgs_cache:
            continue
        lbl = guid_to_label[g]
        ri, de_off, foff, pkg_guid, new_pkgs, mod_changed, _rev_map = updated_pkgs_cache[g]
        if mod_changed == 0:
            continue
        pe = locs[g]["info"]["pe"]
        # Sanity check x-UEFI-AMI untouched byte-for-byte
        if lbl in x_uefi_hashes_before:
            for pt, pb in new_pkgs:
                if pt == 0x04:
                    lang, _, _ = xb.parse_string_pkg(pb)
                    if lang == "x-UEFI-AMI":
                        assert pb == x_uefi_hashes_before[lbl], f"x-UEFI-AMI mutated in {lbl}!"
        new_pe, _mode = rebuild_pe_with_pkgs_fixed(pe, ri, de_off, foff, pkg_guid, new_pkgs)
        updated_pes[g] = new_pe

    # Repack FFS -> (nested FV) -> top-level FV
    fvs = xb.find_top_fvs(buf)
    outer_updates_by_fv: dict[int, dict[str, bytes]] = {}
    nested_updates_by_outer: dict[tuple[int, str], dict[str, bytes]] = {}
    nested_meta: dict[tuple[int, str], dict] = {}

    for g, new_pe in updated_pes.items():
        loc = locs[g]
        orig_guid_key = loc["file"]["guid"]
        new_ffs = xb.repack_ffs_pe(loc["file"]["raw"], loc["info"], new_pe)
        if not loc["nested"]:
            outer_updates_by_fv.setdefault(loc["fv_idx"], {})[orig_guid_key] = new_ffs
        else:
            key = (loc["fv_idx"], loc["outer_file"]["guid"])
            nested_updates_by_outer.setdefault(key, {})[orig_guid_key] = new_ffs
            nested_meta[key] = loc

    for (fv_idx, outer_guid), inner_map in nested_updates_by_outer.items():
        meta = nested_meta[(fv_idx, outer_guid)]
        new_nfv = repack_fv_bytes_aligned(meta["nfv"], inner_map)
        new_outer_ffs = xb.repack_nested_fv_ffs(meta["outer_file"]["raw"], meta["ninfo"], new_nfv)
        outer_updates_by_fv.setdefault(fv_idx, {})[outer_guid] = new_outer_ffs

    out = bytearray(buf)
    for fv_idx, fmap in outer_updates_by_fv.items():
        fv = fvs[fv_idx]
        # Prefer zero-relocation in-place PAD + FV tail append so unedited modules (incl. 17088572) never move
        used_in_place = False
        try:
            import uuid as _uuid
            import converge_roms as _cr
            trial = bytearray(out)
            for g_str, new_ffs in fmap.items():
                _cr.replace_or_relocate_ffs(trial, _uuid.UUID(g_str).bytes_le, new_ffs)
            _cr.normalize_fvs_pads_and_alignment(trial)
            out = trial
            used_in_place = True
        except Exception:
            used_in_place = False
        if not used_in_place:
            new_fv = repack_fv_bytes_aligned(fv, fmap)
            out[fv["off"] : fv["off"] + fv["len"]] = new_fv

    new_buf = bytes(out)

    # Hard post-write assertions: verify updated modules actually landed & x-UEFI-AMI untouched
    post_locs = find_module_locations(new_buf)
    for g in updated_pes:
        lbl = guid_to_label[g]
        assert g in post_locs, f"Post-write module missing: {lbl}"
        post_pe = post_locs[g]["info"]["pe"]
        _, _, _, _, post_pkgs = xb.parse_hii_pkglist(post_pe)
        for pt, pb in post_pkgs:
            if pt == 0x04:
                lang, _, smap = xb.parse_string_pkg(pb)
                if lang == "x-UEFI-AMI" and lbl in x_uefi_hashes_before:
                    assert pb == x_uefi_hashes_before[lbl], f"Post-write x-UEFI-AMI mutated in {lbl}!"
                if lang == "en-US":
                    rev_map = updated_pkgs_cache[g][6]
                    for sid, sv in smap.items():
                        rem = rewrite_string(
                            lbl,
                            sv,
                            s3_present,
                            is_dual_socket=is_dual_socket,
                            rev_lock_override=rev_map.get(sid),
                        )
                        assert rem is None, f"Post-write rewrite still pending in {lbl} sid={sid}: {sv!r}"

    return {
        "changed": len(all_changes),
        "changes": all_changes,
        "font_rebuilt": font_rebuilt,
        "new_buf": new_buf,
    }


def process_board(bdir: pathlib.Path, dry_run: bool) -> dict:
    bj = json.loads((bdir / "board.json").read_text(encoding="utf-8"))
    variants = bj.get("variants", [])
    is_dual_socket = int(bj.get("sockets", 1)) >= 2

    # Group full ROMs with their bios_8m counterparts so each unique BIOS slice is processed once
    by_name = {v["name"]: v for v in variants}
    handled_8m: set[str] = set()
    board_report = {"board": bdir.name, "files": [], "total_changed": 0, "font_rebuilt": False, "errors": []}

    for v in variants:
        vname = v["name"]
        if not vname.endswith(".ROM"):
            continue
        rom_path = bdir / vname
        if not rom_path.exists():
            continue
        rom_raw = rom_path.read_bytes()
        boff = v.get("biosOffset")
        bsize = v.get("biosSize")
        if boff is None or bsize is None:
            boff = len(rom_raw) - 0x800000
            bsize = 0x800000
        bios_slice = rom_raw[boff : boff + bsize]
        bname = v.get("biosName")
        bin_path = (bdir / bname) if bname else None
        if bin_path and bin_path.exists():
            bin_raw = bin_path.read_bytes()
            if bin_raw != bios_slice:
                board_report["errors"].append(f"{vname}[{hex(boff)}:] != {bname}")
                continue
            handled_8m.add(bname)

        try:
            res = sanitize_bios_buf(bios_slice, dry_run=dry_run, is_dual_socket=is_dual_socket)
        except Exception as e:
            board_report["errors"].append(f"{vname}: {e}")
            continue

        board_report["total_changed"] += res["changed"]
        if res["font_rebuilt"]:
            board_report["font_rebuilt"] = True
        board_report["files"].append(
            {"file": vname, "bios": bname, "changed": res["changed"], "font_rebuilt": res["font_rebuilt"]}
        )

        if not dry_run and res["changed"] > 0:
            new_slice = res["new_buf"]
            assert len(new_slice) == len(bios_slice), f"BIOS slice length changed on {vname}!"
            new_rom = rom_raw[:boff] + new_slice + rom_raw[boff + bsize :]
            rom_path.write_bytes(new_rom)
            if bin_path and bin_path.exists():
                bin_path.write_bytes(new_slice)

    # Also handle any standalone *_8M.bin not paired with a .ROM
    for v in variants:
        vname = v["name"]
        if vname.endswith("_8M.bin") and vname not in handled_8m:
            p = bdir / vname
            if not p.exists():
                continue
            raw = p.read_bytes()
            try:
                res = sanitize_bios_buf(raw, dry_run=dry_run, is_dual_socket=is_dual_socket)
            except Exception as e:
                board_report["errors"].append(f"{vname}: {e}")
                continue
            board_report["total_changed"] += res["changed"]
            if res["font_rebuilt"]:
                board_report["font_rebuilt"] = True
            board_report["files"].append({"file": vname, "changed": res["changed"], "font_rebuilt": res["font_rebuilt"]})
            if not dry_run and res["changed"] > 0:
                p.write_bytes(res["new_buf"])

    return board_report


def main() -> int:
    parser = argparse.ArgumentParser(description="Clean outdated [本固件] / 默认设为 help text across SnowMod ROMs")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    parser.add_argument("--board", default=None, help="Optional single board directory name")
    args = parser.parse_args()

    bdirs = sorted([d for d in ROOT.iterdir() if d.is_dir() and (d / "board.json").exists()], key=lambda p: p.name)
    if args.board:
        bdirs = [d for d in bdirs if d.name == args.board]
        if not bdirs:
            print(f"Board not found: {args.board}", file=sys.stderr)
            return 1

    touched_boards = 0
    total_changes = 0
    font_rebuilds = 0
    total_errors = 0

    for bdir in bdirs:
        rep = process_board(bdir, dry_run=args.dry_run)
        if rep["errors"]:
            total_errors += len(rep["errors"])
            print(f"[ERR ] {rep['board']}: {rep['errors']}")
            continue
        if rep["total_changed"] > 0:
            touched_boards += 1
            total_changes += rep["total_changed"]
            if rep["font_rebuilt"]:
                font_rebuilds += 1
            fsum = ", ".join(
                f"{f['file']}({f['changed']}{'+FONT' if f['font_rebuilt'] else ''})"
                for f in rep["files"]
                if f["changed"] > 0
            )
            tag = "DRY " if args.dry_run else "DONE"
            print(f"[{tag}] {rep['board']}: {fsum}")
        else:
            print(f"[SKIP] {rep['board']}: 0 outdated strings")

    print(
        f"\nSummary ({'dry-run' if args.dry_run else 'apply'}): "
        f"boards_touched={touched_boards}/{len(bdirs)}, "
        f"string_replacements={total_changes}, "
        f"font_rebuilds={font_rebuilds}, "
        f"errors={total_errors}"
    )
    return 0 if total_errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
