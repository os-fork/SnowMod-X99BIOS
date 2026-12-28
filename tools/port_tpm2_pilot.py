#!/usr/bin/env python3
"""
Pilot dTPM 2.0 + Secure Boot porting builder for:
  1. Huananzhi-X99-TF-V3.0  -> _work/tpm_pilot/TFZH_V30_TPM_TEST.ROM (+ _8M.bin)
  2. Koenao-X99-EV3-V1.23   -> _work/tpm_pilot/EV3V123ZH_TPM_TEST.ROM (+ _8M.bin)

Donor: Huananzhi-X99-TF-V6.0/TFZH_V60.ROM (identical CryptoDXE/SMM/PPI CRC32
       and identical NVRAM Flash layout 0xFF800000 / 0x40000 / 0x80000).

Outputs ONLY to _work/tpm_pilot/ (never overwrites official board release ROMs).
"""

from __future__ import annotations

import hashlib
import lzma
import pathlib
import struct
import subprocess
import sys
import uuid

import pefile

REPO = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import converge_roms as cr  # noqa: E402

UEFI_EXTRACT = pathlib.Path(r"G:\_x99_tools\bin\UEFIExtract_win64.exe")
DONOR_ROM = REPO / "Huananzhi-X99-TF-V6.0" / "TFZH_V60.ROM"
TF3_ROM = REPO / "Huananzhi-X99-TF-V3.0" / "TFZH_V30.ROM"
EV3_ROM = REPO / "Koenao-X99-EV3-V1.23" / "EV3V123ZH.ROM"
OUT_DIR = REPO / "_work" / "tpm_pilot"
BUILD_DIR = OUT_DIR / "build"

FV_MAIN_GUID = uuid.UUID("5C60F367-A505-419A-859E-2A4FF6CA6FE5").bytes_le
FV_BB_GUID = uuid.UUID("61C0F511-A691-4F54-974F-B9A42172CE53").bytes_le
LZMA_CUSTOM_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF").bytes_le
G_PAD = b"\xff" * 16

PEI_GUIDS = [
    ("TcgPei", "34989D8E-930A-4A95-AB04-2E6CFDFF6631"),
    ("TrEEPei", "961C19BE-D1AC-4BA7-87AF-4AE0F09DF2A6"),
    ("AmiTcgPlatformPeiBeforeMem", "E9312938-E56B-4614-A252-CF7D2F377E26"),
    ("AmiTcgPlatformPeiAfterMem", "9B3F28D5-10A6-46C8-BA72-BD40B847A71A"),
    ("AmiTpm20PlatformPei", "0D8039FF-49E9-4CC9-A806-BB7C31B0BCB0"),
    ("TcgPeiplatform", "6B844C5B-6B75-42CA-8E8E-1CB94412B59B"),
    ("TcgPlatformSetupPeiPolicy", "0FE9DA53-043D-4265-A94D-FD77FEDE2EB4"),
]

DXE_SMM_INJECT = [
    ("TcgDxe", "5E9CABA3-F2B1-497A-ADAC-24F575E9CDE9"),
    ("Tcg2Dxe", "39045756-FCA3-49BD-8DAE-C7BAE8389AFF"),
    ("Tpm20PlatformDxe", "0718AD81-F26A-4850-A6EC-F268E309D707"),
    ("Tpm20Acpi", "4C8BDF60-2085-4577-8A46-96CB180967BC"),
    ("AmiTcgNvflagSample", "50F6096D-7C98-4C78-9A1D-C5A1833B6A88"),
    ("TcgPlatformSetupPolicy", "196CA3D8-9A5A-4735-B328-8FFC1D93D188"),
    ("AmiTcgPlatformDxe", "A29A63E3-E4E7-495F-8A6A-07738300CBB3"),
    ("TcgDxeplatform", "2688B232-9C02-4C12-BE1F-857C0FF2AAE3"),
    ("TcgSmm", "FD93F9E1-3C73-46E0-B7B8-2BBA3F718F6C"),
    ("TpmClearOnRollbackSmm", "C56EDB22-3D78-4705-A222-BDD6BD154DA0"),
]

DXE_REPLACE_BOTH = [
    ("SecurityStubDxe", "F80697E9-7FD6-4665-8646-88E33EF71DFC"),
]

EV3_REPLACE = [
    ("NVRAMDxe", "1807040D-5934-41A2-A088-8E0F777F71AB"),
    ("NVRAMSmm", "447A1B58-8F3E-4658-ABAA-9E7B2280B90A"),
    ("NvramSmi", "842A454A-75E5-408B-8B1C-36420E4E3F21"),
    ("NvramSmiDxe", "54B070F3-9EB8-47CC-ADAF-39029C853CBB"),
]

EV3_INJECT_SB = [
    ("SecureBootDXE", "4551F2F5-C684-4F27-936F-C7B04A5C5FF1"),
    ("PKDefault", "CC0F8A3F-3DEA-4376-9679-5426BA0A907E"),
    ("KEKDefault", "9FE7DE69-0AEA-470A-B50A-139813649189"),
    ("dbDefault", "FBF95065-427F-47B3-8077-D13C60710998"),
    ("dbxDefault", "9D7A05E9-F740-44C3-858B-75586A8F9C8E"),
]

SNOWMOD_TPM_ACPI_GUID = uuid.UUID("5A7F20C1-8B34-4D9E-A612-7E4C91B020AC").bytes_le
EFI_ACPI_TABLE_PROTOCOL_GUID = uuid.UUID("FFE06BDD-6107-46A6-7BB2-5A9C7EC5275C").bytes_le


# ---------------------------------------------------------------------------
# FV / FFS parsing utilities
# ---------------------------------------------------------------------------

