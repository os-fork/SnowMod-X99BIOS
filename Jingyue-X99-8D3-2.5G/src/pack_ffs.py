#!/usr/bin/env python3
import hashlib
import os
import struct
import uuid

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BOARD_DIR = os.path.dirname(SCRIPT_DIR)

ORIG_16M = os.path.join(BOARD_DIR, 'bak', 'J9984301.bin')
OUT_8M = os.path.join(BOARD_DIR, '8D3ZH_8M.bin')
OUT_16M = os.path.join(BOARD_DIR, '8D3ZH.ROM')
EFI_PATH = os.path.join(SCRIPT_DIR, 'J8d3MpAll.efi')

FV_MAIN_OFF_8M = 0x090000
FV_MAIN_SIZE = 0x4DF000
FILE_GUID = uuid.UUID('425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E').bytes_le
VAR_WRITE_GUID = uuid.UUID('1E5668E2-8481-11D4-BCF1-0080C73C8881').bytes_le
UI_DATA = 'J8d3MpAll\x00'.encode('utf-16le')


def align4(n):
    return (n + 3) & ~3


def align8(n):
    return (n + 7) & ~7


def make_section(sec_type, payload):
    size = 4 + len(payload)
    hdr = struct.pack('<I', (size & 0xFFFFFF) | (sec_type << 24))
    return hdr + payload


def build_ffs():
    with open(EFI_PATH, 'rb') as f:
        efi = f.read()

    depex_payload = b'\x02' + VAR_WRITE_GUID + b'\x08'
    sec_depex = make_section(0x13, depex_payload)
    sec_pe = make_section(0x10, efi)
    sec_ui = make_section(0x15, UI_DATA)

    body = bytearray()
    body += sec_depex + b'\x00' * (align4(len(sec_depex)) - len(sec_depex))
    body += sec_pe + b'\x00' * (align4(len(sec_pe)) - len(sec_pe))
    body += sec_ui

    total_len = 24 + len(body)
    hdr = bytearray(24)
    hdr[0:16] = FILE_GUID
    hdr[18] = 0x07  # EFI_FV_FILETYPE_DRIVER
    hdr[19] = 0x00  # Attributes
    hdr[20:23] = total_len.to_bytes(3, 'little')
    hdr[23] = 0xF8  # State

    hdr_sum = (sum(hdr[0:16]) + sum(hdr[18:23])) & 0xFF
    hdr[16] = (-hdr_sum) & 0xFF
    hdr[17] = 0xAA  # FFS_ATTRIB_CHECKSUM unset -> 0xAA

    return bytes(hdr) + bytes(body)


def find_fv_insert_or_replace(fv_bytes):
    hdr_len = struct.unpack_from('<H', fv_bytes, 0x30)[0]
    pos = hdr_len
    while pos + 24 <= len(fv_bytes):
        if fv_bytes[pos:pos + 24] == b'\xff' * 24:
            return pos, None
        ffs_size = int.from_bytes(fv_bytes[pos + 20:pos + 23], 'little')
        if fv_bytes[pos:pos + 16] == FILE_GUID:
            return pos, ffs_size
        pos = align8(pos + ffs_size)
    raise RuntimeError('FV_MAIN free space exhausted')


def fix_fv_checksum(fv):
    hdr_len = struct.unpack_from('<H', fv, 0x30)[0]
    fv[0x32:0x34] = b'\x00\x00'
    total = sum(struct.unpack_from('<H', fv, i)[0] for i in range(0, hdr_len, 2))
    ck = (-total) & 0xFFFF
    struct.pack_into('<H', fv, 0x32, ck)
    return ck


def main():
    if os.path.exists(OUT_8M):
        with open(OUT_8M, 'rb') as f:
            rom8 = bytearray(f.read())
    elif os.path.exists(OUT_16M):
        with open(OUT_16M, 'rb') as f:
            rom16 = f.read()
        rom8 = bytearray(rom16[0x800000:])
    else:
        raise FileNotFoundError(f'Missing {OUT_8M} and {OUT_16M}')

    assert len(rom8) == 0x800000, f'Unexpected 8M image size: {len(rom8)}'
    ffs = build_ffs()

    fv = bytearray(rom8[FV_MAIN_OFF_8M:FV_MAIN_OFF_8M + FV_MAIN_SIZE])
    off, old_size = find_fv_insert_or_replace(fv)
    if old_size is not None:
        end_old = align8(off + old_size)
        assert fv[end_old:end_old + 16] == b'\xff' * 16, 'Cannot replace non-tail FFS in place'
        fv[off:end_old] = b'\xff' * (end_old - off)

    slot_len = align8(len(ffs))
    assert fv[off:off + slot_len] == b'\xff' * slot_len, 'Insufficient free space in FV_MAIN'
    fv[off:off + len(ffs)] = ffs
    fv[off + len(ffs):off + slot_len] = b'\xff' * (slot_len - len(ffs))

    fv_ck = fix_fv_checksum(fv)
    rom8[FV_MAIN_OFF_8M:FV_MAIN_OFF_8M + FV_MAIN_SIZE] = fv

    with open(OUT_8M, 'wb') as f:
        f.write(rom8)

    if os.path.exists(OUT_16M):
        with open(OUT_16M, 'rb') as f:
            front8 = f.read(0x800000)
    else:
        with open(ORIG_16M, 'rb') as f:
            front8 = f.read(0x800000)
    assert len(front8) == 0x800000

    rom16 = front8 + bytes(rom8)
    with open(OUT_16M, 'wb') as f:
        f.write(rom16)

    print(
        f'Packed J8d3MpAll FFS: {len(ffs)} bytes (hdr_ck=0x{ffs[16]:02X}) '
        f'at FV_MAIN+0x{off:X} (8M=0x{FV_MAIN_OFF_8M + off:X}), FV_ck=0x{fv_ck:04X}'
    )
    for label, data in [('8D3ZH_8M.bin', bytes(rom8)), ('8D3ZH.ROM', rom16)]:
        print(f'  {label}: {len(data):,} bytes  MD5={hashlib.md5(data).hexdigest()}')


if __name__ == '__main__':
    main()
