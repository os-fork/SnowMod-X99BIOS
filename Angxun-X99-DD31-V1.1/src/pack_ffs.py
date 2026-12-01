import hashlib
import os
import struct

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DD31_DIR = r'G:\DOWNS\X99-BIOS\repo\Angxun-X99-DD31-V1.1'

ORIG_16M = os.path.join(DD31_DIR, 'bak', 'X9D31005.bin')
OUT_8M = os.path.join(DD31_DIR, 'DD31ZH_8M.bin')
OUT_16M = os.path.join(DD31_DIR, 'DD31ZH.ROM')
EFI_PATH = os.path.join(SCRIPT_DIR, 'Dd31MpAll.efi')

# FFS GUID bytes (EFI_GUID {0x425CA10D, 0xE3B7, 0x0A4F, {0x9C,0x3D,0x5E,0x7A,0x1B,0x2C,0x4D,0x6E}})
NEW_GUID = bytes.fromhex('0DA15C42B7E34F0A9C3D5E7A1B2C4D6E')
# Must be 8-byte aligned relative to FV_BB (0x090000): 0x3D4218 + 0xC34 = 0x3D4E4C -> aligned 0x3D4E50
FREE = 0x3D4E50
FV_BB = 0x090000
HDRLEN = 0x48

# EFI_SECTION_DXE_DEPEX (0x13): identical to A134C001 (PUSH EFI_VARIABLE_WRITE_ARCH_PROTOCOL_GUID, END)
DEPEX_DATA = bytes.fromhex('02f63f5e66cc46d4119a380090273fc14d08')
UI_DATA = 'Dd31MpAll\x00'.encode('utf-16le')


def ffs_hdr_checksum(hdr24: bytearray | bytes) -> int:
    s = sum(hdr24[i] for i in range(24) if i not in (0x10, 0x11, 0x17))
    return (0x100 - (s & 0xFF)) & 0xFF


def build_sections(sec_list: list[tuple[int, bytes]]) -> bytes:
    out = bytearray()
    for idx, (sec_type, data) in enumerate(sec_list):
        sz = 4 + len(data)
        out += struct.pack('<I', sz)[0:3] + bytes([sec_type]) + data
        if idx < len(sec_list) - 1:
            pad = (-len(out)) & 3
            out += b'\x00' * pad
    return bytes(out)


def build_ffs(efi_bytes: bytes) -> tuple[bytes, int, int]:
    body = build_sections([
        (0x13, DEPEX_DATA),   # EFI_SECTION_DXE_DEPEX
        (0x10, efi_bytes),    # EFI_SECTION_PE32
        (0x15, UI_DATA),      # EFI_SECTION_USER_INTERFACE
    ])

    # UEFI PI Vol.3: FFS Size MUST equal exact header + section stream length (NO trailing alignment pad!)
    file_size = 24 + len(body)
    aligned = (file_size + 7) // 8 * 8

    hdr = bytearray()
    hdr += NEW_GUID                      # Name GUID (0x00..0x0F)
    hdr += bytes([0x00, 0xAA])           # IntegrityCheck: Header (0x10), File=0xAA fixed (0x11)
    hdr += bytes([0x07, 0x00])           # Type=EFI_FV_FILETYPE_DRIVER (0x12), Attr=0 (0x13)
    hdr += struct.pack('<I', file_size)[0:3]  # Exact unpadded Size (0x14..0x16)
    hdr += bytes([0xF8])                 # State=EFI_FILE_DATA_VALID (0x17)
    assert len(hdr) == 24
    hdr[0x10] = ffs_hdr_checksum(hdr)

    ffs = bytes(hdr) + body
    assert len(ffs) == file_size
    return ffs, file_size, aligned


def fv_checksum(buf: bytearray, start: int, hdrlen: int) -> int:
    s = 0
    for i in range(0, hdrlen, 2):
        s = (s + struct.unpack_from('<H', buf, start + i)[0]) & 0xFFFF
    return s


def main() -> None:
    cur_8m = open(OUT_8M, 'rb').read()
    orig_16m = open(ORIG_16M, 'rb').read()
    efi = open(EFI_PATH, 'rb').read()

    assert len(cur_8m) == 0x800000, f'Unexpected 8M size: {len(cur_8m)}'
    assert len(orig_16m) == 0x1000000, f'Unexpected 16M size: {len(orig_16m)}'

    # Strip any prior injection at legacy 0x3D4E4C or aligned 0x3D4E50 so script is idempotent
    src = bytearray(cur_8m)
    for cand in (0x3D4E4C, FREE):
        if src[cand:cand + 16] == NEW_GUID:
            old_sz = struct.unpack('<I', src[cand + 20:cand + 23] + b'\x00')[0]
            old_aligned = (old_sz + 7) // 8 * 8
            src[cand:cand + old_aligned] = b'\xff' * old_aligned

    ffs, file_size, aligned = build_ffs(efi)
    assert FREE % 8 == 0 and (FREE - FV_BB) % 8 == 0
    if any(b != 0xFF for b in src[FREE:FREE + aligned + 32]):
        raise SystemExit('ERROR: target region at 0x3D4E50 is not blank')

    src[FREE:FREE + len(ffs)] = ffs

    ck_off = FV_BB + 0x32
    struct.pack_into('<H', src, ck_off, 0)
    ck = fv_checksum(src, FV_BB, HDRLEN)
    fixed = (0x10000 - ck) & 0xFFFF
    struct.pack_into('<H', src, ck_off, fixed)
    assert fv_checksum(src, FV_BB, HDRLEN) == 0

    out_8m_bytes = bytes(src)
    out_16m_bytes = orig_16m[:0x800000] + out_8m_bytes

    open(OUT_8M, 'wb').write(out_8m_bytes)
    open(OUT_16M, 'wb').write(out_16m_bytes)

    print(f'FFS injected at 0x{FREE:06X}: exact_size={file_size}B (0x{file_size:X}), slot_aligned={aligned}B, hdr_csum=0x{ffs[0x10]:02X}, FV_BB csum=0x{fixed:04X}')
    for label, data in [
        ('DD31ZH_8M.bin', out_8m_bytes),
        ('DD31ZH.ROM', out_16m_bytes),
    ]:
        print(f'{label}: size={len(data)} MD5={hashlib.md5(data).hexdigest()} SHA256={hashlib.sha256(data).hexdigest()}')


if __name__ == '__main__':
    main()