def find_fv(rom: bytes | bytearray, fv_guid_le: bytes) -> tuple[int, int, int]:
    """Return (fv_off, fv_len, hdr_len) for a firmware volume matching FileSystemGuid
    or extended header FvName GUID."""
    pos = 0
    while True:
        idx = rom.find(b"_FVH", pos)
        if idx < 0:
            raise RuntimeError(f"FV {uuid.UUID(bytes_le=fv_guid_le)} not found")
        fv_off = idx - 0x28
        if fv_off >= 0:
            fv_len = struct.unpack_from("<Q", rom, fv_off + 0x20)[0]
            hdr_len = struct.unpack_from("<H", rom, fv_off + 0x30)[0]
            ext_off = struct.unpack_from("<H", rom, fv_off + 0x34)[0]
            if bytes(rom[fv_off + 0x10 : fv_off + 0x20]) == fv_guid_le:
                return fv_off, fv_len, hdr_len
            if ext_off != 0 and fv_off + ext_off + 20 <= len(rom):
                if bytes(rom[fv_off + ext_off : fv_off + ext_off + 16]) == fv_guid_le:
                    return fv_off, fv_len, hdr_len
        pos = idx + 4


def parse_fv_files(rom: bytes | bytearray, fv_off: int, fv_len: int, hdr_len: int) -> list[dict]:
    """Parse all FFS files inside an FV. Return list of dicts with off, size, guid_le, ftype, raw."""
    pos = (fv_off + hdr_len + 7) & ~7
    fv_end = fv_off + fv_len
    files = []
    while pos + 24 <= fv_end:
        hdr = bytes(rom[pos : pos + 24])
        if hdr == b"\xff" * 24 or hdr[:16] == b"\x00" * 16:
            break
        guid_le = hdr[:16]
        ftype = hdr[18]
        attrs = hdr[19]
        size = hdr[20] | (hdr[21] << 8) | (hdr[22] << 16)
        if size == 0xFFFFFF and (attrs & 0x01):
            size = struct.unpack_from("<Q", rom, pos + 24)[0]
        if size < 24 or pos + size > fv_end:
            raise RuntimeError(f"Invalid FFS size 0x{size:X} at 0x{pos:X}")
        files.append({
            "off": pos,
            "size": size,
            "guid_le": guid_le,
            "guid": str(uuid.UUID(bytes_le=guid_le)).upper(),
            "ftype": ftype,
            "raw": bytearray(rom[pos : pos + size]),
        })
        pos = (pos + size + 7) & ~7
    return files


def extract_ffs_by_guid(files: list[dict], guid_str: str) -> dict:
    g = guid_str.upper()
    for f in files:
        if f["guid"] == g:
            return f
    raise RuntimeError(f"FFS GUID {guid_str} not found")


def recompute_ffs_checksums(ffs: bytearray) -> bytearray:
    """Recompute standard FFS header checksum and file checksum (if FFS_ATTRIB_CHECKSUM is set)."""
    if len(ffs) < 24:
        return ffs
    hdr_sz = ffs_body_offset(ffs)
    ffs[16] = 0
    ffs[17] = 0
    # Header checksum over bytes [0..hdr_sz) excluding byte 17 and byte 23 (State)
    hsum = (sum(ffs[0:23]) + (sum(ffs[24:hdr_sz]) if hdr_sz > 24 else 0)) & 0xFF
    ffs[16] = (256 - hsum) & 0xFF
    attrs = ffs[19]
    if attrs & 0x40:  # FFS_ATTRIB_CHECKSUM
        bsum = sum(ffs[hdr_sz:]) & 0xFF
        ffs[17] = (256 - bsum) & 0xFF
    else:
        ffs[17] = 0xAA
    return ffs


def parse_ffs_sections(body: bytes) -> list[tuple[int, bytes]]:
    """Parse standard FFS sections from file body (after 24-byte FFS header)."""
    secs = []
    pos = 0
    while pos + 4 <= len(body):
        pos = (pos + 3) & ~3
        if pos + 4 > len(body):
            break
        sz = body[pos] | (body[pos + 1] << 8) | (body[pos + 2] << 16)
        stype = body[pos + 3]
        if sz == 0xFFFFFF:
            if pos + 8 > len(body):
                break
            sz = struct.unpack_from("<I", body, pos + 4)[0]
            payload = bytes(body[pos + 8 : pos + sz])
        else:
            if sz < 4 or pos + sz > len(body):
                break
            payload = bytes(body[pos + 4 : pos + sz])
        secs.append((stype, payload))
        pos += sz
    return secs


def build_section(stype: int, payload: bytes) -> bytes:
    sz = len(payload) + 4
    if sz < 0xFFFFFF:
        return bytes([sz & 0xFF, (sz >> 8) & 0xFF, (sz >> 16) & 0xFF, stype]) + payload
    return bytes([0xFF, 0xFF, 0xFF, stype]) + struct.pack("<I", len(payload) + 8) + payload


def lzma_compress_uefi(data: bytes) -> bytes:
    """Compress with LZMA FORMAT_ALONE and write exact 64-bit uncompressed size
    into bytes [5:13] as required by UEFI/EDK2 LzmaCustomDecompressLib."""
    comp = bytearray(lzma.compress(data, format=lzma.FORMAT_ALONE, preset=6))
    struct.pack_into("<Q", comp, 5, len(data))
    return bytes(comp)


def ffs_body_offset(ffs_hdr: bytes | bytearray) -> int:
    """Return FFS body offset: 32 for large FFS (size==0xFFFFFF && LARGE_FILE), else 24."""
    size = ffs_hdr[20] | (ffs_hdr[21] << 8) | (ffs_hdr[22] << 16)
    attrs = ffs_hdr[19]
    return 32 if (size == 0xFFFFFF and (attrs & 0x01)) else 24


