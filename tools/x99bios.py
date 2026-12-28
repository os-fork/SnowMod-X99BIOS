#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Universal AMI Aptio V X99 BIOS Chinese Localization Engine
Supports:
  - inspect <rom>                  : Scan FVs (flat & nested LZMA FVs), HII modules, font & glossary coverage
  - extract <rom> --out <json>     : Export board-specific untranslated EN strings with module/form context
  - build   <rom> --out <out.rom>  : Localize directly from stock EN BIOS + auto-build SimSun 16px SimpleFont
  - verify  <stock> <localized>    : Full binary, FV/FFS/LZMA, PE, format-spec, 0-missing-glyph & dirty-term check
"""

import argparse
import ctypes
import hashlib
import json
import lzma
import os
import re
import struct
import sys
import uuid
from collections import defaultdict

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _resolve_asset(*rel_parts):
    candidates = [
        os.path.join(SKILL_DIR, *rel_parts),
        os.path.join(os.path.dirname(SKILL_DIR), '.agents', 'skills', 'x99-bios-mod', *rel_parts),
        os.path.join(os.path.expanduser('~'), '.gemini', 'config', 'skills', 'x99-bios-mod', *rel_parts),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return candidates[0]


DEFAULT_GLOSSARY = _resolve_asset('references', 'x99_glossary.json')
DEFAULT_NARROW_FONT = _resolve_asset('resources', 'narrow_font_8x19.bin')

u16 = lambda d, o: struct.unpack_from('<H', d, o)[0]
u24 = lambda d, o: d[o] | (d[o + 1] << 8) | (d[o + 2] << 16)
u32 = lambda d, o: struct.unpack_from('<I', d, o)[0]
u64 = lambda d, o: struct.unpack_from('<Q', d, o)[0]

LZMA_GUID_LE = uuid.UUID('ee4e5898-3914-4259-9d6e-dc7bd79403cf').bytes_le
AMITSE_KNOWN_GUID = 'b1da0adf-4f77-4070-a88e-bffe1c60529a'
SETUP_KNOWN_GUID = '899407d7-99fe-43d8-9a21-79ec328cac21'
PLATFORM_KNOWN_GUID = 'abbce13d-e25a-4d9f-a1f9-2f7710786892'

DIRTY_BLACKLIST = [
    '邮箱', '插值', '融合值', '融合 TDP', 'CSM（CSM）', 'CSM (CSM)', 'CSM(CSM)',
    '驱动健康', '极限版', '极限启用', '延迟负值', '对接支持', '相位切除', '机会性',
    '周转时间', '分辨率模式', '非 posted', '单秩', '双秩', '三秩', '的秩', '上的秩',
    '秩备用', '秩交错', '秩倍增', '秩裕量', '秩边距', '秩启用', '通过断言',
    '英特尔参考代码设置', '启动覆盖', 'S3 视频重发', '摆动速率', '粘性暂存', '调试钩子',
    '减法解码', '热监控', '热配置', '热设置', '热设备', '巡检清理', '按需清理',
    '交错上电启动', '毒化数据包', '系统毒化', 'DDL 复位', '双列直插', '高级可编程中断',
    '管理引擎 BIOS', '直接媒体接口', '输入/输出加速', '主机嵌入式控制器',
]


# ============================================================================
# 1. LZMA & UEFI FV / FFS Container Helpers (Flat + Nested Compressed FV)
# ============================================================================
def lzma_decompress_uefi(pay):
    if len(pay) < 13:
        raise ValueError('LZMA payload too short')
    prop = pay[0]
    lc = prop % 9
    rem = prop // 9
    lp = rem % 5
    pb = rem // 5
    dict_size = u32(pay, 1)
    uncomp_size = u64(pay, 5)
    filt = [{'id': lzma.FILTER_LZMA1, 'dict_size': dict_size, 'lc': lc, 'lp': lp, 'pb': pb}]
    dec = lzma.LZMADecompressor(format=lzma.FORMAT_RAW, filters=filt)
    if uncomp_size != 0xFFFFFFFFFFFFFFFF:
        out = dec.decompress(pay[13:], max_length=uncomp_size)
        if len(out) != uncomp_size:
            raise ValueError(f'LZMA size mismatch: got {len(out)}, hdr {uncomp_size}')
    else:
        out = dec.decompress(pay[13:])
    return out, (prop, dict_size, lc, lp, pb)


def lzma_compress_uefi(data, params=None):
    if params is None:
        prop, dict_size, lc, lp, pb = 0x5D, 0x01000000, 3, 0, 2
    else:
        prop, dict_size, lc, lp, pb = params
    filt = [{
        'id': lzma.FILTER_LZMA1,
        'dict_size': dict_size,
        'lc': lc, 'lp': lp, 'pb': pb,
        'mode': lzma.MODE_NORMAL,
        'nice_len': 64,
        'mf': lzma.MF_BT4,
    }]
    raw = lzma.compress(data, format=lzma.FORMAT_RAW, filters=filt)
    out = bytes([prop]) + struct.pack('<IQ', dict_size, len(data)) + raw
    check, _ = lzma_decompress_uefi(out)
    assert check == data, 'LZMA round-trip verification failed!'
    return out


def ffs_hdr_checksum(h):
    s = sum(h[i] for i in range(24) if i not in (0x10, 0x11, 0x17))
    return (0x100 - (s & 0xFF)) & 0xFF


def ffs_data_checksum(raw):
    # Only compute if FFS_ATTRIB_CHECKSUM (0x40) is set at offset 0x13; else AMI uses 0xAA
    if raw[0x13] & 0x40:
        s = sum(raw[24:]) & 0xFF
        return (0x100 - s) & 0xFF
    return 0xAA


def fv_first_ffs_rel(buf, off):
    hlen = u16(buf, off + 0x30)
    ext_off = u16(buf, off + 0x34)
    if ext_off:
        ext_sz = u32(buf, off + ext_off + 16)
        return (ext_off + ext_sz + 7) & ~7
    return hlen


def parse_fv(buf, off):
    if off + 0x48 > len(buf) or buf[off + 0x28:off + 0x2C] != b'_FVH':
        raise ValueError(f'Invalid FV header at {hex(off)}')
    length = u64(buf, off + 0x20)
    if length == 0 or off + length > len(buf):
        raise ValueError(f'Invalid FV length {hex(length)} at {hex(off)}')
    first_rel = fv_first_ffs_rel(buf, off)
    files = []
    o = off + first_rel
    end = off + length
    while o + 24 <= end:
        nm = buf[o:o + 16]
        if nm == b'\xff' * 16:
            if buf[o + 0x12] == 0xF0 and buf[o + 0x17] in (0xF8, 0xFC) and 24 <= u24(buf, o + 0x14) <= end - o:
                fsz = u24(buf, o + 0x14)
                files.append({
                    'off': o,
                    'rel_off': o - off,
                    'size': fsz,
                    'type': buf[o + 0x12],
                    'guid': str(uuid.UUID(bytes_le=bytes(nm))),
                    'raw': bytes(buf[o:o + fsz]),
                })
                o = (o + fsz + 7) & ~7
                continue
            o += 8
            continue
        if nm == b'\x00' * 16:
            o += 8
            continue
        fsz = u24(buf, o + 0x14)
        if fsz < 24 or o + fsz > end:
            break
        files.append({
            'off': o,
            'rel_off': o - off,
            'size': fsz,
            'type': buf[o + 0x12],
            'guid': str(uuid.UUID(bytes_le=bytes(nm))),
            'raw': bytes(buf[o:o + fsz]),
        })
        o = (o + fsz + 7) & ~7
    return {
        'off': off,
        'len': length,
        'first_rel': first_rel,
        'hdr_bytes': bytes(buf[off:off + first_rel]),
        'files': files,
    }


def find_top_fvs(rom):
    fvs = []
    pos = 0
    while True:
        idx = rom.find(b'_FVH', pos)
        if idx < 0:
            break
        fv_off = idx - 0x28
        pos = idx + 4
        if fv_off < 0:
            continue
        try:
            fv = parse_fv(rom, fv_off)
            # Avoid overlapping false hits inside already-parsed FV
            if any(prev['off'] <= fv_off < prev['off'] + prev['len'] for prev in fvs):
                continue
            fvs.append(fv)
        except Exception:
            continue
    return fvs


def parse_sections(buf, start=0, end=None):
    if end is None:
        end = len(buf)
    secs = []
    o = start
    while o + 4 <= end:
        sz = u24(buf, o)
        tp = buf[o + 3]
        if sz == 0xFFFFFF and o + 8 <= end:
            # Extended section header (rare)
            sz = u32(buf, o + 4)
            hdr_len = 8
        else:
            hdr_len = 4
        if sz < hdr_len or o + sz > end:
            break
        secs.append({'type': tp, 'hdr_len': hdr_len, 'raw': bytes(buf[o:o + sz]), 'data': bytes(buf[o + hdr_len:o + sz])})
        o = (o + sz + 3) & ~3
    return secs


def build_sections(sec_list):
    """sec_list: list of (type_byte, data_bytes)"""
    out = bytearray()
    for idx, (tp, dat) in enumerate(sec_list):
        sz = 4 + len(dat)
        if sz >= 0xFFFFFF:
            out += bytes([0xFF, 0xFF, 0xFF, tp]) + struct.pack('<I', 8 + len(dat)) + dat
        else:
            out += bytes([sz & 0xFF, (sz >> 8) & 0xFF, (sz >> 16) & 0xFF, tp]) + dat
        if idx < len(sec_list) - 1:
            out += b'\x00' * ((-len(out)) & 3)
    return bytes(out)


def rebuild_ffs(orig_raw, new_body):
    newraw = bytearray(orig_raw[:24]) + bytearray(new_body)
    sz = len(newraw)
    assert sz < 0x1000000, f'FFS exceeds 16MB limit: {hex(sz)}'
    newraw[0x14] = sz & 0xFF
    newraw[0x15] = (sz >> 8) & 0xFF
    newraw[0x16] = (sz >> 16) & 0xFF
    newraw[0x10] = 0
    newraw[0x11] = ffs_data_checksum(newraw)
    newraw[0x17] = orig_raw[0x17]
    newraw[0x10] = ffs_hdr_checksum(newraw[:24])
    return bytes(newraw)


def unpack_ffs_pe_info(raw):
    """Extract PE from either LZMA GUID-defined section or uncompressed PE32 section."""
    top_secs = parse_sections(raw, 24, len(raw))
    # Case A: Direct PE32 section (uncompressed FFS)
    pe_idx = -1
    ui_name = ''
    for i, s in enumerate(top_secs):
        if s['type'] == 0x10:
            pe_idx = i
        elif s['type'] == 0x15:
            ui_name = s['data'].decode('utf-16le', 'ignore').rstrip('\x00')
    if pe_idx >= 0:
        return {
            'compressed': False,
            'top_secs': top_secs,
            'pe_idx': pe_idx,
            'pe': top_secs[pe_idx]['data'],
            'ui_name': ui_name,
        }
    # Case B: GUID_DEFINED LZMA section (0x02)
    for g_idx, s in enumerate(top_secs):
        if s['type'] == 0x02 and len(s['raw']) >= 24 and s['raw'][4:20] == LZMA_GUID_LE:
            data_off = u16(s['raw'], 20)
            try:
                inner, lz_params = lzma_decompress_uefi(s['raw'][data_off:])
            except Exception:
                continue
            inner_secs = parse_sections(inner, 0, len(inner))
            p_i = -1
            ui = ''
            for j, isec in enumerate(inner_secs):
                if isec['type'] == 0x10:
                    p_i = j
                elif isec['type'] == 0x15:
                    ui = isec['data'].decode('utf-16le', 'ignore').rstrip('\x00')
            if p_i >= 0:
                return {
                    'compressed': True,
                    'top_secs': top_secs,
                    'guid_sec_idx': g_idx,
                    'guid_hdr': s['raw'][:data_off],
                    'lz_params': lz_params,
                    'inner_secs': inner_secs,
                    'pe_idx': p_i,
                    'pe': inner_secs[p_i]['data'],
                    'ui_name': ui,
                }
    return None


def repack_ffs_pe(orig_raw, info, new_pe):
    if not info['compressed']:
        sec_pairs = [(s['type'], new_pe if i == info['pe_idx'] else s['data']) for i, s in enumerate(info['top_secs'])]
        return rebuild_ffs(orig_raw, build_sections(sec_pairs))
    inner_pairs = [(s['type'], new_pe if i == info['pe_idx'] else s['data']) for i, s in enumerate(info['inner_secs'])]
    new_inner = build_sections(inner_pairs)
    new_pay = lzma_compress_uefi(new_inner, info['lz_params'])
    gh = bytearray(info['guid_hdr'])
    new_g_sz = len(gh) + len(new_pay)
    gh[0] = new_g_sz & 0xFF
    gh[1] = (new_g_sz >> 8) & 0xFF
    gh[2] = (new_g_sz >> 16) & 0xFF
    new_guid_data = bytes(gh[4:]) + new_pay
    top_pairs = [
        (s['type'], new_guid_data if i == info['guid_sec_idx'] else s['data'])
        for i, s in enumerate(info['top_secs'])
    ]
    return rebuild_ffs(orig_raw, build_sections(top_pairs))


def find_nested_fv_in_ffs(raw):
    """Detect if an FFS wraps a nested compressed or uncompressed FV_IMAGE (section 0x17)."""
    top_secs = parse_sections(raw, 24, len(raw))
    for i, s in enumerate(top_secs):
        if s['type'] == 0x17 and len(s['data']) >= 0x48 and s['data'][0x28:0x2C] == b'_FVH':
            return {'compressed': False, 'top_secs': top_secs, 'fv_sec_idx': i, 'fv_bytes': s['data']}
        if s['type'] == 0x02 and len(s['raw']) >= 24 and s['raw'][4:20] == LZMA_GUID_LE:
            data_off = u16(s['raw'], 20)
            try:
                inner, lz_params = lzma_decompress_uefi(s['raw'][data_off:])
            except Exception:
                continue
            inner_secs = parse_sections(inner, 0, len(inner))
            for j, isec in enumerate(inner_secs):
                if isec['type'] == 0x17 and len(isec['data']) >= 0x48 and isec['data'][0x28:0x2C] == b'_FVH':
                    return {
                        'compressed': True,
                        'top_secs': top_secs,
                        'guid_sec_idx': i,
                        'guid_hdr': s['raw'][:data_off],
                        'lz_params': lz_params,
                        'inner_secs': inner_secs,
                        'fv_sec_idx': j,
                        'fv_bytes': isec['data'],
                    }
    return None


def repack_nested_fv_ffs(orig_raw, ninfo, new_fv_bytes):
    if not ninfo['compressed']:
        pairs = [(s['type'], new_fv_bytes if i == ninfo['fv_sec_idx'] else s['data']) for i, s in enumerate(ninfo['top_secs'])]
        return rebuild_ffs(orig_raw, build_sections(pairs))
    inner_pairs = [(s['type'], new_fv_bytes if i == ninfo['fv_sec_idx'] else s['data']) for i, s in enumerate(ninfo['inner_secs'])]
    new_inner = build_sections(inner_pairs)
    new_pay = lzma_compress_uefi(new_inner, ninfo['lz_params'])
    gh = bytearray(ninfo['guid_hdr'])
    new_g_sz = len(gh) + len(new_pay)
    gh[0] = new_g_sz & 0xFF
    gh[1] = (new_g_sz >> 8) & 0xFF
    gh[2] = (new_g_sz >> 16) & 0xFF
    new_guid_data = bytes(gh[4:]) + new_pay
    top_pairs = [
        (s['type'], new_guid_data if i == ninfo['guid_sec_idx'] else s['data'])
        for i, s in enumerate(ninfo['top_secs'])
    ]
    return rebuild_ffs(orig_raw, build_sections(top_pairs))


def repack_fv_bytes(fv, updated_by_guid):
    out = bytearray(fv['hdr_bytes'])
    for f in fv['files']:
        blob = updated_by_guid.get(f['guid'], f['raw'])
        out += blob
        out += b'\xff' * ((-len(blob)) & 7)
    if len(out) > fv['len']:
        raise RuntimeError(f'FV at {hex(fv["off"])} overflowed: {hex(len(out))} > {hex(fv["len"])}')
    out += b'\xff' * (fv['len'] - len(out))
    return bytes(out)


# ============================================================================
# 2. PE / HII Package List / String / IFR / SimpleFont Engine
# ============================================================================
def pe_checksum(pe_bytes):
    e_lfanew = u32(pe_bytes, 0x3C)
    ck_off = e_lfanew + 24 + 64
    total = 0
    ln = len(pe_bytes)
    for i in range(0, ln, 2):
        if i == ck_off or i == ck_off + 2:
            continue
        w = pe_bytes[i] | ((pe_bytes[i + 1] if i + 1 < ln else 0) << 8)
        total += w
        total = (total & 0xFFFF) + (total >> 16)
    total = (total & 0xFFFF) + (total >> 16)
    return total + ln


def get_rsrc_info(pe):
    if len(pe) < 0x80 or pe[:2] != b'MZ':
        raise ValueError('Not a PE image')
    e_lfanew = u32(pe, 0x3C)
    if pe[e_lfanew:e_lfanew + 4] != b'PE\x00\x00':
        raise ValueError('Missing PE signature')
    num_sec = u16(pe, e_lfanew + 6)
    opt_sz = u16(pe, e_lfanew + 20)
    magic = u16(pe, e_lfanew + 24)
    dd_off = e_lfanew + 24 + (112 if magic == 0x20B else 96)
    sec_tbl = e_lfanew + 24 + opt_sz
    for idx in range(num_sec):
        off = sec_tbl + idx * 40
        sh = pe[off:off + 40]
        if sh[:5] == b'.rsrc':
            vs, va, rs, rp = struct.unpack_from('<IIII', sh, 8)
            return {
                'idx': idx, 'sh_off': off, 'vs': vs, 'va': va, 'rs': rs, 'rp': rp,
                'e_lfanew': e_lfanew, 'num_sec': num_sec, 'sec_tbl': sec_tbl,
                'magic': magic, 'dd_off': dd_off,
            }
    raise ValueError('No .rsrc section')


def parse_hii_pkglist(pe):
    ri = get_rsrc_info(pe)
    rsrc = pe[ri['rp']:ri['rp'] + ri['rs']]
    entries = []

    def walk(off, depth=0):
        if off + 16 > len(rsrc) or depth > 6:
            return
        n_named, n_id = struct.unpack_from('<HH', rsrc, off + 12)
        for i in range(n_named + n_id):
            if off + 16 + (i + 1) * 8 > len(rsrc):
                break
            _, doff = struct.unpack_from('<II', rsrc, off + 16 + i * 8)
            if doff & 0x80000000:
                walk(doff & 0x7FFFFFFF, depth + 1)
            else:
                entries.append(doff)

    walk(0)
    for de_off in entries:
        if de_off + 16 > len(rsrc):
            continue
        rva, de_sz, _, _ = struct.unpack_from('<IIII', rsrc, de_off)
        foff = rva - ri['va']
        if foff < 0 or foff + de_sz > len(rsrc) or de_sz < 24:
            continue
        blob = rsrc[foff:foff + de_sz]
        pkg_guid = blob[:16]
        pkg_list_len = u32(blob, 16)
        if pkg_list_len < 24 or pkg_list_len > de_sz:
            continue
        pkgs = []
        p = 20
        ok = False
        while p + 4 <= pkg_list_len:
            ph = u32(blob, p)
            pl = ph & 0xFFFFFF
            pt = ph >> 24
            if pl < 4 or p + pl > pkg_list_len:
                break
            pkgs.append((pt, bytes(blob[p:p + pl])))
            p += pl
            if pt == 0xDF:
                ok = True
                break
        if ok and any(pt in (0x02, 0x04, 0x07) for pt, _ in pkgs):
            return ri, de_off, foff, pkg_guid, pkgs
    raise ValueError('No HII package list in .rsrc')


def parse_string_pkg(pkg_bytes):
    hdr_sz = u32(pkg_bytes, 4)
    lang = pkg_bytes[0x2E:hdr_sz].split(b'\x00')[0].decode('latin1', 'ignore')
    so = hdr_sz
    sid = 1
    end_s = len(pkg_bytes)
    smap = {}
    while so < end_s:
        bt = pkg_bytes[so]
        if bt == 0x00:
            break
        elif bt == 0x14:
            z = so + 1
            while z + 1 < end_s and pkg_bytes[z:z + 2] != b'\x00\x00':
                z += 2
            smap[sid] = pkg_bytes[so + 1:z].decode('utf-16le', 'ignore')
            sid += 1
            so = z + 2
        elif bt == 0x16:
            sid += 1
            so += 1
        elif bt == 0x21:
            sid += u16(pkg_bytes, so + 1)
            so += 3
        elif bt == 0x22:
            sid += pkg_bytes[so + 1]
            so += 2
        elif bt == 0x10:
            z = pkg_bytes.find(b'\x00', so + 1)
            smap[sid] = pkg_bytes[so + 1:z].decode('latin1', 'ignore')
            sid += 1
            so = z + 1
        elif bt == 0x15:
            # SIBT_STRINGS_UCS2: UINT16 count + count UCS2 strings
            cnt = u16(pkg_bytes, so + 1)
            so += 3
            for _ in range(cnt):
                z = so
                while z + 1 < end_s and pkg_bytes[z:z + 2] != b'\x00\x00':
                    z += 2
                smap[sid] = pkg_bytes[so:z].decode('utf-16le', 'ignore')
                sid += 1
                so = z + 2
        else:
            raise RuntimeError(f'Unsupported HII SBT {hex(bt)} at {hex(so)}')
    return lang, bytes(pkg_bytes[:hdr_sz]), smap


def build_string_pkg(orig_hdr, smap):
    max_sid = max(smap.keys()) if smap else 0
    body = bytearray()
    cur = 1
    while cur <= max_sid:
        if cur not in smap:
            skip = 0
            while cur + skip <= max_sid and (cur + skip) not in smap:
                skip += 1
            if skip <= 255:
                body += bytes([0x22, skip])
            else:
                body += b'\x21' + struct.pack('<H', skip)
            cur += skip
        else:
            body += b'\x14' + smap[cur].encode('utf-16le') + b'\x00\x00'
            cur += 1
    body += b'\x00'
    total = len(orig_hdr) + len(body)
    assert total < 0x1000000
    hdr = bytearray(orig_hdr)
    hdr[0] = total & 0xFF
    hdr[1] = (total >> 8) & 0xFF
    hdr[2] = (total >> 16) & 0xFF
    hdr[3] = 0x04
    out = bytes(hdr) + bytes(body)
    _, _, parsed = parse_string_pkg(out)
    assert parsed == smap, 'HII string package round-trip mismatch!'
    return out


def verify_relocs_before_rsrc(pe, ri, rel_rp, rel_vs):
    """Ensure no base relocation entry targets bytes inside or after .rsrc."""
    pos = rel_rp
    end = rel_rp + rel_vs
    while pos + 8 <= end:
        page_rva, blk_sz = struct.unpack_from('<II', pe, pos)
        if blk_sz < 8:
            break
        if page_rva >= ri['va']:
            raise RuntimeError(f'Relocation block targets RVA {hex(page_rva)} >= .rsrc VA {hex(ri["va"])}; refusing to shift .reloc!')
        pos += blk_sz


def rebuild_pe_with_pkgs(pe, ri, de_off, foff, pkg_guid, new_pkgs):
    pkg_body = b''.join(pb for _, pb in new_pkgs)
    new_list_len = 20 + len(pkg_body)
    new_blob = pkg_guid + struct.pack('<I', new_list_len) + pkg_body
    max_inplace = ri['rs'] - foff
    orig_ck = u32(pe, ri['e_lfanew'] + 24 + 64)

    if len(new_blob) <= max_inplace:
        new_pe = bytearray(pe)
        rsrc_base = ri['rp']
        new_pe[rsrc_base + foff:rsrc_base + foff + len(new_blob)] = new_blob
        new_pe[rsrc_base + foff + len(new_blob):rsrc_base + ri['rs']] = b'\x00' * (max_inplace - len(new_blob))
        struct.pack_into('<I', new_pe, rsrc_base + de_off + 4, len(new_blob))
        struct.pack_into('<I', new_pe, ri['sh_off'] + 8, foff + len(new_blob))
        if orig_ck:
            struct.pack_into('<I', new_pe, ri['e_lfanew'] + 24 + 64, pe_checksum(new_pe))
        return bytes(new_pe), f'in-place ({hex(len(new_blob))} <= {hex(max_inplace)})'

    # Expand .rsrc cleanly (supported when .rsrc is last section or immediately before .reloc)
    e_lfanew = ri['e_lfanew']
    sec_align = u32(pe, e_lfanew + 24 + 32)
    file_align = u32(pe, e_lfanew + 24 + 36)
    new_rsrc_vs = foff + len(new_blob)
    new_rsrc_rs = (new_rsrc_vs + file_align - 1) & ~(file_align - 1)
    old_rsrc_vspan = (max(ri['vs'], ri['rs']) + sec_align - 1) & ~(sec_align - 1)
    new_rsrc_vspan = (new_rsrc_vs + sec_align - 1) & ~(sec_align - 1)
    va_delta = new_rsrc_vspan - old_rsrc_vspan
    rp_delta = new_rsrc_rs - ri['rs']

    rsrc_hdr = bytearray(pe[ri['rp']:ri['rp'] + foff])
    struct.pack_into('<I', rsrc_hdr, de_off + 4, len(new_blob))
    new_rsrc_data = bytes(rsrc_hdr) + new_blob + b'\x00' * (new_rsrc_rs - new_rsrc_vs)

    if ri['idx'] == ri['num_sec'] - 1:
        out_pe = bytearray(pe[:ri['rp']]) + new_rsrc_data
    elif ri['idx'] == ri['num_sec'] - 2:
        reloc_sh = ri['sec_tbl'] + (ri['idx'] + 1) * 40
        rel_name = pe[reloc_sh:reloc_sh + 6]
        assert rel_name == b'.reloc', f'Section after .rsrc is {rel_name!r}, not .reloc!'
        rel_vs, rel_va, rel_rs, rel_rp = struct.unpack_from('<IIII', pe, reloc_sh + 8)
        verify_relocs_before_rsrc(pe, ri, rel_rp, rel_vs)
        out_pe = bytearray(pe[:ri['rp']]) + new_rsrc_data + bytearray(pe[rel_rp:])
        struct.pack_into('<II', out_pe, reloc_sh + 8, rel_vs, rel_va + va_delta)
        struct.pack_into('<II', out_pe, reloc_sh + 16, rel_rs, rel_rp + rp_delta)
        dd5_rva, _ = struct.unpack_from('<II', pe, ri['dd_off'] + 5 * 8)
        if dd5_rva == rel_va:
            struct.pack_into('<I', out_pe, ri['dd_off'] + 5 * 8, rel_va + va_delta)
    else:
        raise RuntimeError(f'.rsrc is section {ri["idx"]}/{ri["num_sec"]}; cannot safely expand')

    struct.pack_into('<II', out_pe, ri['sh_off'] + 8, new_rsrc_vs, ri['va'])
    struct.pack_into('<II', out_pe, ri['sh_off'] + 16, new_rsrc_rs, ri['rp'])
    old_sz_img = u32(pe, e_lfanew + 24 + 56)
    struct.pack_into('<I', out_pe, e_lfanew + 24 + 56, old_sz_img + va_delta)
    if orig_ck:
        struct.pack_into('<I', out_pe, e_lfanew + 24 + 64, pe_checksum(out_pe))
    return bytes(out_pe), f'expanded (+{hex(rp_delta)} bytes, new_blob={hex(len(new_blob))})'


def collect_ifr_roles(pkgs, stock_smap):
    titles, subtitles, prompts, opts, helps = set(), set(), set(), set(), set()
    help_to_prompts = defaultdict(set)
    sid_form = {}
    for pt, pb in pkgs:
        if pt != 0x02:
            continue
        fb = pb[4:]
        q = 0
        cur_form = ''
        while q + 2 <= len(fb):
            op = fb[q]
            ln = fb[q + 1] & 0x7F
            if ln < 2 or q + ln > len(fb):
                break
            rr = fb[q:q + ln]
            if op == 0x01 and ln >= 6:
                t = u16(rr, 4)
                titles.add(t)
                cur_form = stock_smap.get(t, f'Form#{t}').strip()
            elif op == 0x02 and ln >= 6:
                p = u16(rr, 2)
                subtitles.add(p)
                sid_form.setdefault(p, cur_form)
            elif op == 0x0E and ln >= 22:
                t = u16(rr, 18)
                hid = u16(rr, 20)
                titles.add(t)
                cur_form = stock_smap.get(t, f'FormSet#{t}').strip()
                if hid:
                    helps.add(hid)
                    sid_form.setdefault(hid, cur_form)
                    if t in stock_smap:
                        help_to_prompts[hid].add(stock_smap[t].strip())
            elif op in (0x03, 0x05, 0x06, 0x07, 0x08, 0x0C, 0x0F, 0x1A, 0x1B, 0x1C, 0x23) and ln >= 6:
                pid, hid = u16(rr, 2), u16(rr, 4)
                prompts.add(pid)
                sid_form.setdefault(pid, cur_form)
                if hid:
                    helps.add(hid)
                    sid_form.setdefault(hid, cur_form)
                    en_p = stock_smap.get(pid, '').strip()
                    if en_p:
                        help_to_prompts[hid].add(en_p)
            elif op == 0x09 and ln >= 6:
                oid = u16(rr, 2)
                opts.add(oid)
                sid_form.setdefault(oid, cur_form)
            q += ln
    left_ids = titles | subtitles | prompts | opts
    return left_ids, helps, help_to_prompts, sid_form


# ============================================================================
# 3. Windows GDI SimSun 16px 1bpp Glyph Renderer
# ============================================================================
class GdiSimSunRenderer:
    def __init__(self):
        if sys.platform != 'win32':
            raise RuntimeError('SimSun 16px GDI renderer requires Windows.')
        self.gdi32 = ctypes.windll.gdi32

        class BIH(ctypes.Structure):
            _fields_ = [
                ('biSize', ctypes.c_uint32), ('biWidth', ctypes.c_int32), ('biHeight', ctypes.c_int32),
                ('biPlanes', ctypes.c_uint16), ('biBitCount', ctypes.c_uint16), ('biCompression', ctypes.c_uint32),
                ('biSizeImage', ctypes.c_uint32), ('biXPelsPerMeter', ctypes.c_int32), ('biYPelsPerMeter', ctypes.c_int32),
                ('biClrUsed', ctypes.c_uint32), ('biClrImportant', ctypes.c_uint32),
            ]

        class BMI(ctypes.Structure):
            _fields_ = [('bmiHeader', BIH), ('bmiColors', ctypes.c_uint32 * 2)]

        self.hdc = self.gdi32.CreateCompatibleDC(0)
        bmi = BMI()
        bmi.bmiHeader.biSize = ctypes.sizeof(BIH)
        bmi.bmiHeader.biWidth = 16
        bmi.bmiHeader.biHeight = -19
        bmi.bmiHeader.biPlanes = 1
        bmi.bmiHeader.biBitCount = 1
        bmi.bmiColors[0] = 0x00000000
        bmi.bmiColors[1] = 0x00FFFFFF
        self.bits_ptr = ctypes.c_void_p()
        self.hbmp = self.gdi32.CreateDIBSection(self.hdc, ctypes.byref(bmi), 0, ctypes.byref(self.bits_ptr), None, 0)
        self.gdi32.SelectObject(self.hdc, self.hbmp)
        self.hfont = self.gdi32.CreateFontW(-16, 0, 0, 0, 400, 0, 0, 0, 134, 0, 0, 3, 0, 'SimSun')
        self.gdi32.SelectObject(self.hdc, self.hfont)
        self.gdi32.SetTextColor(self.hdc, 0x00FFFFFF)
        self.gdi32.SetBkColor(self.hdc, 0x00000000)

    def render_wide_glyph(self, ch):
        self.gdi32.PatBlt(self.hdc, 0, 0, 16, 19, 0x00000042)
        self.gdi32.TextOutW(self.hdc, 0, 0, ch, 1)
        buf = (ctypes.c_ubyte * (19 * 4)).from_address(self.bits_ptr.value)
        c1 = bytes(buf[r * 4] for r in range(19))
        c2 = bytes(buf[r * 4 + 1] for r in range(19))
        assert any(c1) or any(c2), f'Blank glyph rendered for {ch!r} (U+{ord(ch):04X})!'
        return struct.pack('<HB', ord(ch), 0) + c1 + c2 + b'\x00\x00\x00'


# ============================================================================
# 4. Module Discovery Across Flat & Nested FVs
# ============================================================================
def discover_hii_modules(rom, target_lang='en-US'):
    """
    Returns list of discovered HII modules with full location metadata:
      path = ('flat', fv_idx, guid) or ('nested', fv_idx, outer_guid, inner_guid)
    """
    top_fvs = find_top_fvs(rom)
    modules = []

    def inspect_ffs_entry(fv_idx, f, nested_outer=None):
        info = unpack_ffs_pe_info(f['raw'])
        if not info:
            return
        try:
            ri, de_off, foff, pkg_guid, pkgs = parse_hii_pkglist(info['pe'])
        except Exception:
            return
        en_idx = -1
        en_hdr = None
        en_smap = None
        font_idx = -1
        langs = []
        has_ifr = any(pt == 0x02 for pt, _ in pkgs)
        for idx, (pt, pb) in enumerate(pkgs):
            if pt == 0x04:
                lang, hdr, sm = parse_string_pkg(pb)
                langs.append((lang, len(sm)))
                if lang == target_lang:
                    en_idx = idx
                    en_hdr = hdr
                    en_smap = sm
            elif pt == 0x07:
                font_idx = idx
        if en_smap is None:
            return
        ui = info['ui_name']
        g = f['guid']
        is_amitse = (
            g == AMITSE_KNOWN_GUID
            or ui.lower() == 'amitse'
            or font_idx >= 0
            or any('Aptio Setup Utility' in v for v in en_smap.values())
        )
        role = 'amitse' if is_amitse else ('ifr' if has_ifr else 'other')
        modules.append({
            'fv_idx': fv_idx,
            'fv_off': top_fvs[fv_idx]['off'],
            'nested_outer': nested_outer,
            'guid': g,
            'ui_name': ui or g[:8],
            'role': role,
            'has_ifr': has_ifr,
            'has_font': font_idx >= 0,
            'font_idx': font_idx,
            'en_idx': en_idx,
            'en_hdr': en_hdr,
            'en_smap': en_smap,
            'langs': langs,
            'ffs_raw': f['raw'],
            'pe_info': info,
            'rsrc_tuple': (ri, de_off, foff, pkg_guid, pkgs),
        })

    for fv_idx, fv in enumerate(top_fvs):
        for f in fv['files']:
            inspect_ffs_entry(fv_idx, f, nested_outer=None)
            ninfo = find_nested_fv_in_ffs(f['raw'])
            if ninfo:
                try:
                    inner_fv = parse_fv(ninfo['fv_bytes'], 0)
                except Exception:
                    continue
                for inf in inner_fv['files']:
                    inspect_ffs_entry(fv_idx, inf, nested_outer=f['guid'])

    return top_fvs, modules


def is_translatable_english(s):
    """Return True if string has meaningful English prose/label worth translating (not pure hex/IO/version/number)."""
    st = s.strip()
    if not st or len(st) <= 1:
        return False
    if not re.search(r'[A-Za-z]{2,}', st):
        return False
    # Skip pure punctuation, hex values, IO/IRQ strings, single acronyms, format-only tokens
    if re.fullmatch(r'[-=_.*+:/\\|()\[\]{}0-9\s%sdxXucplhMGBKHzV°]+', st):
        return False
    if re.match(r'^IO=[0-9A-Fa-f]+h;', st):
        return False
    if re.fullmatch(r'[A-Z0-9_/\-+:.#()]{2,14}', st) and ' ' not in st:
        # Single technical token/acronym like "NVMe", "VCCIN", "SATA", "USB", "N/A", "T1", "PWM1(%)"
        if st not in ('Main', 'Boot', 'Exit', 'Auto', 'Manual', 'Enable', 'Disable', 'Enabled', 'Disabled', 'Default', 'Standard', 'Custom', 'Normal', 'Force', 'On', 'Off', 'Yes', 'No', 'Ok', 'Cancel', 'Error', 'Warning', 'Setup', 'Security', 'Advanced', 'Chipset', 'Processor', 'Uncore', 'Network', 'Storage', 'Video', 'Floppy', 'Memory', 'Second', 'Minute', 'Active', 'Mixed', 'User', 'Administrator'):
            return False
    return True


def normalize_en_prompt(en):
    s = en.strip()
    s = s.replace('Interation', 'Iteration').replace('Bewtee', 'Between').replace('Sytem', 'System').replace('Reseved', 'Reserved')
    s = re.sub(r'\s{2,}', ' ', s)
    s = re.sub(r'%[0-9.\-*]*[sdxXucp]', 'N', s)
    return s


def make_shared_en_header(en_list):
    cleaned = sorted(set(normalize_en_prompt(x) for x in en_list if x.strip()))
    if not cleaned:
        return ''
    if len(cleaned) == 1:
        return cleaned[0]
    normed = set(re.sub(r'\b\d+\b', 'N', x) for x in cleaned)
    if len(normed) == 1:
        return next(iter(normed))
    normed2 = set(re.sub(r'#\d+', '#N', x) for x in cleaned)
    if len(normed2) == 1:
        return next(iter(normed2))
    if len(cleaned) == 2:
        comb = f'{cleaned[0]} / {cleaned[1]}'
        if len(comb) <= 44:
            return comb
    return ''


def translate_patterned_help(en_stripped):
    m = re.match(r'^(\d+)-Core Ratio Limit with range 0 to 255\.', en_stripped)
    if m:
        n = int(m.group(1))
        if n == 1:
            return '1 核负载睿频倍频上限（范围 0-255，下限因 CPU 而异），必须大于或等于多核倍频上限。'
        return f'{n} 核负载睿频倍频上限（范围 0-255，下限因 CPU 而异），必须小于或等于 1 核倍频上限。'
    m = re.match(r'^Enable/Disable Ranks On Socket (\d+) Channel (\d+), possible values from 0 to 255$', en_stripped)
    if m:
        return f'启用或禁用 CPU 插槽 {m.group(1)} 通道 {m.group(2)} 上的内存 Rank 位掩码（范围 0-255）。'
    m = re.match(r'^PCI Express Root Port (\d+) Settings$', en_stripped)
    if m:
        return f'PCIe 根端口 {m.group(1)} 相关参数设置。'
    m = re.match(r'^CPU (\d+) QPI Port (\d+) Configuration$', en_stripped)
    if m:
        return f'CPU {m.group(1)} 的 QPI 互连端口 {m.group(2)} 参数配置。'
    m = re.match(r'^CPU (\d+) Configuration\r?\nSilk Screen Equivalent->CPU (\d+)$', en_stripped)
    if m:
        return f'CPU {m.group(1)} 配置（对应主板丝印标号 CPU {m.group(2)}）。'
    return None


def translate_patterned_left(en_stripped):
    m = re.match(r'^Socket (\d+) Channel (\d+) Rank Enable BitMask$', en_stripped)
    if m:
        return f'插槽 {m.group(1)} 通道 {m.group(2)} Rank 启用掩码'
    m = re.match(r'^PCI Express Root Port (\d+)$', en_stripped)
    if m:
        return f'PCIe 根端口 {m.group(1)}'
    m = re.match(r'^(\d+)-Core Ratio Limit$', en_stripped)
    if m:
        return f'{m.group(1)} 核倍频限制'
    m = re.match(r'^CPU (\d+) QPI Port (\d+)$', en_stripped)
    if m:
        return f'CPU {m.group(1)} QPI 端口 {m.group(2)}'
    m = re.match(r'^USB 3\.0 Port #(\d+) Disable$', en_stripped)
    if m:
        return f'USB 3.0 端口 #{m.group(1)} 禁用'
    m = re.match(r'^USB 2\.0 Port #(\d+) Disable$', en_stripped)
    if m:
        return f'USB 2.0 端口 #{m.group(1)} 禁用'
    m = re.match(r'^IOAT Function (\d+) Items$', en_stripped)
    if m:
        return f'IOAT 功能 {m.group(1)} 项'
    return None


def load_merged_glossary(glossary_path, overrides_path=None):
    g = json.load(open(glossary_path, encoding='utf-8'))
    merged = {
        'amitse_exact': dict(g.get('amitse_exact', {})),
        'left_exact': dict(g.get('left_exact', {})),
        'help_exact': dict(g.get('help_exact', {})),
    }
    if overrides_path:
        ov = json.load(open(overrides_path, encoding='utf-8'))
        for sec in ('amitse_exact', 'left_exact', 'help_exact'):
            for k, v in ov.get(sec, {}).items():
                if isinstance(v, str) and v.strip():
                    merged[sec][k] = v
    return merged


def select_target_modules(modules, scope='core'):
    out = []
    for m in modules:
        if m['role'] == 'amitse':
            out.append(m)
        elif m['role'] == 'ifr':
            if scope == 'all':
                out.append(m)
            else:
                # core: Setup, Platform/IntelSetup, or any substantial IFR module (>= 60 strings)
                if m['guid'] in (SETUP_KNOWN_GUID, PLATFORM_KNOWN_GUID) or m['ui_name'].lower() in ('setup', 'platform', 'intelsetup', 'intelrcsetup') or len(m['en_smap']) >= 60:
                    out.append(m)
    return out


# ============================================================================
# 5. Commands: inspect / extract / build / verify
# ============================================================================
def cmd_inspect(args):
    rom = open(args.rom, 'rb').read()
    glossary = load_merged_glossary(args.glossary, args.overrides)
    top_fvs, modules = discover_hii_modules(rom, args.lang)
    print(f'ROM: {args.rom} ({len(rom):,} bytes, MD5={hashlib.md5(rom).hexdigest()})')
    print(f'Top-level FVs found: {len(top_fvs)}')
    for idx, fv in enumerate(top_fvs):
        print(f'  FV[{idx}] off={hex(fv["off"])} len={hex(fv["len"])} files={len(fv["files"])}')

    print(f'\nDiscovered HII modules ({len(modules)}):')
    for m in modules:
        loc = f'FV[{m["fv_idx"]}]' + (f'/nested({m["nested_outer"][:8]})' if m['nested_outer'] else '')
        smap = m['en_smap']
        if m['role'] == 'amitse':
            hit = sum(1 for v in smap.values() if v in glossary['amitse_exact'] or v.strip() in glossary['left_exact'])
            cov = f'glossary_hits={hit}/{len(smap)}'
        elif m['role'] == 'ifr':
            left_ids, help_ids, _, _ = collect_ifr_roles(m['rsrc_tuple'][4], smap)
            pure_helps = help_ids - left_ids
            l_tot = l_hit = h_tot = h_hit = 0
            for sid, en in smap.items():
                en_s = en.strip()
                if not is_translatable_english(en_s):
                    continue
                if sid in pure_helps:
                    h_tot += 1
                    if en_s in glossary['help_exact'] or translate_patterned_help(en_s.replace('\r\n', '\n').replace('\n', '\r\n')):
                        h_hit += 1
                else:
                    l_tot += 1
                    if en_s in glossary['left_exact'] or translate_patterned_left(en_s):
                        l_hit += 1
            cov = f'left={l_hit}/{l_tot} ({(100*l_hit/l_tot) if l_tot else 100:.1f}%), help={h_hit}/{h_tot} ({(100*h_hit/h_tot) if h_tot else 100:.1f}%)'
        else:
            cov = f'strs={len(smap)}'
        print(f'  [{m["role"]:6s}] {m["ui_name"]:24s} guid={m["guid"]} loc={loc:22s} font={str(m["has_font"]):5s} {cov}')


def cmd_extract(args):
    rom = open(args.rom, 'rb').read()
    glossary = load_merged_glossary(args.glossary, args.overrides)
    _, modules = discover_hii_modules(rom, args.lang)
    targets = select_target_modules(modules, args.scope)

    untrans = {'amitse_exact': {}, 'left_exact': {}, 'help_exact': {}, '_context': {}}
    for m in targets:
        smap = m['en_smap']
        if m['role'] == 'amitse':
            for sid, en in smap.items():
                if not is_translatable_english(en):
                    continue
                if en not in glossary['amitse_exact'] and en.strip() not in glossary['left_exact']:
                    untrans['amitse_exact'][en] = ''
                    untrans['_context'].setdefault(en, []).append(f'AMITSE#{sid}')
        else:
            left_ids, help_ids, _, sid_form = collect_ifr_roles(m['rsrc_tuple'][4], smap)
            pure_helps = help_ids - left_ids
            for sid, en in smap.items():
                en_s = en.strip()
                if not is_translatable_english(en_s):
                    continue
                if sid in pure_helps:
                    en_crlf = en_s.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
                    if en_s not in glossary['help_exact'] and en_crlf not in glossary['help_exact'] and not translate_patterned_help(en_crlf):
                        untrans['help_exact'][en_s] = ''
                        untrans['_context'].setdefault(en_s, []).append(f'{m["ui_name"]}/{sid_form.get(sid, "")}#{sid}')
                else:
                    if en_s not in glossary['left_exact'] and not translate_patterned_left(en_s):
                        untrans['left_exact'][en_s] = ''
                        untrans['_context'].setdefault(en_s, []).append(f'{m["ui_name"]}/{sid_form.get(sid, "")}#{sid}')

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(untrans, f, ensure_ascii=False, indent=2)
    print(f'Extracted untranslated strings to: {args.out}')
    print(f'  AMITSE: {len(untrans["amitse_exact"])} | Left: {len(untrans["left_exact"])} | Help: {len(untrans["help_exact"])}')


def cmd_build(args):
    rom_orig = open(args.rom, 'rb').read()
    glossary = load_merged_glossary(args.glossary, args.overrides)
    top_fvs, modules = discover_hii_modules(rom_orig, args.lang)
    targets = select_target_modules(modules, args.scope)

    amitse_mods = [m for m in targets if m['role'] == 'amitse']
    assert len(amitse_mods) == 1, f'Expected exactly 1 AMITSE module, found {len(amitse_mods)}'
    amitse_mod = amitse_mods[0]

    all_non_ascii = set()
    # Map (fv_idx, nested_outer_guid_or_None) -> {guid: new_ffs_raw}
    updates = defaultdict(dict)

    # 1. Process all non-AMITSE IFR modules first so we collect every non-ASCII char needed
    for m in targets:
        if m['role'] == 'amitse':
            continue
        ri, de_off, foff, pkg_guid, pkgs = m['rsrc_tuple']
        smap = m['en_smap']
        left_ids, help_ids, h2p, _ = collect_ifr_roles(pkgs, smap)
        pure_helps = help_ids - left_ids

        new_smap = {}
        l_tr = h_tr = fmt_guard = 0
        for sid, orig_val in smap.items():
            orig_s = orig_val.strip()
            if not orig_s:
                new_smap[sid] = orig_val
                continue
            if sid in pure_helps:
                orig_crlf = orig_s.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
                body = glossary['help_exact'].get(orig_s) or glossary['help_exact'].get(orig_crlf) or translate_patterned_help(orig_crlf)
                if body:
                    h_tr += 1
                    body = body.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n').strip()
                else:
                    body = orig_crlf
                en_hdr = make_shared_en_header(h2p.get(sid, set())) if args.en_header else ''
                if en_hdr and not body.startswith(f'[{en_hdr}]'):
                    nv = f'[{en_hdr}]\r\n{body}'
                else:
                    nv = body
            else:
                m_ind = re.match(r'^(\s*)', orig_val)
                indent = m_ind.group(1) if m_ind else ''
                trail_colon = orig_s.endswith(':')
                cand = glossary['left_exact'].get(orig_s) or glossary['left_exact'].get(orig_s.rstrip(':')) or translate_patterned_left(orig_s)
                if cand:
                    l_tr += 1
                    if trail_colon and not cand.endswith((':', '：')):
                        cand += ':'
                    nv = indent + cand
                else:
                    nv = orig_val

            f1 = re.findall(r'%[0-9.\-*]*[sdxXucp%]', orig_val)
            f2 = re.findall(r'%[0-9.\-*]*[sdxXucp%]', nv)
            if f1 != f2:
                print(f'  [WARN] Format specifier guard reverted {m["ui_name"]}#{sid}: {orig_val!r}')
                nv = orig_val
                fmt_guard += 1
            new_smap[sid] = nv
            for ch in nv:
                if ord(ch) > 0x7E:
                    all_non_ascii.add(ch)

        new_str_pkg = build_string_pkg(m['en_hdr'], new_smap)
        new_pkgs = list(pkgs)
        new_pkgs[m['en_idx']] = (0x04, new_str_pkg)
        new_pe, mode_str = rebuild_pe_with_pkgs(m['pe_info']['pe'], ri, de_off, foff, pkg_guid, new_pkgs)
        new_ffs = repack_ffs_pe(m['ffs_raw'], m['pe_info'], new_pe)
        updates[(m['fv_idx'], m['nested_outer'])][m['guid']] = new_ffs
        print(f'[OK] {m["ui_name"]:22s} ({m["guid"][:8]}): left_tr={l_tr}, help_tr={h_tr}, fmt_guard={fmt_guard}, .rsrc {mode_str}')

    # 2. Process AMITSE strings + build/extend SimpleFont (0x07) with SimSun 16px 1bpp
    ri_t, de_t, foff_t, pg_t, pkgs_t = amitse_mod['rsrc_tuple']
    tse_smap = amitse_mod['en_smap']
    tse_new = {}
    t_tr = 0
    for sid, orig_val in tse_smap.items():
        nv = glossary['amitse_exact'].get(orig_val) or glossary['left_exact'].get(orig_val.strip()) or orig_val
        if nv != orig_val:
            t_tr += 1
        f1 = re.findall(r'%[0-9.\-*]*[sdxXucp%]', orig_val)
        f2 = re.findall(r'%[0-9.\-*]*[sdxXucp%]', nv)
        if f1 != f2:
            nv = orig_val
        tse_new[sid] = nv
        for ch in nv:
            if ord(ch) > 0x7E:
                all_non_ascii.add(ch)

    if amitse_mod['has_font']:
        font_pkg = pkgs_t[amitse_mod['font_idx']][1]
        n_narrow, n_wide = struct.unpack_from('<HH', font_pkg, 4)
        narrow_blob = font_pkg[8:8 + n_narrow * 22]
        wide_blob = font_pkg[8 + n_narrow * 22:8 + n_narrow * 22 + n_wide * 44]
        wide_entries = {u16(wide_blob, i * 44): wide_blob[i * 44:(i + 1) * 44] for i in range(n_wide)}
        font_origin = f'extended existing ({n_narrow}+{n_wide})'
    else:
        narrow_blob = open(args.narrow_font, 'rb').read()
        assert len(narrow_blob) % 22 == 0
        n_narrow = len(narrow_blob) // 22
        wide_entries = {}
        font_origin = f'created from scratch ({n_narrow} narrow template)'

    narrow_set = set(u16(narrow_blob, i * 22) for i in range(n_narrow))
    missing = sorted(ch for ch in all_non_ascii if ord(ch) not in narrow_set and ord(ch) not in wide_entries)
    if missing:
        gdi = GdiSimSunRenderer()
        for ch in missing:
            wide_entries[ord(ch)] = gdi.render_wide_glyph(ch)

    sorted_wide = b''.join(wide_entries[code] for code in sorted(wide_entries.keys()))
    new_n_wide = len(wide_entries)
    new_font_len = 8 + len(narrow_blob) + len(sorted_wide)
    new_font_hdr = bytes([new_font_len & 0xFF, (new_font_len >> 8) & 0xFF, (new_font_len >> 16) & 0xFF, 0x07]) + struct.pack('<HH', n_narrow, new_n_wide)
    new_font_pkg = new_font_hdr + narrow_blob + sorted_wide

    new_tse_str_pkg = build_string_pkg(amitse_mod['en_hdr'], tse_new)
    new_pkgs_t = list(pkgs_t)
    new_pkgs_t[amitse_mod['en_idx']] = (0x04, new_tse_str_pkg)
    if amitse_mod['has_font']:
        new_pkgs_t[amitse_mod['font_idx']] = (0x07, new_font_pkg)
    else:
        # Insert SimpleFont right after en-US string package (matches verified AMI layout)
        new_pkgs_t.insert(amitse_mod['en_idx'] + 1, (0x07, new_font_pkg))

    new_pe_t, mode_t = rebuild_pe_with_pkgs(amitse_mod['pe_info']['pe'], ri_t, de_t, foff_t, pg_t, new_pkgs_t)
    new_ffs_t = repack_ffs_pe(amitse_mod['ffs_raw'], amitse_mod['pe_info'], new_pe_t)
    updates[(amitse_mod['fv_idx'], amitse_mod['nested_outer'])][amitse_mod['guid']] = new_ffs_t
    print(f'[OK] AMITSE                 ({amitse_mod["guid"][:8]}): str_tr={t_tr}, SimpleFont={font_origin} -> +{len(missing)} rendered (total {n_narrow + new_n_wide}), .rsrc {mode_t}')

    # 3. Repack modified nested FVs first, then top-level FVs (surgical read-only on all untouched regions)
    rom = bytearray(rom_orig)
    outer_updates_by_fv = defaultdict(dict)

    for (fv_idx, nested_outer), mod_map in updates.items():
        if nested_outer is None:
            outer_updates_by_fv[fv_idx].update(mod_map)
        else:
            outer_ffs = [f['raw'] for f in top_fvs[fv_idx]['files'] if f['guid'] == nested_outer][0]
            ninfo = find_nested_fv_in_ffs(outer_ffs)
            inner_fv = parse_fv(ninfo['fv_bytes'], 0)
            new_inner_fv = repack_fv_bytes(inner_fv, mod_map)
            outer_updates_by_fv[fv_idx][nested_outer] = repack_nested_fv_ffs(outer_ffs, ninfo, new_inner_fv)

    for fv_idx, mod_map in outer_updates_by_fv.items():
        fv = top_fvs[fv_idx]
        new_fv = repack_fv_bytes(fv, mod_map)
        rom[fv['off']:fv['off'] + fv['len']] = new_fv
        print(f'[OK] Repacked FV[{fv_idx}] at {hex(fv["off"])} (len={hex(fv["len"])})')

    rom_bytes = bytes(rom)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    open(args.out, 'wb').write(rom_bytes)
    print('\n=== OUTPUT HASHES ===')
    print(f'{args.out}: size={len(rom_bytes):,} MD5={hashlib.md5(rom_bytes).hexdigest()} SHA256={hashlib.sha256(rom_bytes).hexdigest()}')

    if args.out_8m:
        assert len(rom_bytes) == 0x1000000, '--out-8m requires a 16MB full SPI image'
        rom_8m = rom_bytes[0x800000:0x1000000]
        open(args.out_8m, 'wb').write(rom_8m)
        print(f'{args.out_8m}: size={len(rom_8m):,} MD5={hashlib.md5(rom_8m).hexdigest()} SHA256={hashlib.sha256(rom_8m).hexdigest()}')


def cmd_verify(args):
    stock = open(args.stock, 'rb').read()
    loc = open(args.localized, 'rb').read()
    assert len(stock) == len(loc), f'Size mismatch: {len(stock)} vs {len(loc)}'

    fvs_s, mods_s = discover_hii_modules(stock, args.lang)
    fvs_l, mods_l = discover_hii_modules(loc, args.lang)
    assert len(fvs_s) == len(fvs_l), 'Top-level FV count changed!'

    # 1. Verify untouched regions byte-for-byte
    modified_ranges = []
    for idx, (fs, fl) in enumerate(zip(fvs_s, fvs_l)):
        assert fs['off'] == fl['off'] and fs['len'] == fl['len']
        if stock[fs['off']:fs['off'] + fs['len']] != loc[fl['off']:fl['off'] + fl['len']]:
            modified_ranges.append((fs['off'], fs['off'] + fs['len']))
            # Verify every FFS checksum and LZMA stream in modified FV
            lz_cnt = 0
            for f in fl['files']:
                raw = f['raw']
                assert raw[0x10] == ffs_hdr_checksum(raw[:24]), f'FFS hdr checksum fail: {f["guid"]}'
                if raw[0x13] & 0x40:
                    assert raw[0x11] == ffs_data_checksum(raw), f'FFS data checksum fail: {f["guid"]}'
                for s in parse_sections(raw, 24, len(raw)):
                    if s['type'] == 0x02 and len(s['raw']) >= 24 and s['raw'][4:20] == LZMA_GUID_LE:
                        inner, _ = lzma_decompress_uefi(s['raw'][u16(s['raw'], 20):])
                        assert len(inner) > 0
                        lz_cnt += 1
            print(f'[PASS] Modified FV[{idx}] ({hex(fs["off"])}..{hex(fs["off"]+fs["len"])}): {len(fl["files"])} FFS checksums & {lz_cnt} LZMA streams OK')

    # Check all bytes outside modified FVs are strictly identical
    cur = 0
    for s_off, e_off in sorted(modified_ranges):
        assert stock[cur:s_off] == loc[cur:s_off], f'Untouched region {hex(cur)}..{hex(s_off)} was modified!'
        cur = e_off
    assert stock[cur:] == loc[cur:], f'Untouched tail region {hex(cur)}..{hex(len(stock))} was modified!'
    print('[PASS] All non-target regions (FD/ME/NVRAM/Microcode/Untouched FVs) are byte-identical to stock')

    # 2. Verify SimpleFont in AMITSE
    tse_l = [m for m in mods_l if m['role'] == 'amitse'][0]
    assert tse_l['has_font'], 'Localized AMITSE has no SimpleFont (0x07) package!'
    fp = tse_l['rsrc_tuple'][4][tse_l['font_idx']][1]
    n_narrow, n_wide = struct.unpack_from('<HH', fp, 4)
    narrow_blob = fp[8:8 + n_narrow * 22]
    wide_blob = fp[8 + n_narrow * 22:8 + n_narrow * 22 + n_wide * 44]
    narrow_codes = [u16(narrow_blob, i * 22) for i in range(n_narrow)]
    wide_codes = [u16(wide_blob, i * 44) for i in range(n_wide)]
    assert wide_codes == sorted(wide_codes) and len(set(wide_codes)) == n_wide, 'Wide glyphs not strictly sorted/unique!'
    for i in range(n_wide):
        assert any(wide_blob[i * 44 + 3:i * 44 + 41]), f'Blank wide glyph for U+{wide_codes[i]:04X}'
    glyph_set = set(narrow_codes) | set(wide_codes)

    # 3. Verify PE integrity, format specifiers, 0 missing glyphs, and 0 dirty mistranslations
    mods_s_map = {(m['fv_idx'], m['nested_outer'], m['guid']): m for m in mods_s}
    missing = set()
    dirty_hits = []
    for ml in mods_l:
        key = (ml['fv_idx'], ml['nested_outer'], ml['guid'])
        ms = mods_s_map[key]
        if ml['ffs_raw'] != ms['ffs_raw']:
            pe_s, pe_l = ms['pe_info']['pe'], ml['pe_info']['pe']
            ri_s, ri_l = ms['rsrc_tuple'][0], ml['rsrc_tuple'][0]
            e_l = u32(pe_s, 0x3C)
            hdr_end = e_l + 24 + u16(pe_s, e_l + 20) + u16(pe_s, e_l + 6) * 40
            assert pe_s[hdr_end:ri_s['rp']] == pe_l[hdr_end:ri_l['rp']], f'Code/data before .rsrc altered in {ml["ui_name"]}!'
            rel_s = pe_s[ri_s['rp'] + ri_s['rs']:]
            rel_l = pe_l[ri_l['rp'] + ri_l['rs']:]
            assert rel_s == rel_l, f'.reloc bytes altered in {ml["ui_name"]}!'
            # Ensure x-UEFI-AMI language packages untouched
            ami_s = [pb for pt, pb in ms['rsrc_tuple'][4] if pt == 0x04 and parse_string_pkg(pb)[0] == 'x-UEFI-AMI']
            ami_l = [pb for pt, pb in ml['rsrc_tuple'][4] if pt == 0x04 and parse_string_pkg(pb)[0] == 'x-UEFI-AMI']
            assert ami_s == ami_l, f'x-UEFI-AMI string package altered in {ml["ui_name"]}!'

        for sid, txt in ml['en_smap'].items():
            orig = ms['en_smap'].get(sid, '')
            f1 = re.findall(r'%[0-9.\-*]*[sdxXucp%]', orig)
            f2 = re.findall(r'%[0-9.\-*]*[sdxXucp%]', txt)
            assert f1 == f2, f'Format specifier mismatch in {ml["ui_name"]}#{sid}: {f1} != {f2}'
            for ch in txt:
                if ord(ch) > 0x7E and ord(ch) not in glyph_set:
                    missing.add(ch)
            for dt in DIRTY_BLACKLIST:
                if dt in txt:
                    dirty_hits.append((ml['ui_name'], sid, dt, txt[:90]))

    print(f'[PASS] PE .text/.data/.reloc & x-UEFI-AMI integrity verified across all modified modules')
    print(f'[PASS] Format specifiers 100% preserved across all modules')
    assert len(missing) == 0, f'Missing glyphs in AMITSE SimpleFont: {"".join(sorted(missing))}'
    print(f'[PASS] SimpleFont coverage: {len(glyph_set)} glyphs ({n_narrow} narrow + {n_wide} wide), missing_glyphs=0')
    if dirty_hits:
        print(f'[FAIL] Dirty mistranslation hits: {len(dirty_hits)}')
        for h in dirty_hits[:20]:
            print('  ', h)
        sys.exit(2)
    print('[PASS] Dirty mistranslation blacklist hits: 0')
    print('\nALL VERIFICATION CHECKS PASSED!')


def main():
    p = argparse.ArgumentParser(description='Universal AMI Aptio V X99 BIOS Chinese Localization Engine')
    sub = p.add_subparsers(dest='cmd', required=True)

    p_ins = sub.add_parser('inspect', help='Inspect ROM FV layout, HII modules and glossary coverage')
    p_ins.add_argument('rom')
    p_ins.add_argument('--glossary', default=DEFAULT_GLOSSARY)
    p_ins.add_argument('--overrides', default=None)
    p_ins.add_argument('--lang', default='en-US')

    p_ext = sub.add_parser('extract', help='Extract board-specific untranslated strings')
    p_ext.add_argument('rom')
    p_ext.add_argument('--out', required=True)
    p_ext.add_argument('--glossary', default=DEFAULT_GLOSSARY)
    p_ext.add_argument('--overrides', default=None)
    p_ext.add_argument('--scope', choices=('core', 'all'), default='core')
    p_ext.add_argument('--lang', default='en-US')

    p_bld = sub.add_parser('build', help='Build localized Chinese BIOS ROM directly from stock English ROM')
    p_bld.add_argument('rom')
    p_bld.add_argument('--out', required=True)
    p_bld.add_argument('--out-8m', default=None)
    p_bld.add_argument('--glossary', default=DEFAULT_GLOSSARY)
    p_bld.add_argument('--overrides', default=None)
    p_bld.add_argument('--narrow-font', default=DEFAULT_NARROW_FONT)
    p_bld.add_argument('--scope', choices=('core', 'all'), default='core')
    p_bld.add_argument('--lang', default='en-US')
    p_bld.add_argument('--no-en-header', dest='en_header', action='store_false', default=True)

    p_ver = sub.add_parser('verify', help='Verify localized ROM against stock ROM')
    p_ver.add_argument('stock')
    p_ver.add_argument('localized')
    p_ver.add_argument('--lang', default='en-US')

    args = p.parse_args()
    if args.cmd == 'inspect':
        cmd_inspect(args)
    elif args.cmd == 'extract':
        cmd_extract(args)
    elif args.cmd == 'build':
        cmd_build(args)
    elif args.cmd == 'verify':
        cmd_verify(args)


if __name__ == '__main__':
    main()
