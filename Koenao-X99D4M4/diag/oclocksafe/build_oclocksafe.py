#!/usr/bin/env python3
"""D4M4 V1.13 X99M4004 experimental OC_LOCK diagnostic (8 MiB only).
Never overwrite the input. Exact repository main sweet-spot SHA-256 required.
"""
import hashlib, pathlib, struct, sys, uuid

BASE_SHA="1c7df86fe1285132229af9e273316451c26d74f87b94cf997f957f5fc971770e"
PE_SHA="09b55f8c45d6b81b8affbbf2666cd9a29bf2f30f7574d3bb1bd7e9bd02aac17c"
GUID=uuid.UUID("A134C001-0001-4C34-9A00-000000000001").bytes_le
OLD=bytes.fromhex("48 0f ba f3 14 b9 94 01 00 00 48 8b d3 48 8b c3 48 c1 ea 20 0f 30 0f 32 48 c1 e2 20 48 0b c2")
START=0x11B31
END=0x11B50
DEST=0x11F8B
def sha(b):return hashlib.sha256(b).hexdigest()
def peinfo(pe):
    e=struct.unpack_from("<I",pe,0x3c)[0]
    assert pe[e:e+4]==b"PE\x00\x00"
    assert struct.unpack_from("<H",pe,e+4)[0]==0x8664
    assert struct.unpack_from("<H",pe,e+24)[0]==0x20b
    imagebase=struct.unpack_from("<Q",pe,e+24+24)[0]
    assert imagebase==0x10000
    n=struct.unpack_from("<H",pe,e+6)[0]
    s=e+24+struct.unpack_from("<H",pe,e+20)[0]
    secs={}
    for i in range(n):
        pos=s+40*i
        name=bytes(pe[pos:pos+8]).rstrip(b"\0")
        vs,rva,sz,raw=struct.unpack_from("<IIII",pe,pos+8)
        secs[name]=(imagebase+rva,raw,sz)
    return e+0x58,secs[b".text"]
def checksum(pe,off):
    q=bytearray(pe);struct.pack_into("<I",q,off,0)
    if len(q)%2:q.append(0)
    acc=0
    for (w,) in struct.iter_unpack("<H",q):
        acc+=w;acc=(acc&65535)+(acc>>16)
    acc=(acc&65535)+(acc>>16)
    return acc+len(pe)
def build(base):
    assert len(base)==0x800000 and sha(base)==BASE_SHA,"Unrecognized base"
    f=0x3b8ea0
    assert base[f:f+16]==GUID,"Unexpected A134 FFS GUID at verified offset"
    hdr=base[f:f+24]; sz=int.from_bytes(hdr[20:23],"little")
    assert hdr[17]==0xaa and hdr[18:20]==bytes([7,0]) and hdr[23]==0xf8
    assert (sum(hdr)-hdr[17]-hdr[23])&255==0
    p=f+24
    # DEPEX, PE32, UI; preserve every section header and size.
    assert base[p+3]==0x13 and int.from_bytes(base[p:p+3],"little")==40
    p+=40
    size=int.from_bytes(base[p:p+3],"little");assert base[p+3]==0x10 and size==14852
    pe_start=p+4;pe=bytearray(base[pe_start:pe_start+size-4])
    assert sha(pe)==PE_SHA
    off,(text_va,text_raw,text_sz)=peinfo(pe)
    assert struct.unpack_from("<I",pe,off)[0]==checksum(pe,off)
    def pos(va):
        assert text_va<=va<text_va+text_sz
        return text_raw+va-text_va
    i,j=pos(START),pos(END)
    assert j-i==31 and pe[i:j]==OLD
    assert pe[pos(0x11B2A):i]==bytes.fromhex("48 0f ba e3 14 73 1f")
    assert pe[pos(DEST):pos(DEST)+6]==bytes.fromhex("89 15 3f 38 00 00")
    assert pe[pos(END):pos(END)+2]==b"\x33\xc0"
    # Locked only: diagnostic 0x10000, go directly to existing diagnostic exit.
    # Original JAE still jumps to original code when the lock bit is clear.
    insn=b"\xba"+struct.pack("<I",0x10000)+b"\xe9"+struct.pack("<i",DEST-(START+10))
    patch=insn+b"\x90"*(len(OLD)-len(insn))
    assert len(patch)==len(OLD)
    pe[i:j]=patch
    struct.pack_into("<I",pe,off,checksum(pe,off))
    assert struct.unpack_from("<I",pe,off)[0]==checksum(pe,off)
    out=bytearray(base);out[pe_start:pe_start+len(pe)]=pe
    changes=[k for k,(a,b) in enumerate(zip(base,out)) if a!=b]
    allowed=set(range(pe_start+i,pe_start+j))|set(range(pe_start+off,pe_start+off+4))
    assert set(changes)<=allowed and changes
    assert out[f:f+24]==hdr and len(out)==len(base)
    print(f"FFS={f:#x}, PE={pe_start:#x}, PE checksum={struct.unpack_from('<I',pe,off)[0]:#x}, changed bytes={len(changes)}, span={min(changes):#x}..{max(changes):#x}")
    return bytes(out),bytes(pe)
if __name__=="__main__":
    inp=pathlib.Path('main_base.bin');out=pathlib.Path('D4M4ZH_DIAG_OCLOCKSAFE_8M.bin')
    assert inp.resolve()!=out.resolve()
    image,pe=build(inp.read_bytes());out.write_bytes(image);pathlib.Path('patched.efi').write_bytes(pe)
    print("SHA256",sha(image),"MD5",hashlib.md5(image).hexdigest())