def patch_pe_inside_ffs(ffs_raw: bytearray, patch_fn, label: str) -> bytearray:
    """Decompress/locate PE32 inside an FFS (handles LZMA GUID_DEFINED and plain PE32),
    apply patch_fn(pe_bytes)->pe_bytes, recompute PE checksum, and rebuild FFS."""
    hdr_sz = ffs_body_offset(ffs_raw)
    hdr = bytearray(ffs_raw[:hdr_sz])
    body = bytes(ffs_raw[hdr_sz:])
    secs = parse_ffs_sections(body)

    new_secs = []
    patched_count = 0
    for stype, payload in secs:
        if stype == 0x10:  # EFI_SECTION_PE32
            pe_new = bytearray(patch_fn(bytearray(payload)))
            pe_new = bytearray(cr.recompute_pe_checksum(pe_new))
            assert pefile.PE(data=bytes(pe_new)).verify_checksum(), f"{label}: PE checksum verify failed"
            new_secs.append(build_section(0x10, bytes(pe_new)))
            patched_count += 1
        elif stype == 0x02 and len(payload) >= 20 and payload[:16] == LZMA_CUSTOM_GUID:
            # GUID_DEFINED section wrapping LZMA-compressed inner sections
            # DataOffset in EFI_GUID_DEFINED_SECTION includes the 4-byte common section header!
            data_off = struct.unpack_from("<H", payload, 16)[0] - 4
            sec_hdr = payload[:data_off]
            decomp = lzma.decompress(payload[data_off:])
            inner = parse_ffs_sections(decomp)
            new_inner = []
            for istype, ipayload in inner:
                if istype == 0x10:
                    pe_new = bytearray(patch_fn(bytearray(ipayload)))
                    pe_new = bytearray(cr.recompute_pe_checksum(pe_new))
                    assert pefile.PE(data=bytes(pe_new)).verify_checksum(), f"{label}: PE checksum verify failed"
                    new_inner.append(build_section(0x10, bytes(pe_new)))
                    patched_count += 1
                else:
                    new_inner.append(build_section(istype, ipayload))
            rebuilt_inner = b"".join(
                (s + b"\x00" * ((4 - (len(s) % 4)) % 4)) if i < len(new_inner) - 1 else s
                for i, s in enumerate(new_inner)
            )
            comp = lzma_compress_uefi(rebuilt_inner)
            new_secs.append(build_section(0x02, sec_hdr + comp))
        else:
            new_secs.append(build_section(stype, payload))

    if patched_count != 1:
        raise RuntimeError(f"{label}: expected 1 PE32 section, patched {patched_count}")

    new_body = b"".join(
        (s + b"\x00" * ((4 - (len(s) % 4)) % 4)) if i < len(new_secs) - 1 else s
        for i, s in enumerate(new_secs)
    )
    total = hdr_sz + len(new_body)
    if hdr_sz == 32:
        hdr[20] = 0xFF
        hdr[21] = 0xFF
        hdr[22] = 0xFF
        struct.pack_into("<Q", hdr, 24, total)
    else:
        hdr[20] = total & 0xFF
        hdr[21] = (total >> 8) & 0xFF
        hdr[22] = (total >> 16) & 0xFF
    return recompute_ffs_checksums(hdr + new_body)


def rebase_xip_pe32(pe_bytes: bytearray, new_base: int) -> bytearray:
    """Rebase a 32-bit IA32 PE32 XIP image with .reloc to new_base."""
    pe = pefile.PE(data=bytes(pe_bytes))
    old_base = pe.OPTIONAL_HEADER.ImageBase
    delta = (new_base - old_base) & 0xFFFFFFFF
    if delta == 0:
        return pe_bytes

    # Update ImageBase in Optional Header (PE32 offset = PE_off + 0x34)
    pe_off = struct.unpack_from("<I", pe_bytes, 0x3C)[0]
    struct.pack_into("<I", pe_bytes, pe_off + 0x34, new_base)

    # Apply IMAGE_REL_BASED_HIGHLOW (type 3) entries
    reloc_dir = pe.OPTIONAL_HEADER.DATA_DIRECTORY[5]
    if reloc_dir.VirtualAddress == 0 or reloc_dir.Size == 0:
        raise RuntimeError("PEI image missing .reloc directory")

    # Map RVA -> file offset
    def rva_to_off(rva: int) -> int:
        return pe.get_offset_from_rva(rva)

    pos = rva_to_off(reloc_dir.VirtualAddress)
    end = pos + reloc_dir.Size
    applied = 0
    while pos + 8 <= end:
        page_rva, block_sz = struct.unpack_from("<II", pe_bytes, pos)
        if block_sz < 8:
            break
        cnt = (block_sz - 8) // 2
        for i in range(cnt):
            entry = struct.unpack_from("<H", pe_bytes, pos + 8 + i * 2)[0]
            rtype = entry >> 12
            roff = entry & 0x0FFF
            if rtype == 0:
                continue
            elif rtype == 3:  # HIGHLOW
                foff = rva_to_off(page_rva + roff)
                val = struct.unpack_from("<I", pe_bytes, foff)[0]
                struct.pack_into("<I", pe_bytes, foff, (val + delta) & 0xFFFFFFFF)
                applied += 1
            else:
                raise RuntimeError(f"Unsupported relocation type {rtype}")
        pos += block_sz

    pe_bytes = bytearray(cr.recompute_pe_checksum(pe_bytes))
    assert pefile.PE(data=bytes(pe_bytes)).verify_checksum(), "rebased PEI checksum verify failed"
    print(f"    rebased 0x{old_base:08X} -> 0x{new_base:08X} ({applied} HIGHLOW relocs)")
    return pe_bytes


