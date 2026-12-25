"""维护独立的 FPT 候选库，仅下载和静态验证。"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def check(data, expected):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("SHA256 mismatch")


def verify(item, library, fetch):
    key = item["id"]
    if not re.fullmatch(r"[A-Za-z0-9.-]+", key) or key in (".", ".."):
        raise ValueError(key)
    archive = library/(key + ".7z")
    source = item["source"]
    members = {}
    if "url" in source:
        url = source["url"]
        if not url.startswith("https://raw.githubusercontent.com/mostav02/Remove_IntelME_FPT/"):
            raise ValueError("Unknown download host")
        if fetch and not archive.exists():
            with urllib.request.urlopen(url, timeout=60) as response:
                data = response.read(16*1024*1024)
            check(data, source["sha256"])
            archive.write_bytes(data)
        check(archive.read_bytes(), source["sha256"])
        if fetch:
            for name in subprocess.check_output(["tar","-tf",archive],timeout=30).decode().splitlines():
                match = re.fullmatch(r"Flash Programming Tool/(WIN64|Windows64|EFI64|EFI|DOS)/([\w.]+)", name)
                if match:
                    platform = match[1].lower()
                    folder = "win64" if platform.startswith("win") else platform[:3]
                    members[folder+"/"+match[2]] = name
    for file in item["files"]:
        name = file["path"]
        if not re.fullmatch(r"(win64|dos|efi)/[a-zA-Z0-9_]+\.(exe|DLL|dll|txt|efi)", name):
            raise ValueError(name)
        dest = library/"candidates"/key/name
        if fetch and not dest.exists():
            if "origin" in source:
                raw = (ROOT/"_work/batch_20261223/extract/e097/E097_flashtool_208/FPTWIN/64"/dest.name).read_bytes()
            else:
                raw = subprocess.check_output(["tar","-xOf",archive,members[name]],timeout=30)
            check(raw, file["sha256"])
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes(raw)
        check(dest.read_bytes(), file["sha256"])
    print(key, item["version"], len(item["files"]), "files OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--library",type=Path,default=ROOT.parent/"FPT-Library")
    parser.add_argument("--fetch", action="store_true",help="补齐缺少的文件，不覆盖现有文件")
    parser.add_argument("--id")
    args = parser.parse_args()
    catalog = json.loads((ROOT/"common/fpt-catalog.json").read_bytes())
    targets = [v for v in catalog if not args.id or args.id == v["id"]]
    if not targets:
        parser.error("Unknown tool ID")
    if args.fetch:
        args.library.mkdir(parents=True,exist_ok=True)
    for item in targets:
        verify(item,args.library,args.fetch)

