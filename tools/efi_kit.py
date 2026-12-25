"""从已登记的厂商工具生成离线介质。此程序不会启动 EFI 或操作 SPI。"""
import argparse
import json
import shutil
from pathlib import Path
from flash_kit import ROOT, M, digest, build

# 厂商介质指纹仅用于来源核对，不能代替实机兼容性测试。
PROFILES = {
    "Angxun-X99-P8D3": {
        "BOOT/bootx64.efi": "a1010b636dbf607c26919794c75bab7bad52754605a7e460e5573425dcd46ec9",
        "ROM/fpt.efi": "901708ec72aba3d4f67eafc115a1d1837f3c5864e7a9af28cc9317c793f00ea7",
        "ROM/fparts.txt": "19a9f2b82be2b47b210f70267109048e52eff5ae65e272cdcf310d35da5ede76",
    }
}


def script(path, lines):
    with path.open("x", encoding="ascii", newline="\r\n") as f:
        f.write("@echo -off\n" + "\n".join(lines) + "\n")


def checked(*commands):
    return [line for cmd in commands for line in (cmd, "if not %lasterror% == 0 then", "  goto failed", "endif")]


def prepare(board, media, source=None, image=None):
    if board not in PROFILES:
        raise ValueError("No registered EFI profile")
    build(board, check=True)
    directory = ROOT / board
    cfg = json.loads((directory/"board.json").read_bytes())
    if cfg["flash"]["programmerOnly"] or not cfg["flash"]["biosOnly"]:
        raise ValueError("Unsupported layout")
    media.mkdir(exist_ok=True, parents=True)
    if not image and any(media.iterdir()):
        raise ValueError("Use empty staging directory")
    for relative, sha in PROFILES[board].items():
        target = media/("EFI/BOOT/BOOTX64.EFI" if relative.startswith("BOOT/") else Path(relative).name)
        if not image:
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(source/relative, target)
        if digest(target) != sha:
            raise ValueError("EFI tool mismatch: " + relative)
    if not image:
        script(media/"startup.nsh", ["echo SnowMod " + board, "echo Select the USB filesystem and run backup.nsh manually."])
        script(media/"backup.nsh", [
            "if exist orig.bin then", "  goto failed", "endif",
            "if exist check.bin then", "  goto failed", "endif",
            *checked("fpt.efi -i", "fpt.efi -d orig.bin -bios", "fpt.efi -d check.bin -bios"),
            "echo Return to the host for verification.", "goto done", ":failed",
            "echo STOP. Backup incomplete or already present.", ":done"])
        return
    v = next(v for v in cfg["variants"] if v["name"] == image and v["role"].startswith("bios_8m_"))
    raw = (media/"orig.bin").read_bytes()
    if len(raw) != 8*M or raw != (media/"check.bin").read_bytes() or len(set(raw)) < 32:
        raise ValueError("Backup mismatch")
    if not cfg["fid"] or cfg["fid"].encode("ascii") not in raw:
        raise ValueError("Cannot confirm FID in backup")
    if any((media/n).exists() for n in ("flash.nsh","target.bin","verify.bin")):
        raise ValueError("Already staged")
    shutil.copyfile(directory/image, media/"target.bin")
    if digest(media/"target.bin") != v["sha256"]:
        raise ValueError("Bad target")
    shutil.copyfile(directory/"board.json", media/"board.json")
    script(media/"flash.nsh", [
        "echo " + board + "  " + image,
        "if not x%1 == x" + board + " then", "  goto failed", "endif",
        "if exist verify.bin then", "  goto failed", "endif",
        *checked("fpt.efi -i", "fpt.efi -verify orig.bin -bios", "fpt.efi -verify check.bin -bios",
                 "fpt.efi -f target.bin -bios", "fpt.efi -d verify.bin -bios",
                 "fpt.efi -verify target.bin -bios"),
        "echo FPT verified. Compare verify.bin SHA256 with board.json.", "goto done",
        ":failed", "echo STOP. If writing started DO NOT REBOOT.", ":done"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("board", choices=list(PROFILES))
    p.add_argument("media", type=Path)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--source", type=Path)
    mode.add_argument("--image")
    args = p.parse_args()
    prepare(**vars(args))