def find_pe32_offset_in_ffs(ffs_raw: bytes) -> int:
    """Return byte offset from start of FFS to the start of its PE32 image ('MZ')."""
    pos = ffs_body_offset(ffs_raw)
    while pos + 4 <= len(ffs_raw):
        pos = (pos + 3) & ~3
        sz = ffs_raw[pos] | (ffs_raw[pos + 1] << 8) | (ffs_raw[pos + 2] << 16)
        stype = ffs_raw[pos + 3]
        if stype == 0x10:
            return pos + 4
        if sz < 4:
            break
        pos += sz
    raise RuntimeError("Uncompressed PE32 section not found in PEI FFS")


# ---------------------------------------------------------------------------
# Binary patches for the 3 Setup-dependent TPM modules
# ---------------------------------------------------------------------------

def patch_pei_policy(pe: bytearray) -> bytearray:
    """Patch TcgPlatformSetupPeiPolicy (0FE9DA53) INSIDE its original 1-arg function
    (RVA 0x03FF) while preserving the entire LocatePpi -> CreateHob -> SetMem ->
    CopyGuid -> InstallPpi flow and keeping ALL .reloc entries untouched:
      1. At RVA 0x04AB (call dword ptr [eax] = GetVariable('Setup')):
         replace `ff 10` with `31 c0` (xor eax, eax -> EFI_SUCCESS, stack balanced
         by existing `add esp, 0x18` at 0x04B0).
      2. At RVA 0x04DF..0x0579 (154 bytes, ZERO .reloc entries):
         write safe dTPM 2.0 defaults directly into HOB ([ebp+0x70]):
           +0x18 TpmSupport=1, +0x19 TpmEnable=1, +0x1E Tpm20Device=1,
           +0x24 DeviceType=1 (dTPM 2.0), +0x2A Tpm20Support=1,
           +0x2F ActivePcrBanks=2 (SHA256).
    """
    p = pefile.PE(data=bytes(pe))
    # Verify NO .reloc entry falls inside 0x04AB..0x04AC or 0x04DF..0x0578
    reloc_dir = p.OPTIONAL_HEADER.DATA_DIRECTORY[5]
    rpos = p.get_offset_from_rva(reloc_dir.VirtualAddress)
    rend = rpos + reloc_dir.Size
    while rpos + 8 <= rend:
        prva, bsz = struct.unpack_from("<II", pe, rpos)
        if bsz < 8:
            break
        for i in range((bsz - 8) // 2):
            e = struct.unpack_from("<H", pe, rpos + 8 + i * 2)[0]
            if (e >> 12) != 0:
                rrva = prva + (e & 0x0FFF)
                assert not (0x04AB <= rrva <= 0x04AC or 0x04DF <= rrva < 0x0579), (
                    f"Reloc entry RVA 0x{rrva:04X} overlaps PeiPolicy patch range!"
                )
        rpos += bsz

    # Patch 1: skip GetVariable('Setup') call at RVA 0x04AB
    off_call = p.get_offset_from_rva(0x04AB)
    assert pe[off_call : off_call + 2] == bytes.fromhex("FF 10"), (
        f"Unexpected call at PeiPolicy 0x04AB: {pe[off_call:off_call+4].hex()}"
    )
    pe[off_call : off_call + 2] = bytes.fromhex("31 C0")  # xor eax, eax

    # Patch 2: direct HOB writes at RVA 0x04DF..0x0579
    off_start = p.get_offset_from_rva(0x04DF)
    off_end = p.get_offset_from_rva(0x0579)
    assert pe[off_start : off_start + 6] == bytes.fromhex("8A 4D E2 8B 45 70"), (
        f"Unexpected insns at PeiPolicy 0x04DF: {pe[off_start:off_start+8].hex()}"
    )
    stub = bytearray()
    stub += bytes.fromhex("8B 45 70")                 # mov eax, dword ptr [ebp+0x70]
    stub += bytes.fromhex("C6 40 18 01")              # TpmSupport = 1
    stub += bytes.fromhex("C6 40 19 01")              # TpmEnable = 1
    stub += bytes.fromhex("C6 40 1E 01")              # Tpm20Device = 1
    stub += bytes.fromhex("C6 40 24 01")              # DeviceType = 1 (dTPM 2.0)
    stub += bytes.fromhex("C6 40 2A 01")              # Tpm20Support = 1
    stub += bytes.fromhex("C7 40 2F 02 00 00 00")     # ActivePcrBanks = 2 (SHA256)
    gap = off_end - off_start
    assert len(stub) <= gap
    pe[off_start : off_end] = stub + b"\x90" * (gap - len(stub))
    print(f"    patched TcgPlatformSetupPeiPolicy @0x04AB & @0x04DF..0x0579 ({len(stub)}B, 0 relocs touched)")
    return pe


def patch_dxe_policy(pe: bytearray) -> bytearray:
    """Patch TcgPlatformSetupPolicy (196CA3D8):
    1. At RVA 0x0824: NOP out `jge 0x08D6` (6 NOPs) so execution ALWAYS falls through
       0x082A (zeroing [rsp+0x110] when InternalDisallowTpmFlag is absent) before 0x0832.
    2. At RVA 0x0899..0x08A8: call cave @0x08D6 (now unreachable) to zero-fill stack
       Setup buffer [rsp+0x60..0xDA] with safe dTPM 2.0 defaults instead of calling
       GetVariable('Setup').
    3. At RVA 0x04F4 (inside UpdateStatusFlags @0x0324, triggered via callback @0x06AC):
       replace `je 0x069F` with unconditional `jmp 0x069F; nop` to completely bypass
       both GetVariable('Setup', 0x7B) at 0x0527 and SetVariable('Setup', 0x7B) at 0x05EE.
    """
    p = pefile.PE(data=bytes(pe))
    # 1. RVA 0x0824: replace `jge 0x08D6` (0F 8D xx xx xx xx) with 6 NOPs
    off_824 = p.get_offset_from_rva(0x0824)
    assert pe[off_824 : off_824 + 2] == bytes.fromhex("0F 8D"), (
        f"Unexpected jge at DxePolicy 0x0824: {pe[off_824:off_824+6].hex()}"
    )
    pe[off_824 : off_824 + 6] = b"\x90" * 6

    # 2. Cave stub at unreachable 0x08D6
    cave_rva = 0x08D6
    cave_off = p.get_offset_from_rva(cave_rva)
    stub = bytearray()
    stub += bytes.fromhex("57 51")                        # push rdi; push rcx (rsp -= 0x10 -> buf at rsp+0x78)
    stub += bytes.fromhex("48 8D 7C 24 78")               # lea rdi, [rsp+0x78]
    stub += bytes.fromhex("31 C0")                        # xor eax, eax
    stub += bytes.fromhex("B9 7B 00 00 00")               # mov ecx, 0x7B
    stub += bytes.fromhex("F3 AA")                        # rep stosb
    stub += bytes.fromhex("48 8D 7C 24 78")               # lea rdi, [rsp+0x78]
    stub += bytes.fromhex("C6 47 09 01")                  # Setup[0x09] = 1 (TpmEnable)
    stub += bytes.fromhex("C6 47 0E 01")                  # Setup[0x0E] = 1 (TpmSupport)
    stub += bytes.fromhex("C6 47 14 01")                  # Setup[0x14] = 1 (Tpm20Device)
    stub += bytes.fromhex("C6 47 15 01")                  # Setup[0x15] = 1 (DeviceType=dTPM2)
    stub += bytes.fromhex("C6 47 1B 01")                  # Setup[0x1B] = 1 (Tpm20Support)
    stub += bytes.fromhex("C6 47 23 02")                  # Setup[0x23] = 2 (ActivePcrBanks=SHA256)
    stub += bytes.fromhex("59 5F")                        # pop rcx; pop rdi
    stub += bytes.fromhex("31 C0")                        # xor eax, eax (EFI_SUCCESS)
    stub += bytes.fromhex("C3")                           # ret
    assert len(stub) < 0xF0
    pe[cave_off : cave_off + len(stub)] = stub

    off_899 = p.get_offset_from_rva(0x0899)
    assert pe[off_899 : off_899 + 5] == bytes.fromhex("48 8D 54 24 38"), (
        f"Unexpected insn at DxePolicy 0x0899: {pe[off_899:off_899+8].hex()}"
    )
    rel = cave_rva - (0x0899 + 5)
    call_bytes = b"\xE8" + struct.pack("<i", rel) + b"\x90" * 10
    assert len(call_bytes) == 15
    pe[off_899 : off_899 + 15] = call_bytes

    # 3. RVA 0x04F2..0x04FA: test dl,dl; je 0x069F -> force jmp 0x069F; nop
    off_4f2 = p.get_offset_from_rva(0x04F2)
    assert pe[off_4f2 : off_4f2 + 4] == bytes.fromhex("84 D2 0F 84"), (
        f"Unexpected branch at DxePolicy 0x04F2: {pe[off_4f2:off_4f2+8].hex()}"
    )
    rel_69f = 0x069F - (0x04F4 + 5)
    pe[off_4f2 + 2 : off_4f2 + 8] = b"\xE9" + struct.pack("<i", rel_69f) + b"\x90"

    print(f"    patched TcgPlatformSetupPolicy @0x0824 (6 NOPs), @0x0899->0x{cave_rva:X} ({len(stub)}B), @0x04F4->0x069F (bypass Setup RW)")
    return pe


def patch_tcg2_dxe(pe: bytearray) -> bytearray:
    """Patch Tcg2Dxe (39045756):
    At RVA 0x36E3: skip GetVariable('Setup') (`ff 50 48` -> `31 c0 90`).
    At RVA 0x36EB: force r8d=1 instead of reading uninitialized [rsp+0x98].
    """
    p = pefile.PE(data=bytes(pe))
    off_call = p.get_offset_from_rva(0x36E3)
    assert pe[off_call : off_call + 3] == bytes.fromhex("FF 50 48"), (
        f"Unexpected insn at Tcg2Dxe 0x36E3: {pe[off_call:off_call+6].hex()}"
    )
    pe[off_call : off_call + 3] = bytes.fromhex("31 C0 90")

    off_mov = p.get_offset_from_rva(0x36EB)
    assert pe[off_mov : off_mov + 9] == bytes.fromhex("44 0F B6 84 24 98 00 00 00"), (
        f"Unexpected insn at Tcg2Dxe 0x36EB: {pe[off_mov:off_mov+9].hex()}"
    )
    pe[off_mov : off_mov + 9] = bytes.fromhex("41 B8 01 00 00 00 90 90 90")  # mov r8d, 1; 3 NOPs
    print("    patched Tcg2Dxe @0x36E3 (skip Setup GetVariable) & @0x36EB (r8d=1)")
    return pe


def patch_tpm20_platform_dxe(pe: bytearray) -> bytearray:
    """Patch Tpm20PlatformDxe (0718AD81):
    At RVA 0x5698: skip GetVariable('Setup') (`ff 50 48` -> `31 c0 90`).
    At RVA 0x5788: skip SetVariable('Setup') (`ff 50 58` -> `31 c0 90`).
    """
    p = pefile.PE(data=bytes(pe))
    off_get = p.get_offset_from_rva(0x5698)
    assert pe[off_get : off_get + 3] == bytes.fromhex("FF 50 48"), (
        f"Unexpected insn at Tpm20PlatformDxe 0x5698: {pe[off_get:off_get+6].hex()}"
    )
    pe[off_get : off_get + 3] = bytes.fromhex("31 C0 90")

    off_set = p.get_offset_from_rva(0x5788)
    assert pe[off_set : off_set + 3] == bytes.fromhex("FF 50 58"), (
        f"Unexpected insn at Tpm20PlatformDxe 0x5788: {pe[off_set:off_set+6].hex()}"
    )
    pe[off_set : off_set + 3] = bytes.fromhex("31 C0 90")
    print("    patched Tpm20PlatformDxe @0x5698 (skip Setup GetVariable) & @0x5788 (skip Setup SetVariable)")
    return pe


def patch_tcg_smm(pe: bytearray) -> bytearray:
    """Patch TcgSmm (FD93F9E1) at RVA 0x11D6..0x1231:
    Bypass GetVariable('Setup') (size 0x7B), force DeviceType=1 (dTPM 2.0),
    and fall straight through to SwDispatch->Register(SW SMI 0x35).
    """
    p = pefile.PE(data=bytes(pe))
    off_11d6 = p.get_offset_from_rva(0x11D6)
    off_1231 = p.get_offset_from_rva(0x1231)
    assert pe[off_11d6 : off_11d6 + 4] == bytes.fromhex("48 8D 84 24"), (
        f"Unexpected insn at TcgSmm 0x11D6: {pe[off_11d6:off_11d6+8].hex()}"
    )
    # Verify target at 0x122B: mov byte ptr [rip+0x3bf], al (88 05 BF 03 00 00)
    off_122b = p.get_offset_from_rva(0x122B)
    assert pe[off_122b : off_122b + 6] == bytes.fromhex("88 05 BF 03 00 00"), (
        f"Unexpected store at TcgSmm 0x122B: {pe[off_122b:off_122b+6].hex()}"
    )
    # At 0x11D6: mov al, 1; jmp 0x122B; NOP fill until 0x122B
    gap = off_122b - off_11d6
    repl = bytes.fromhex("B0 01") + b"\xE9" + struct.pack("<i", 0x122B - (0x11D6 + 7))
    repl += b"\x90" * (gap - len(repl))
    pe[off_11d6 : off_122b] = repl
    print(f"    patched TcgSmm @0x11D6..0x122B (forced DeviceType=1, SW SMI 0x35 always registered)")
    return pe


def build_snowmod_tpm_acpi_ffs(efi_path: pathlib.Path) -> bytearray:
    """Wrap SnowModTpmAcpiDxe.efi into an LZMA-compressed FFS DXE driver file."""
    pe_bytes = bytearray(efi_path.read_bytes())
    pe_bytes = bytearray(cr.recompute_pe_checksum(pe_bytes))
    assert pefile.PE(data=bytes(pe_bytes)).verify_checksum(), "SnowModTpmAcpiDxe PE checksum verify failed"
    depex_payload = b"\x02" + EFI_ACPI_TABLE_PROTOCOL_GUID + b"\x08"  # PUSH EFI_ACPI_TABLE_PROTOCOL; END
    sec_depex = build_section(0x13, depex_payload)  # EFI_SECTION_DXE_DEPEX
    sec_pe = build_section(0x10, bytes(pe_bytes))     # EFI_SECTION_PE32
    sec_ui = build_section(0x15, "SnowModTpmAcpiDxe\x00".encode("utf-16le"))

    def pad4(b: bytes) -> bytes:
        return b + b"\x00" * ((4 - (len(b) % 4)) % 4)

    inner = pad4(sec_depex) + pad4(sec_pe) + sec_ui
    comp = lzma_compress_uefi(inner)
    guid_hdr = LZMA_CUSTOM_GUID + struct.pack("<HH", 0x0018, 0x0001)  # DataOffset=0x18, ProcessingRequired=1
    outer_sec = build_section(0x02, guid_hdr + comp)
    total = 24 + len(outer_sec)
    hdr = bytearray(24)
    hdr[0:16] = SNOWMOD_TPM_ACPI_GUID
    hdr[18] = 0x07  # EFI_FV_FILETYPE_DRIVER
    hdr[19] = 0x40  # FFS_ATTRIB_CHECKSUM
    hdr[20] = total & 0xFF
    hdr[21] = (total >> 8) & 0xFF
    hdr[22] = (total >> 16) & 0xFF
    hdr[23] = 0xF8  # EFI_FILE_HEADER_VALID | EFI_FILE_DATA_VALID | ... (standard active state)
    return recompute_ffs_checksums(hdr + outer_sec)


# ---------------------------------------------------------------------------
# FV rebuild helpers
# ---------------------------------------------------------------------------

def rebuild_fv_bb_with_peis(rom: bytearray, pei_ffs_list: list[tuple[str, bytearray]]) -> None:
    """Inject XIP PEI modules into FV_BB immediately before the trailing Pad file,
    rebasing each PE32 image's .reloc to its exact final flash address (0xFF000000 + pe_off)."""
    fv_off, fv_len, hdr_len = find_fv(rom, FV_BB_GUID)
    files = parse_fv_files(rom, fv_off, fv_len, hdr_len)
    # Last 2 files must be: trailing Pad file, then Volume Top File (1BA0062E)
    vtf = files[-1]
    pad = files[-2]
    assert vtf["guid"].startswith("1BA0062E"), f"Last FV_BB file is not VTF: {vtf['guid']}"
    assert pad["ftype"] == 0xF0, f"Second-to-last FV_BB file is not Pad: type=0x{pad['ftype']:02X}"

    insert_pos = pad["off"]
    vtf_pos = vtf["off"]
    print(f"  FV_BB @0x{fv_off:06X}: insert_pos=0x{insert_pos:06X}, pad_size=0x{pad['size']:X}, vtf_pos=0x{vtf_pos:06X}")

    cur = insert_pos
    for name, raw_ffs in pei_ffs_list:
        cur = (cur + 7) & ~7
        ffs = bytearray(raw_ffs)
        pe_rel = find_pe32_offset_in_ffs(ffs)
        pe_abs_flash = 0xFF000000 + cur + pe_rel
        # Extract PE32 bytes from FFS, rebase (and patch if PeiPolicy), write back
        pe_sz_off = pe_rel - 4
        pe_sz = (ffs[pe_sz_off] | (ffs[pe_sz_off + 1] << 8) | (ffs[pe_sz_off + 2] << 16)) - 4
        pe_buf = bytearray(ffs[pe_rel : pe_rel + pe_sz])
        pe_buf = rebase_xip_pe32(pe_buf, pe_abs_flash)
        if name == "TcgPlatformSetupPeiPolicy":
            pe_buf = patch_pei_policy(pe_buf)
            pe_buf = bytearray(cr.recompute_pe_checksum(pe_buf))
            assert pefile.PE(data=bytes(pe_buf)).verify_checksum(), "PeiPolicy PE checksum verify failed"
        assert len(pe_buf) == pe_sz
        ffs[pe_rel : pe_rel + pe_sz] = pe_buf
        recompute_ffs_checksums(ffs)
        if cur + len(ffs) + 24 > vtf_pos:
            raise RuntimeError(f"FV_BB out of space at {name}!")
        rom[cur : cur + len(ffs)] = ffs
        print(f"    + PEI {name:28s} @0x{cur:06X} (len=0x{len(ffs):X}, PE=0x{pe_abs_flash:08X})")
        cur += len(ffs)
        # Align gap with 0xFF bytes up to next 8-byte boundary
        pad_end = (cur + 7) & ~7
        for j in range(cur, pad_end):
            rom[j] = 0xFF
        cur = pad_end

    # Rebuild trailing Pad file covering [cur .. vtf_pos)
    new_pad_sz = vtf_pos - cur
    assert new_pad_sz >= 24, f"FV_BB pad too small: 0x{new_pad_sz:X}"
    new_pad = cr.build_ffs_pad(new_pad_sz)
    rom[cur:vtf_pos] = new_pad
    cr.update_fv_checksum(rom, fv_off, hdr_len)
    print(f"    FV_BB new trailing pad @0x{cur:06X} len=0x{new_pad_sz:X} (VTF untouched @0x{vtf_pos:06X})")


def _ffs_data_alignment(ffs_hdr: bytes | bytearray) -> int:
    """Decode required FFS data alignment (relative to FV base) from header attributes."""
    attrs = ffs_hdr[19]
    code = ((attrs >> 3) & 0x07) | ((attrs >> 1) & 0x08 if (attrs & 0x02) else 0)
    # Standard UEFI FFS_ATTRIB_DATA_ALIGNMENT bits [5:3]:
    #   0=1, 1=16, 2=128, 3=512, 4=1K, 5=4K, 6=32K, 7=64K
    tbl = [1, 16, 128, 512, 1024, 4096, 32768, 65536]
    return tbl[(attrs >> 3) & 0x07]


def _align_ffs_append(buf: bytearray, fv_off: int, start_pos: int, ffs_raw: bytes | bytearray) -> None:
    """Append an FFS file to buf, inserting a valid FFS Pad file if needed to satisfy
    8-byte header alignment and FFS_ATTRIB_DATA_ALIGNMENT for the file body (offset + 24)."""
    # First 8-byte align start of FFS header
    cur_pos = start_pos + len(buf)
    rem8 = (8 - (cur_pos % 8)) % 8
    if rem8:
        buf += b"\xff" * rem8
        cur_pos += rem8

    req = _ffs_data_alignment(ffs_raw)
    if req > 8:
        hdr_sz = ffs_body_offset(ffs_raw)
        body_rel = (cur_pos - fv_off) + hdr_sz
        mis = body_rel % req
        if mis != 0:
            need = req - mis
            # Pad file must be >= 24 bytes and multiple of 8
            if need < 24:
                need += req
            pad = cr.build_ffs_pad(need)
            buf += pad
            cur_pos += need
            assert ((cur_pos - fv_off) + hdr_sz) % req == 0

    buf += bytes(ffs_raw)


def rebuild_fv_main(
    rom: bytearray,
    replacements: dict[str, bytearray],
    additions: list[tuple[str, bytearray]],
) -> None:
    """Replace existing FFS files by GUID and append new FFS files into FV_MAIN free space,
    preserving FFS_ATTRIB_DATA_ALIGNMENT for every file."""
    fv_off, fv_len, hdr_len = find_fv(rom, FV_MAIN_GUID)
    fv_end = fv_off + fv_len
    files = parse_fv_files(rom, fv_off, fv_len, hdr_len)
    for guard_f in files[1:]:
        g_raw = bytes(guard_f["raw"])
        g_attr = g_raw[0x13] if len(g_raw) >= 24 else 0
        if guard_f["ftype"] == 0x00:
            raise RuntimeError(f"FV_MAIN contains bare RAW/_FIT_ file ({guard_f['guid']}); refusing full repack")
        if g_attr & 0x04:
            raise RuntimeError(f"FV_MAIN contains FFS_ATTRIB_FIXED file ({guard_f['guid']}); refusing full repack")
        if guard_f["guid"].upper() == "17088572-377F-44EF-8F4E-B09FFF46A070" or b"MPDT" in g_raw:
            raise RuntimeError(f"FV_MAIN contains microcode/MPDT file ({guard_f['guid']}); refusing full repack")

    # Rebuild file stream in-place starting at first file offset
    start_pos = files[0]["off"]
    replaced = set()
    buf = bytearray()

    for idx, f in enumerate(files):
        if idx == 0:
            # Always preserve the very first file (often the Pad hosting FV_EXT_HEADER!)
            buf += bytes(f["raw"])
            continue
        if f["ftype"] == 0xF0:
            # Skip subsequent old pad files; alignment pads are regenerated cleanly below
            continue
        g = f["guid"]
        if g in replacements:
            data = bytes(replacements[g])
            _align_ffs_append(buf, fv_off, start_pos, data)
            replaced.add(g)
            print(f"    ~ replace {g} (0x{len(f['raw']):X} -> 0x{len(data):X})")
        else:
            _align_ffs_append(buf, fv_off, start_pos, f["raw"])

    missing_rep = set(replacements) - replaced
    if missing_rep:
        raise RuntimeError(f"FV_MAIN replacement GUIDs not found: {missing_rep}")

    existing_guids = {f["guid"] for f in files}
    for name, ffs_raw in additions:
        g = str(uuid.UUID(bytes_le=bytes(ffs_raw[:16]))).upper()
        if g in existing_guids:
            print(f"    = skip existing {name} ({g})")
            continue
        _align_ffs_append(buf, fv_off, start_pos, ffs_raw)
        print(f"    + inject  {name:28s} ({g}, len=0x{len(ffs_raw):X})")

    avail = fv_end - start_pos
    if len(buf) > avail:
        raise RuntimeError(f"FV_MAIN overflow: need 0x{len(buf):X} > avail 0x{avail:X}")
    rom[start_pos : start_pos + len(buf)] = buf
    # Fill remaining free space with 0xFF
    rom[start_pos + len(buf) : fv_end] = b"\xff" * (avail - len(buf))
    cr.update_fv_checksum(rom, fv_off, hdr_len)
    print(f"    FV_MAIN free after rebuild: 0x{avail - len(buf):X} ({(avail - len(buf)) / 1024:.1f} KB)")


def hash_file(p: pathlib.Path) -> tuple[str, str]:
    d = p.read_bytes()
    return hashlib.md5(d).hexdigest(), hashlib.sha256(d).hexdigest()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    efi_path = BUILD_DIR / "SnowModTpmAcpiDxe.efi"
    if not efi_path.exists():
        raise RuntimeError(f"Missing compiled driver: {efi_path}")

    print("[1] Parsing donor ROM:", DONOR_ROM)
    donor = DONOR_ROM.read_bytes()
    d_bb_off, d_bb_len, d_bb_hdr = find_fv(donor, FV_BB_GUID)
    d_bb_files = parse_fv_files(donor, d_bb_off, d_bb_len, d_bb_hdr)
    d_mn_off, d_mn_len, d_mn_hdr = find_fv(donor, FV_MAIN_GUID)
    d_mn_files = parse_fv_files(donor, d_mn_off, d_mn_len, d_mn_hdr)

    pei_ffs = [(name, extract_ffs_by_guid(d_bb_files, g)["raw"]) for name, g in PEI_GUIDS]

    # Prepare patched DXE/SMM additions
    dxe_additions: list[tuple[str, bytearray]] = []
    for name, g in DXE_SMM_INJECT:
        raw = bytearray(extract_ffs_by_guid(d_mn_files, g)["raw"])
        if name == "TcgPlatformSetupPolicy":
            raw = patch_pe_inside_ffs(raw, patch_dxe_policy, name)
        elif name == "TcgSmm":
            raw = patch_pe_inside_ffs(raw, patch_tcg_smm, name)
        elif name == "Tcg2Dxe":
            raw = patch_pe_inside_ffs(raw, patch_tcg2_dxe, name)
        elif name == "Tpm20PlatformDxe":
            raw = patch_pe_inside_ffs(raw, patch_tpm20_platform_dxe, name)
        dxe_additions.append((name, raw))

    # Add SnowModTpmAcpiDxe
    dxe_additions.append(("SnowModTpmAcpiDxe", build_snowmod_tpm_acpi_ffs(efi_path)))

    both_reps = {g.upper(): extract_ffs_by_guid(d_mn_files, g)["raw"] for _, g in DXE_REPLACE_BOTH}
    ev3_reps = {**both_reps, **{g.upper(): extract_ffs_by_guid(d_mn_files, g)["raw"] for _, g in EV3_REPLACE}}
    ev3_adds = dxe_additions + [(name, extract_ffs_by_guid(d_mn_files, g)["raw"]) for name, g in EV3_INJECT_SB]

    # Build Target 1: TF-V3.0
    print("\n[2] Building TFZH_V30_TPM_TEST.ROM ...")
    tf3 = bytearray(TF3_ROM.read_bytes())
    rebuild_fv_bb_with_peis(tf3, pei_ffs)
    rebuild_fv_main(tf3, both_reps, dxe_additions)
    out_tf3 = OUT_DIR / "TFZH_V30_TPM_TEST.ROM"
    out_tf3_8m = OUT_DIR / "TFZH_V30_TPM_TEST_8M.bin"
    out_tf3.write_bytes(tf3)
    out_tf3_8m.write_bytes(tf3[0x800000:])
    assert tf3[:0x800000] == TF3_ROM.read_bytes()[:0x800000], "IFD/ME modified!"

    # Build Target 2: EV3-V1.23
    print("\n[3] Building EV3V123ZH_TPM_TEST.ROM ...")
    ev3 = bytearray(EV3_ROM.read_bytes())
    rebuild_fv_bb_with_peis(ev3, pei_ffs)
    rebuild_fv_main(ev3, ev3_reps, ev3_adds)
    out_ev3 = OUT_DIR / "EV3V123ZH_TPM_TEST.ROM"
    out_ev3_8m = OUT_DIR / "EV3V123ZH_TPM_TEST_8M.bin"
    out_ev3.write_bytes(ev3)
    out_ev3_8m.write_bytes(ev3[0x800000:])
    assert ev3[:0x800000] == EV3_ROM.read_bytes()[:0x800000], "IFD/ME modified!"

    print("\n[4] Checksums:")
    for p in (out_tf3, out_tf3_8m, out_ev3, out_ev3_8m):
        md5, sha = hash_file(p)
        print(f"  {p.name:28s} | size={p.stat().st_size:8d} | MD5={md5} | SHA256={sha}")


if __name__ == "__main__":
    main()
