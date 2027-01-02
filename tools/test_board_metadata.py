"""Offline regression tests for tools/board_metadata.py and SSOT invariants."""
from __future__ import annotations

import copy
import json
import unittest

import board_metadata as bm


def make_entry(board: str, fid: str, **overrides) -> dict:
    entry = {
        "board": board,
        "fid": fid,
        "status": "untested",
        "sockets": 1,
        "bak_file": f"原厂底包/{board}.bin",
        "images": {"primary_8m": f"{board}_8M.bin", "def_8m": None, "all_8m": [f"{board}_8M.bin"], "all_rom": []},
        "flash_precheck": {
            "fid": fid,
            "shared_fid_siblings": [],
            "expected_memory": "DDR4",
            "expected_sockets": 1,
            "expected_product_regex": board,
            "danger_product_regex": "",
            "danger_version_regex": "",
            "danger_bios_date": "",
            "pcb_check_note": "",
            "static_smbios_sample": ["VENDOR", board],
        },
    }
    entry.update(overrides)
    return entry


class BoardMetadataTest(unittest.TestCase):
    def test_derive_shared_fid_groups(self):
        a = make_entry("Board-B", "FID1")
        b = make_entry("Board-A", "FID1", programmer_only=True)
        c = make_entry("Board-C", "FID2")
        groups, sibs = bm.derive_shared_fid_groups([a, b, c])
        self.assertEqual(groups, {"FID1": ["Board-A", "Board-B"]})
        self.assertEqual(sibs["Board-A"], ["Board-B"])
        self.assertEqual(sibs["Board-B"], ["Board-A"])
        self.assertEqual(sibs["Board-C"], [])

        for bad_fid in ("", "   ", "-", None):
            with self.subTest(bad_fid=bad_fid), self.assertRaises(ValueError):
                bm.derive_shared_fid_groups([make_entry("Bad", bad_fid)])

        with self.assertRaisesRegex(ValueError, "Duplicate board ID"):
            bm.derive_shared_fid_groups([make_entry("Dup", "F1"), make_entry("Dup", "F2")])

    def test_merge_board_precheck_existing_and_new(self):
        # New board -> unreviewed skeleton
        skel, rev = bm.merge_board_precheck(None, fid="NEW1", static_smbios=["S1"], shared_siblings=["Peer"])
        self.assertIs(rev, False)
        self.assertEqual(skel["fid"], "NEW1")
        self.assertEqual(skel["expected_memory"], "ANY")
        self.assertEqual(skel["expected_sockets"], 1)
        self.assertEqual(skel["shared_fid_siblings"], ["Peer"])

        # Existing board preserves curated fields (incl. danger_bios_date list) and refreshes derived
        old = make_entry("Board-X", "OLD1", precheck_reviewed=True)
        old["flash_precheck"].update(
            expected_memory="DDR3",
            expected_sockets=2,
            danger_bios_date=["2026-04-17", "2026-09-11"],
            pcb_check_note="keep me",
        )
        merged, rev2 = bm.merge_board_precheck(
            old, fid="OLD1", static_smbios=["NEW_SMBIOS"], shared_siblings=["Board-Y"]
        )
        self.assertIs(rev2, True)
        self.assertEqual(merged["expected_memory"], "DDR3")
        self.assertEqual(merged["expected_sockets"], 2)
        self.assertEqual(merged["danger_bios_date"], ["2026-04-17", "2026-09-11"])
        self.assertEqual(merged["pcb_check_note"], "keep me")
        self.assertEqual(merged["static_smbios_sample"], ["NEW_SMBIOS"])
        self.assertEqual(merged["shared_fid_siblings"], ["Board-Y"])

        # Idempotent re-merge
        old_updated = copy.deepcopy(old)
        old_updated["flash_precheck"] = merged
        merged2, rev3 = bm.merge_board_precheck(
            old_updated, fid="OLD1", static_smbios=["NEW_SMBIOS"], shared_siblings=["Board-Y"]
        )
        self.assertEqual(merged2, merged)
        self.assertIs(rev3, True)

        # String danger_bios_date preserved verbatim
        old_str = make_entry("Board-S", "S1")
        old_str["flash_precheck"]["danger_bios_date"] = "2025-01-02"
        ms, revs = bm.merge_board_precheck(old_str, fid="S1", static_smbios=[])
        self.assertEqual(ms["danger_bios_date"], "2025-01-02")
        self.assertIsNone(revs)

        # Optional compatible_fids preserved when present and copied
        old_cf = make_entry("Board-CF", "CF1")
        old_cf["flash_precheck"]["compatible_fids"] = ["CF2"]
        mcf, _ = bm.merge_board_precheck(old_cf, fid="CF1", static_smbios=["S"])
        self.assertEqual(mcf["compatible_fids"], ["CF2"])
        self.assertIsNot(mcf["compatible_fids"], old_cf["flash_precheck"]["compatible_fids"])

        # Unknown key rejected
        bad_old = make_entry("Board-U", "U1")
        bad_old["flash_precheck"]["extra_typo"] = "oops"
        with self.assertRaisesRegex(ValueError, "unknown flash_precheck keys"):
            bm.merge_board_precheck(bad_old, fid="U1", static_smbios=[])

        # Missing curated key rejected
        miss_old = make_entry("Board-M", "M1")
        del miss_old["flash_precheck"]["pcb_check_note"]
        with self.assertRaisesRegex(ValueError, "missing curated keys"):
            bm.merge_board_precheck(miss_old, fid="M1", static_smbios=[])

        # FID change rejected unless explicitly allowed
        with self.assertRaisesRegex(ValueError, "FID changed"):
            bm.merge_board_precheck(old, fid="NEW2", static_smbios=[])
        changed, _ = bm.merge_board_precheck(old, fid="NEW2", static_smbios=[], allow_fid_change=True)
        self.assertEqual(changed["fid"], "NEW2")

    def test_validate_entry_rejections(self):
        # sockets != expected_sockets
        e = make_entry("B1", "F1", sockets=2)
        self.assertTrue(any("sockets mismatch" in x for x in bm.validate_entry(e)))

        # bool sockets rejected
        e_bool = make_entry("B1", "F1", sockets=True)
        e_bool["flash_precheck"]["expected_sockets"] = True
        self.assertTrue(bm.validate_entry(e_bool))

        # invalid memory
        e_mem = make_entry("B1", "F1")
        e_mem["flash_precheck"]["expected_memory"] = "DDR5"
        self.assertTrue(any("expected_memory" in x for x in bm.validate_entry(e_mem)))

        # bad regex
        e_rx = make_entry("B1", "F1")
        e_rx["flash_precheck"]["danger_version_regex"] = "[unclosed"
        self.assertTrue(any("invalid regex" in x for x in bm.validate_entry(e_rx)))

        # bad danger_bios_date string & list
        for bad_date in ("2026/01/01", [], ["2026-01-01", "bad"]):
            e_d = make_entry("B1", "F1")
            e_d["flash_precheck"]["danger_bios_date"] = bad_date
            self.assertTrue(bm.validate_entry(e_d), f"Expected failure for {bad_date!r}")

        # precheck_reviewed=False blocked when require_reviewed=True
        e_rev = make_entry("B1", "F1", precheck_reviewed=False)
        self.assertTrue(any("precheck_reviewed" in x for x in bm.validate_entry(e_rev, require_reviewed=True)))
        self.assertEqual(bm.validate_entry(e_rev, require_reviewed=False), [])

        # programmer_only restrictions
        e_prog = make_entry("P1", "PF1", programmer_only=True)
        e_prog["windows_tools"] = [{"folder": "tools/x"}]
        e_prog["allow_full"] = True
        errs = bm.validate_entry(e_prog)
        self.assertTrue(any("all_8m" in x for x in errs))
        self.assertTrue(any("windows_tools" in x for x in errs))
        self.assertTrue(any("allow_full" in x for x in errs))

        # allow_full with shared FID sibling rejected
        e_full = make_entry("F1A", "SH1", allow_full=True)
        e_full["flash_precheck"]["shared_fid_siblings"] = ["F1B"]
        self.assertTrue(any("allow_full" in x for x in bm.validate_entry(e_full)))

        # mismatched standard board flash_precheck.fid
        e_fid = make_entry("M1", "F1")
        e_fid["flash_precheck"]["fid"] = "F2"
        self.assertTrue(any("flash_precheck.fid mismatch" in x for x in bm.validate_entry(e_fid)))

        # self/duplicate/asymmetric siblings in validate_manifest
        a = make_entry("A", "SH")
        a["flash_precheck"]["shared_fid_siblings"] = ["A", "B", "B"]
        b = make_entry("B", "SH")
        b["flash_precheck"]["shared_fid_siblings"] = []
        with self.assertRaises(ValueError) as ctx:
            bm.validate_manifest({"board_count": 2, "shared_fid_groups": {"SH": ["A", "B"]}, "boards": [a, b]})
        msg = str(ctx.exception)
        self.assertIn("duplicates", msg)
        self.assertIn("itself", msg)
        self.assertIn("mismatch", msg)

    def test_compatible_fids_validation_and_collisions(self):
        good = make_entry("Good-A", "FA1")
        good["flash_precheck"]["compatible_fids"] = ["FA2"]
        self.assertEqual(bm.validate_entry(good), [])
        bm.validate_manifest({"board_count": 1, "shared_fid_groups": {}, "boards": [good]})

        for bad_val, expected_sub in (
            ("FA2", "list[str]"),
            ([""], "invalid entries"),
            (["-"], "invalid entries"),
            ([" FA2 "], "invalid entries"),
            (["FA2", "FA2"], "duplicates"),
            (["FA1"], "primary fid"),
        ):
            with self.subTest(bad_val=bad_val):
                e = make_entry("Bad", "FA1")
                e["flash_precheck"]["compatible_fids"] = bad_val
                errs = bm.validate_entry(e)
                self.assertTrue(any(expected_sub in x for x in errs), f"Expected {expected_sub!r} in {errs!r}")

        # Cross-board collision with another board's primary fid
        b1 = make_entry("B1", "F1")
        b1["flash_precheck"]["compatible_fids"] = ["F2"]
        b2 = make_entry("B2", "F2")
        with self.assertRaisesRegex(ValueError, "collides with primary fid"):
            bm.validate_manifest({"board_count": 2, "shared_fid_groups": {}, "boards": [b1, b2]})

        # Cross-board collision with another board's compatible_fids
        c1 = make_entry("C1", "FC1")
        c1["flash_precheck"]["compatible_fids"] = ["FC_SHARED"]
        c2 = make_entry("C2", "FC2")
        c2["flash_precheck"]["compatible_fids"] = ["FC_SHARED"]
        with self.assertRaisesRegex(ValueError, "also registered on"):
            bm.validate_manifest({"board_count": 2, "shared_fid_groups": {}, "boards": [c1, c2]})

    def test_live_boards_json_passes(self):
        data = json.loads(bm.BOARDS_JSON.read_bytes())
        bm.validate_manifest(data, require_reviewed=True, check_top_level=True, strict_order=True)

    def test_pipeline_has_no_hardcoded_metadata_tables(self):
        import pathlib
        src = (pathlib.Path(__file__).resolve().parent / "board_pipeline.py").read_text(encoding="utf-8")
        for forbidden in (
            "CURATED_BOARD_META",
            "STRICT_MEMORY_BOARDS",
            "DUAL_SOCKET_BOARDS",
            "OEM_GENERIC_PRODUCT_OK",
            "SHARED_FID_GROUPS",
        ):
            self.assertNotIn(f"{forbidden}:", src)
            self.assertNotIn(f"{forbidden} =", src)


if __name__ == "__main__":
    unittest.main()
