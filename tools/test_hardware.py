"""硬件资料与套件合并的离线测试，仅使用虚构板型和占位文件。"""
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import flash_kit as kit
import hardware


def record(name, **specs):
    return {"boardId": name, "hardware": {
        **specs, "evidence": [{
            "fields": [field for key, value in specs.items()
                       for field in hardware.field_paths(value, key)],
            "source": "https://example.org/manual",
            "confidence": "community"
        }]
    }}


class HardwareTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.common = self.root / "common"
        self.directory = self.common / "hardware"
        self.directory.mkdir(parents=True)
        shutil.copy(kit.COMMON / "hardware.schema.json", self.common)
        self.entries = [
            {"board": name, "fid": "DEMO1234", "flash_size_mb": 16,
             "flash_precheck": {"expected_memory": memory}}
            for name, memory in [("Demo-A", "DDR3"), ("Demo-B", "ANY")]
        ]
        self.path = self.directory / "Demo-A.json"

    def load(self):
        return hardware.load_catalog(self.common, self.entries)

    def test_example(self):
        guide = (kit.COMMON / "hardware/README.md").read_text(encoding="utf-8")
        self.path.write_text(guide.split("~~~json\n")[1].split("~~~")[0], encoding="utf-8")
        self.assertEqual(self.load()["Demo-A"]["memory"]["types"], ["DDR3"])

    def test_rejections(self):
        for specs in (
            {"memory": {"types": ["DDR4"]}}, {"memory": {"types": ["DDR3", "DDR4"]}},
            {"memory": {"slots": 2, "channels": 4}},
            {"memory": {"slots": 2, "maxPerSlotGiB": 16, "maxGiB": 64}},
            {"bios": {"sizeMiB": 8}}, {"unknown": True}, {"flash": {"full": True}},
            {"s3": True}, {"pcie": [{"slot": "P1", "physical": 4, "electrical": 16}]},
            {"m2Count": 0, "m2": [{"slot": "M1"}]},
            {"m2": [{"slot": "M1"}, {"slot": "m1"}]}, {"pch": "  "},
        ):
            with self.subTest(specs=specs), self.assertRaises(ValueError):
                self.path.write_bytes(kit.encode(record("Demo-A", **specs)))
                self.load()
        for change in ({"fields": ["memory"]}, {"fields": ["memory.slots"]},
                       {"confidence": "maybe"}, {"source": "file:///local"}):
            data = record("Demo-A", memory={"slots": 4, "types": ["DDR3"]})
            data["hardware"]["evidence"][0].update(change)
            self.path.write_bytes(kit.encode(data))
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.load()
        self.path.write_text('{"boardId":"A","boardId":"B"}')
        with self.assertRaisesRegex(ValueError, "重复字段"):
            self.load()
        self.path.write_bytes(kit.encode(record("Demo-B", pch="Demo")))
        with self.assertRaisesRegex(ValueError, "boardId"):
            self.load()
        self.path.rename(self.directory / "Other.json")
        with self.assertRaisesRegex(ValueError, "Other.json"):
            self.load()

    def test_generation(self):
        for path in kit.COMMON.glob("flash-*"):
            shutil.copy(path, self.common)
        workflow = self.root / ".github/workflows/build-flash-kits.yml"
        workflow.parent.mkdir(parents=True)
        workflow.write_text('package_and_upload "A" "Demo-A"\npackage_and_upload "B" "Demo-B"\n')
        for entry in self.entries:
            entry.update(status="untested", sockets=1, images={"all_8m": ["DEMO_8M.bin"], "all_rom": []})
            entry["flash_precheck"].update(fid=entry["fid"], expected_sockets=1, expected_product_regex="Demo",
                shared_fid_siblings=["Demo-B" if entry["board"] == "Demo-A" else "Demo-A"],
                pcb_check_note="", danger_product_regex="", danger_version_regex="", danger_bios_date="",
                static_smbios_sample=[])
            folder = self.root / entry["board"]
            folder.mkdir()
            (folder / "DEMO_8M.bin").write_bytes(entry["fid"].encode().ljust(8*kit.M, b"_"))
            for name in kit.TOOLS:
                (folder / name).write_bytes(b"fixture")
        # 板卡有第二套 FPT 时，工具目录和硬件资料必须独立。
        self.entries[0]["windows_tools"] = [
            dict(folder="tools/demo", pch=["1234"], catalog="demo", verified_on="fixture")
        ]
        extra = self.root / "Demo-A/tools/demo"
        extra.mkdir(parents=True)
        files = []
        for name in kit.TOOLS:
            (extra / name).write_bytes(b"fixture")
            files.append(dict(path="win64/" + name, sha256=kit.digest(extra / name)))
        (self.common / "fpt-catalog.json").write_bytes(kit.encode([dict(id="demo", files=files)]))
        (self.root / "tools").mkdir()
        (self.common / "boards.json").write_bytes(kit.encode({"boards": self.entries}))
        index = self.root / "manifest.json"
        index.write_bytes(kit.encode({"schemaVersion": 1, "boards": [], "boardCount": 0}))
        a = self.root / "Demo-A/board.json"
        b = self.root / "Demo-B/board.json"
        with patch.multiple(kit, ROOT=self.root, COMMON=self.common):
            kit.build()
            original = [p.read_bytes() for p in (a, b, index)]
            sample = record("Demo-A", memory={"types": ["DDR3"]}, s3="menuOnly")
            self.path.write_bytes(kit.encode(sample))
            self.assertEqual(kit.config(self.entries[0], "A")["hardware"], sample["hardware"])
            with self.assertRaises(SystemExit):
                kit.build(check=True)
            kit.build(dry=True)
            self.assertEqual(original, [p.read_bytes() for p in (a, b, index)])
            kit.build(board="Demo-A")
            kit.build(check=True)
            cfg = json.loads(a.read_bytes())
            self.assertEqual(cfg.pop("hardware"), sample["hardware"])
            self.assertEqual(cfg, json.loads(original[0]))
            self.assertEqual(b.read_bytes(), original[1])
            boards = json.loads(index.read_bytes())["boards"]
            self.assertEqual(boards[0].pop("hardware"), sample["hardware"])
            self.assertEqual(boards, json.loads(original[2])["boards"])
            stable = index.read_bytes()
            kit.build()
            self.assertEqual(index.read_bytes(), stable)
            self.path.unlink()
            second = self.directory / "Demo-B.json"
            second.write_bytes(kit.encode(record("Demo-B", memory={"types": ["DDR3", "DDR4"]})))
            kit.build()
            self.assertEqual(a.read_bytes(), original[0])
            self.assertIn("hardware", json.loads(b.read_bytes()))
            self.assertNotIn("hardware", json.loads(index.read_bytes())["boards"][0])


if __name__ == "__main__":
    unittest.main()
