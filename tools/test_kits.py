"""发行包离线验收。不会启动 FPT。"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import argparse
import subprocess
import flash_kit as kit
import board_metadata as bm
import efi_kit


def verify(gui=None, source=None):
    kit.build(check=True)
    boards_data = json.loads((kit.COMMON/"boards.json").read_bytes())
    bm.validate_manifest(boards_data, require_reviewed=True, check_top_level=True)
    by_board = {e["board"]: e for e in boards_data["boards"]}
    manifest = json.loads((kit.ROOT/"manifest.json").read_bytes())
    boards = manifest["boards"]
    releases = {}
    with TemporaryDirectory() as tmp:
        for board in boards:
            entry = by_board[board["id"]]
            pc = entry["flash_precheck"]
            folder = kit.ROOT/board["id"]
            cfg = json.loads((folder/"board.json").read_bytes())
            assert board == {k:v for k,v in cfg.items() if k != "tools"}
            assert cfg["fid"] == entry["fid"]
            assert cfg["status"] == entry["status"]
            assert cfg["sockets"] == entry["sockets"] == pc["expected_sockets"]
            assert cfg["expectedMemory"] == pc["expected_memory"]
            assert cfg["expectedProductRegex"] == pc["expected_product_regex"]
            assert cfg["sharedFidSiblings"] == pc["shared_fid_siblings"]
            assert cfg["pcbCheckNote"] == pc["pcb_check_note"]
            assert cfg["dangerProductRegex"] == pc["danger_product_regex"]
            assert cfg["dangerVersionRegex"] == pc["danger_version_regex"]
            assert cfg["dangerBiosDate"] == pc["danger_bios_date"]
            expected_compat = pc.get("compatible_fids") or []
            assert cfg.get("compatibleFids", []) == expected_compat
            assert ("compatibleFids" in cfg) == bool(expected_compat)
            with TemporaryDirectory(dir=tmp) as stage:
                target = Path(stage)
                kit.stage(cfg, target)
                assert not any(p.name.lower().startswith(("backup","verify","tmp","diag")) for p in target.iterdir())
                assert not list(target.glob("FLASH_WINDOWS*.bat"))
                assert not list(target.glob("SNOWMOD_*.bat"))
                assert not list(target.glob("WIN10_11_MCUPDATE_TOGGLE*.bat"))
                assert (target/kit.COMPAT_BAT).read_bytes() == (kit.ROOT/"tools"/kit.COMPAT_BAT).read_bytes()
                assert (target/kit.FLASH_BAT).exists() == cfg["flash"]["biosOnly"]
                if cfg["flash"]["biosOnly"]:
                    for name in kit.STAGE_TOOLS:
                        assert (target/name).read_bytes() == (kit.ROOT/"tools"/name).read_bytes(), name
                for v in board["variants"]:
                    assert kit.allowed(v["name"]) and kit.digest(target/v["name"]) == v["sha256"]
                    tag = v["url"].split("/")[-2]
                    releases.setdefault(tag, []).append(dict(name=v["name"], size=v["size"],
                        digest="sha256:"+v["sha256"], browser_download_url=v["url"]))
        if gui:
            if sys.platform == "win32":
                import test_compat
                test_compat.test(gui)
            assert json.loads((gui/"manifest.json").read_bytes())["boards"] == boards
            fixture = Path(tmp)/"releases.json"
            fixture.write_bytes(kit.encode([dict(tag_name=t,assets=a) for t,a in releases.items()]))
            out = Path(tmp)/"gui.json"
            subprocess.run(["node",gui/"scripts/build-manifest.mjs","--boards",kit.COMMON/"boards.json",
                            "--releases",fixture,"--out",out],check=True)
            assert json.loads(out.read_bytes())["boards"] == boards
        if source:
            board = "Angxun-X99-P8D3"
            usb = Path(tmp)/"efi"
            efi_kit.prepare(board, usb, source=source)
            assert not (usb/"flash.nsh").exists()
            raw = (kit.ROOT/board/"原厂底包/XP8D3005.bin").read_bytes()[-8*kit.M:]
            (usb/"orig.bin").write_bytes(raw)
            (usb/"check.bin").write_bytes(raw[:-1])
            try:
                efi_kit.prepare(board, usb, image="P8D3ZH_8M.bin")
            except ValueError as exc:
                assert "Backup mismatch" in str(exc)
            else:
                raise AssertionError("Short EFI backup accepted")
            (usb/"check.bin").write_bytes(raw)
            efi_kit.prepare(board, usb, image="P8D3ZH_8M.bin")
            assert (usb/"flash.nsh").read_text().count(" -f target.bin -bios") == 1
            print("EFI staged (no execution)")
    print("PASS",len(boards),"kits",sum(map(len,releases.values())),"images")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--gui",type=Path)
    p.add_argument("--source",type=Path)
    verify(**vars(p.parse_args()))
