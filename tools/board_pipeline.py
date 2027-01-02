#!/usr/bin/env python3
"""
SnowMod-X99BIOS unified manifest-driven build, relocation, sync, verify & script pipeline.

Commands:
    python tools/board_pipeline.py sync-manifest
    python tools/board_pipeline.py verify-all
    python tools/board_pipeline.py build-drivers --board <BoardDir> [--out-dir <Dir>]
    python tools/board_pipeline.py gen-flash-scripts [--board <BoardDir>] [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import uuid

import audit_convergence as ac
import audit_dxe_driver as ad
import board_metadata as bm
import converge_roms as cr
import x99_bios_localize as xbl
import x99_rom_inspect as xri

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMMON_DIR = ROOT / "common"
COMMON_SRC = COMMON_DIR / "src"
MANIFEST_PATH = COMMON_DIR / "boards.json"

SHARED_FID_GROUPS: dict[str, list[str]] = {
    "G3X99916": [
        "Huananzhi-X99-F8-V5.0",
        "Huananzhi-X99-T8-V2.0",
        "Huananzhi-X99-TF-V3.0",
    ],
    "HN368001": [
        "Huananzhi-X99-T8-V6.0",
        "Huananzhi-X99-TF-V6.0",
    ],
    "X9MP2009": [
        "Jingyue-X99M-PLUS-D3-V4.1",
        "Jingyue-X99M-PLUS-D4-V4.1",
    ],
    "X99H8816": [
        "Jingyue-X99M-H-D3",
        "Jingyue-X99-TITANIUM-D4-V1.21",
        "Jingyue-X99-TITANIUM-D3-V1.21",
        "TG-X99G581",
        "Koenao-X99-Turbo-V1.31",
    ],
    "HN368206": [
        "Huananzhi-X99-T8-V7.0",
        "Huananzhi-X99-TF-V7.0",
    ],
    "G3X99911": [
        "HSGM-X99-PF4",
        "HSGM-X99-PF7",
        "HSGM-X99-YF3",
    ],
    "X9MP2014": [
        "Jingyue-X99M-PLUS-D3-V5.1",
        "Jingyue-X99M-PLUS-D4-V5.X",
    ],
    "H81X9903": [
        "Huananzhi-X99-QD3",
        "Huananzhi-X99-QD4-V1.0",
        "Huananzhi-X99-QD4-V3.0",
    ],
    "X94TP001": [
        "Huananzhi-X99-4MT-PLUS-V1.0",
        "Jingsha-X99SE-D3",
    ],
}

# Curated safety cross-check rules per board (merged into common/boards.json)
CURATED_BOARD_META: dict[str, dict] = {
    "Jingsha-X99-8D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-D3|X99-8D3|KLX99017|X99",
        "danger_product_regex": r"X99-D8|X99 V1\.0 KLX99018|X99-TF|X99-F8|X99-T8|X99-QD4|X99-AD3|X99-BD3",
        "danger_version_regex": r"KLX99018|X99-D007|SnowMod-JSV1010|SnowMod-JSD8I|G3X99|HN368|X9MP|X99H8816",
        "danger_bios_date": "2023-04-21",
        "pcb_check_note": "请核对 PCB 底部丝印为 劲鲨 X99 V1.0Y（单路 8 槽 DDR3 烈焰战神/至尊大板，老版 $FID=KLX99017，2019-09-10，ME 9.1.40.1000，PCHSTRP0=0x0020D783，NCT5532D，16MB SPI）；严禁与 2023 新版 X99 V1.0 ($FID=KLX99018，2023-04-21，误刷卡 B7) 或 X99-D8I-PLUS ($FID=X99-D007，单路) / 其他 X99-D8 系列混刷！",
    },
    "Jingsha-X99SE-D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99SE_D3|X99SE|X94TP001",
        "danger_product_regex": r"X99-4MT|X99-8D3|X99-D8I|X99 V1\.0 KLX99018|X99-TF|X99-F8|X99-T8|X99-QD4",
        "danger_version_regex": r"X94TP(?!001)|SnowMod-X94TP|KLX99017|KLX99018|X99-D007|G3X99|HN368|X9MP|X99H8816",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为 劲鲨 X99SE / X99SE_D3 V1.0（单路双通道 4 槽 DDR3 小板，$FID=X94TP001，SMBIOS JIKE/X99SE_D3/V1.0 2026-10-08，非 C612 8 系拆机桥 ME 9.1.40.1000，PCHSTRP0=0x0020D483，NCT5532D，16MB SPI）；严禁与共享 $FID=X94TP001 但为正统 C612 (SPS 3.1.3.72) 的华南 X99-4MT PLUS V1.0 或劲鲨 X99-8D3 / X99 V1.0 / X99-D8I-PLUS 混刷！",
    },
    "Angxun-X99-P3-V5.23": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-P3|X99P3005",
        "danger_product_regex": r"X99-P32|X99-P33|X99-P3X|X99-XD4|X99-DD41|X99-DS4",
        "danger_version_regex": r"V1\.|V9\.|X99P3002|X99P3003|X99P3006|X99P3009|X99P3010",
        "danger_bios_date": "",
        "pcb_check_note": "请务必核对 PCB 丝印为 昂迅 X99-P3 V5.23（DDR3，C612/X99 服务器南桥 SPS，$FID=X99P3005，2025-11-05，16MB SPI）；昂迅同名 X99-P3 官网存在 V1.2/V1.4/V1.5/V1.6/V1.61/V1.62 及 V9.01/V9.02 等桌面 8 系南桥 (ME 9.1) 批次及 P32/P33/P3X，与本版南桥架构完全不兼容，严禁跨版本混刷（混刷必黑屏）！",
    },
    "Angxun-X99-P3-V1.6": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-P3|X99P3010",
        "danger_product_regex": r"X99-P32|X99-P33|X99-P3X|X99-XD4|X99-DD41|X99-DS4",
        "danger_version_regex": r"V5\.|V9\.|X99P3005|X99P3004|X99P3002|X99P3003",
        "danger_bios_date": "",
        "pcb_check_note": "请务必核对 PCB 丝印为 昂迅 X99-P3 V1.6（DDR3，桌面 8 系南桥 ME 9.1，$FID=X99P3010，2026-03-11，NCT5532D，16MB SPI）；严禁与 C612 服务器南桥的 X99-P3 V5.23 (X99P3005) 或 V9.01 (X99P3002) 及 P32/P33/P3X 混刷（混刷必黑屏）！",
    },
    "Angxun-X99-P3-V9.01": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-P3|X99P3002",
        "danger_product_regex": r"X99-P32|X99-P33|X99-P3X|X99-XD4|X99-DD41|X99-DS4",
        "danger_version_regex": r"V5\.|V1\.|X99P3005|X99P3004|X99P3010|X99P3006|X99P3009",
        "danger_bios_date": "",
        "pcb_check_note": "请务必核对 PCB 丝印为 昂迅 X99-P3 V9.01（DDR3，桌面 8 系南桥 ME 9.1，$FID=X99P3002，2025-11-19，NCT5532D，16MB SPI）；严禁与 C612 服务器南桥的 X99-P3 V5.23 (X99P3005) 或 V1.6 (X99P3010) 及 P32/P33/P3X 混刷（混刷必黑屏）！",
    },
    "TG-X99G581": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|G581|X99H671|H671|X99H8816",
        "danger_product_regex": r"TITANIUM D4|TITANIUM D3|X99M-H D3|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"G3X99|HN368|J99TI|X9MPA|X9MPS",
        "danger_bios_date": "",
        "pcb_check_note": "TG-X99G581（Discussion #71 实机备份底包，$FID=X99H8816，H6.1，2022-11-02，ME 9.1.30.1008，16MB SPI）；经逐字节比对，与 X99H671 DDR3（H81 芯片组双通道 4 插槽）除运行态 NVRAM 外全片 0 字节差异（StdDefaults 完全一致），可直接通用；与 Jingyue X99M-H D3 / TITANIUM D3/D4 V1.21 共享 FID=X99H8816，切勿盲目混刷！",
    },
    "Koenao-ZX-X99D4M4-V1.11": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99D4M4|X99M4003|X99",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-QD4|X99-EV3|ZX-X99D3|ZX-DU99D4|X99-Turbo",
        "danger_version_regex": r"X99M4004|X99M4005|KLX99|99EV3|JX9D3|X99D3|DU994|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印与底包为 科脑 KOENAO ZX-X99D4M4 V1.11（DDR4，$FID=X99M4003，2023-09-05，非 C612 8 系桥 ME 9.1.37.1002，PCHSTRP0=0x0020D783，NCT5532D，16MB SPI，保留原厂 PpmInitialize 防重启循环，原厂原生 ReBAR）；严禁与 V1.13 批次 Koenao-X99D4M4 ($FID=X99M4004，2023-10-30) 或其他型号混刷！",
    },
    "Koenao-X99-D3M4": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-D3M4|X99D3M4|X99M4005|X99",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-QD4|X99-EV3|ZX-X99D3|ZX-DU99D4|X99-Turbo|X99D4M4",
        "danger_version_regex": r"X99M4003|X99M4004|99D3M005|99D3M006|9D3MR202|KLX99|99EV3|JX9D3|X99D3|DU994|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印与底包为 科脑 KOENAO X99-D3M4（DDR3，$FID=X99M4005，2024-03-06，非 C612 8 系桥 ME 9.1.x，PCHSTRP0=0x0020D783，16MB SPI，保留原厂 PpmInitialize 防黑屏/重启，原厂原生 ReBAR）；严禁与 8MB 的 ZX-X99D3M V1.21 ($FID=99D3M006) 或 DDR4 批次 ZX-X99D4M4 V1.11/V1.13 ($FID=X99M4003/X99M4004) 混刷！",
    },
    "Koenao-X99D4M4": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99D4M4|X99M4004|X99",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-QD4|X99-EV3|ZX-X99D3|ZX-DU99D4|X99-Turbo",
        "danger_version_regex": r"X99M4003|X99M4005|KLX99|99EV3|JX9D3|X99D3|DU994|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印与底包为 科脑 KOENAO ZX-X99D4M4 V1.13（DDR4，$FID=X99M4004，2023-10-30，非 C612 8 系桥 ME 9.1.37.1002，NCT5532D，16MB SPI，保留原厂 PpmInitialize 防重启循环，原厂原生 ReBAR）；严禁与 V1.11 批次 Koenao-ZX-X99D4M4-V1.11 ($FID=X99M4003，2023-09-05) 或其他型号混刷！",
    },
    "Koenao-X99-Turbo-V1.31": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-Turbo|X99H8816|X99",
        "danger_product_regex": r"TITANIUM D4|TITANIUM D3|X99M-H D3|TG-X99G581|X99-TF|X99-F8|X99-T8|ZX-X99D3|X99D4M4|X99-AD4",
        "danger_version_regex": r"G3X99|HN368|J99TI|X9MPA|X9MPS|X9AD4|99EV3|X99M4|JX9D3|KLX99",
        "danger_bios_date": "",
        "pcb_check_note": "科脑 X99-Turbo V1.31（Discussion #74 实机备份底包，$FID=X99H8816，2023-02-24，8系拆机桥 ME 9.1.30.1008，PCHSTRP0=0x0020D7A2，IT8772E，16MB SPI）；与精粤 X99M-H D3 / TITANIUM D3/D4 V1.21 / TG-X99G581 共享 FID=X99H8816，请务必核对板面丝印为 X99-Turbo V1.31，严禁盲目混刷！",
    },
    "Koenao-ZX-X99D3M-V1.21": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"ZX-X99D3M|D3M|99D3M006|X99",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-AD3|X99-QD4|X99D4M4|X99-EV3",
        "danger_version_regex": r"99D3M005|9D3MR202|JX9D3205|X99D3201|KLX99109|KLX99117",
        "danger_bios_date": "",
        "pcb_check_note": "本固件为 8MB 纯 BIOS 区底包（Discussion #79 实机备份，$FID=99D3M006，2024-03-05，科脑 ZX-X99D3M V1.21，DDR3，NCT5532D），仅支持 -bios 刷写 8MB BIOS 区；严禁与 ZX-D3M V1.2 (99D3M005) 或鹰捷 ZX-X99D3M V2.1 (9D3MR202) 混刷！",
    },
    "Angxun-X99-QD3-V2.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-QD3|X9QD3003",
        "danger_product_regex": r"X99-QD4|X99-DD3|X99-XD3|X99-DS3|X99-2D3",
        "danger_version_regex": r"X9QD4|X9DD3|X9XD3|X9DS3|X92D3",
        "danger_bios_date": "",
        "pcb_check_note": "昂迅 X99-QD3 V2.0（官方干净底包，DDR3，$FID=X9QD3003，2026-10-13，正统 C612 / SPS 3.1.3.72，NCT5532D，16MB SPI，原生内置 ReBAR）；严禁与 X99-QD4 或其他版本混刷！",
    },
    "Koenao-ZX-DU99D4-V1.41": {
        "expected_memory": "DDR4",
        "expected_sockets": 2,
        "expected_product_regex": r"ZX-DU99D4|DU99D4|DU994400",
        "danger_product_regex": r"ZX-X99D3|X99D4M4|X99-8D3|X99-F8D|X99-T8D|X99M",
        "danger_version_regex": r"X99D3|D4M4|8D3|X9F8P|X9T8D",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 科脑 ZX-DU99D4 V1.41 双路大板（DDR4，正统 C612 / SPS 3.1.3.38，$FID=DU994400，2024-09-11，16MB SPI，原厂原生 ReBAR）；严禁与单路科脑 ZX-X99D3 / X99D4M4 或其他批次混刷！",
    },
    "EVGA-X99-FTW-K": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"151-BE-E097|FTW K|E097|EVGA",
        "danger_product_regex": r"151-HR-E99|151-BE-E095|131-HE-E99|151-HE-E99",
        "danger_version_regex": r"G3X99|HN368|X99H8816|X9QD3",
        "danger_bios_date": "",
        "pcb_check_note": "EVGA X99 FTW K（151-BE-E097，官方 BIOS 2.08，2019-06-28，$FID=1ASUX208，DDR4，ME 9.1.35.1006，16MB SPI）；严禁与 X99 FTW (151-HE-E997) / Classified / Micro 等其他 EVGA 型号混刷！",
    },
    "Jingyue-X99M-G-D3-ARGB-V2.2": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M-G|X9MG3006",
        "danger_product_regex": r"GAMING D3|GAMING D4|X99M-G D4|X99M-PLUS|X99-9D3|TITANIUM|X99M-D D3",
        "danger_version_regex": r"X99MG007|X9MPS|X9MP2|X9MPA|X99D3|X99H8|X99VG",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为精粤 X99M-G D3/ARGB V2.X/V2.2（SMBIOS 显示 V2.1，DDR3，$FID=X9MG3006，2025-10-31，NCT5532D，16MB SPI）；严禁与 DDR4 版 X99M-G D4/ARGB V2.3 (X99MG007) 或 X99M GAMING D3/ARGB (X9MPS007) 混刷！",
    },
    "Jingyue-X99M-G-D4-ARGB-V2.3": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M-G|X99MG",
        "danger_product_regex": r"GAMING D3|X99M-PLUS|X99-9D3|TITANIUM|X99M-D D3",
        "danger_version_regex": r"X9MPS|X9MP2|X99D3|X99H8|X99VG",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为精粤 X99M-G D4/ARGB V2.3（DDR4，$FID=X99MG007，2025-10-31，NCT5532D，16MB SPI）；严禁与 X99M GAMING D4/ARGB (X9MPA005) 或其他版本混刷！",
    },
    "Jingyue-X99-GAMING8-D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|GAMING8|KLX99107",
        "danger_product_regex": r"GAMING9|X99M|X99-9D3|X99-8D3|X99-8D4|TITANIUM|X99I-SERVER|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"X9GM9|X9MP2|X9MPS|X9MPA|X99VG|X99MG|X99H8|J9984|J99TI|KLX99109|KLX99115|KLX99117|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为精粤 JGINYUE X99 GAMING8 D3（DDR3，桌面 8 系南桥 ME 9.1.37.1002，PCHSTRP0=0x0020D783，$FID=KLX99107，2019-08-28，NCT5532D，16MB SPI）；严禁与 GAMING9/X99M/TITANIUM/8D3/9D3 或科脑 KLX99109/KLX99115/KLX99117 混刷！",
    },
    "Koenao-X99-KLX99114": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|ZX99|KLX99114|KLX99",
        "danger_product_regex": r"X99-Turbo|X99-TF|X99-F8|X99-T8|X99-QD4|X99M-PLUS|X99-9D3|X99-8D3",
        "danger_version_regex": r"X99H8816|KLX99115|KLX99109|KLX99117|99EV3408|X99M4005|JX9D3205|X99D3201|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板为科脑 ZX99 V1.31（PCB 丝印 ZX99_V1.31，DDR3，C610/X99 芯片组 8086:8D44，$FID=KLX99114，2024-03-06，NCT5532D，8MB 纯 BIOS 区底包，原厂含 Ser8989_DXETurboHack 已清除，原厂原生 ReBAR），仅支持 -bios 刷写 8MB BIOS 区；严禁与 X99-Turbo V1.31 (X99H8816 / IT8772E) / KLX99115 / KLX99109 / KLX99117 / 99EV3408 / X99M4005 / JX9D3205 等混刷！",
    },
    "Jingyue-X99M-GAMING-D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"GAMING D3|X9MPS004|X99M",
        "danger_product_regex": r"GAMING D4|X99M-G|X99M-PLUS|X99-9D3|TITANIUM|X99M-D D3",
        "danger_version_regex": r"X9MPS007|X9MPA|X9MP2|X99MG|X99D3|X99H8|X99VG",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为精粤 JGINYUE X99M GAMING D3 V1.0（DDR3，$FID=X9MPS004，2024-10-09，正统 C612 / SPS 3.1.3.72，PCHSTRP0=0x41209783，NCT5532D，16MB SPI，原厂原生 ReBAR，3 顶级 FV）；严禁与 ARGB V3.1 批次 X99M GAMING D3/ARGB (X9MPS007) 或 GAMING D4 混刷！",
    },
    "Koenao-X99-KLX99115": {
        "expected_memory": "Unknown",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|KLX99115|KLX99",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-QD4|X99M-PLUS|X99-9D3|X99-8D3",
        "danger_version_regex": r"KLX99109|KLX99117|99EV3408|X99M4005|JX9D3205|X99D3201|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "科脑系 X99（$FID=KLX99115，2024-12-03，8系桥 ME 9.1.37.1002，PCHSTRP0=0x0020D783，NCT5532D，16MB SPI，原厂 SMBIOS 为通用 INTEL/X99）；严禁与 KLX99109 / KLX99117 / 99EV3408 / X99M4005 / JX9D3205 等混刷！",
    },
    "Koenao-X99E3-V1.4": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99E|X99E3|X99P3003",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-QD4|X99M-PLUS|X99-9D3|X99-8D3",
        "danger_version_regex": r"X9P31003|X99P3005|KLX99115|KLX99114|KLX99109|KLX99117|99EV3408|X99M4005|JX9D3205|X99D3201|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "科脑 X99E3 V1.4（$FID=X99P3003，2024-02-22，8系桥 ME 6.0.30.1199，PCHSTRP0=0x0020D7A2，NCT5532D，MX25L12833F 16MB SPI，原厂 SMBIOS 为 INTEL/X99E/V1.0）；经逐字节比对，与科脑 X99E V1.3 DDR3 原厂底包除运行态 NVRAM 外全片 0 字节差异（StdDefaults 完全一致），可直接通用；严禁与 Soyo X99E-D3 (X9P31003) / Angxun X99-P3 (X99P3005) / KLX99115 / KLX99114 等混刷！",
    },
    "HSGM-X99-CF4": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|CF4|HSGM",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-S680|X99-PF4|X99-PF7|X99-YF3",
        "danger_version_regex": r"G3X99911|G3X99916|HN368|FLX99",
        "danger_bios_date": "",
        "pcb_check_note": "火神革命 (HSGM) X99-CF4（DDR4，$FID=G3X99907，2020-10-12，8系桥 ME 9.1.40.1000，16MB SPI）；严禁与 PF4/PF7/YF3 (G3X99911) 或 S680 (FLX99011) 混刷！",
    },
    "HSGM-X99-PF4": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|PF4|HSGM",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-S680",
        "danger_version_regex": r"G3X99916|HN368|FLX99",
        "danger_bios_date": "",
        "pcb_check_note": "火神革命 (HSGM) X99-PF4（DDR4，$FID=G3X99911，2021-06-28，16MB SPI）；与同 FID 的 PF7/YF3 共组，请务必确认主板为火神革命 X99-PF4！",
    },
    "Jingyue-X99M-GAMING-D4-ARGB": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"GAMING D4|X9MPA",
        "danger_product_regex": r"GAMING D3|X99M-PLUS|X99-9D3|TITANIUM",
        "danger_version_regex": r"X9MPS|X9MP2|X99D3|X99H8",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为精粤 X99M GAMING D4/ARGB V3.1（DDR4，$FID=X9MPA005，2026-01-13，正统 C612 / SPS 3.1.3.72，NCT5532D，16MB SPI）；严禁与 DDR3 版 X99M GAMING D3/ARGB (X9MPS007) 或旧版 X99M GAMING D4 混刷！",
    },
    "Jingyue-X99-9D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-9D3|X99D3",
        "danger_product_regex": r"GAMING D4|GAMING D3|8D3|8D4|TITANIUM",
        "danger_version_regex": r"X9MPA|X9MPS|X99H8",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为精粤 X99-9D3 V1.0（DDR3，$FID=X99D3003，2025-04-15，正统 C612 / SPS 3.1.3.72，NCT5532D，16MB SPI）；严禁与 X99-8D3、X99M GAMING 或其它批次混刷！",
    },
    "Huananzhi-X99-BD4-V1.35": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-BD4|X9BD4",
        "danger_product_regex": r"X99-BD3|X99-QD4|X99-TF|X99-T8|X99-F8",
        "danger_version_regex": r"X9BD3|H81X99|GHX99|G3X99",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为华南金牌 X99-BD4 V1.35（DDR4，$FID=X9BD4006，2023-11-18，8系桥 / ME 9.1.30.1008，NCT5532D，16MB SPI）；严禁与 DDR3 版 X99-BD3 (X9BD3011) 或其它版本混刷！",
    },
    "Jingyue-X99-TITANIUM-D3-V1.21": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"TITANIUM D3|X99H8816",
        "danger_product_regex": r"TITANIUM D4|X99M-H D3|TI D3 PLUS|TI D4 PLUS",
        "danger_version_regex": r"J99TI|X9MPA|X9MPS",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为精粤 X99 TITANIUM D3 V1.21（DDR3，$FID=X99H8816，2023-10-16，8系桥 / ME 9.1.30.1008，16MB SPI）；严禁与同 FID 的 TITANIUM D4 V1.21 或 X99M-H D3 混刷！",
    },
    "Huananzhi-X99-TF-V7.0": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-TF|HN368",
        "danger_product_regex": r"X99-T8|X99-F8|X99-T8D|X99-QD4",
        "danger_version_regex": r"G3X99916|HN368001|X9T8D003|T8V20",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为华南金牌 X99-TF V7.0（$FID=HN368206，2026-09-11，8系桥 / ME 9.1.40.1000，16MB SPI）；严禁与同 FID 的 X99-T8 V7.0 或旧版 TF V1.0/V3.0/V6.0 混刷！",
    },
    "Huananzhi-X99-CH8-V3.0": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-CH8|G3X99018",
        "danger_product_regex": r"X99-TF|X99-T8|X99-F8|X99-BD|X99-QD4",
        "danger_version_regex": r"G3X99916|HN368|X9BD|H81X99",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为华南金牌 X99-CH8 V3.0（DDR4，$FID=G3X99018，2022-08-27，8系桥 / ME 9.1.40.1000，AST2300/2400 兼容，16MB SPI）；严禁与 X99-TF/T8/F8/BD4 等混刷！",
    },
    "Angxun-X99-2D3-V1.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 2,
        "expected_product_regex": r"X99-2D3|X92D3002",
        "danger_product_regex": r"DD41|8D4|F8D|T8D",
        "danger_version_regex": r"X92D3006",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为双路 X99-2D3 V1.0（早期修订版，DDR3，$FID=X92D3002，2025-05-06，C612 / SPS 3.1.3.72，16MB SPI）；与 V1.02 (X92D3006，2026-07-08) 同属双路 X99-2D3 系列，仍建议按 PCB/原厂 $FID 对号刷写，切勿混刷！",
    },
    "Angxun-X99-2D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 2,
        "expected_product_regex": r"X99-2D3|X92D3006",
        "danger_product_regex": r"DD41|8D4|F8D|T8D",
        "danger_version_regex": r"X92D3002",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为双路 X99-2D3 V1.02（新版干净官网底包，DDR3，$FID=X92D3006，2026-07-08，C612 / SPS 3.1.3.72，16MB SPI）；与早期 V1.0 (X92D3002，2025-05-06) 同属双路 X99-2D3 系列，仍建议按 PCB/原厂 $FID 对号刷写，切勿混刷！",
    },
    "Huananzhi-X99-TF-V3.0": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-TF|TF-V30|TF-V3R",
        "danger_product_regex": r"X99-F8|X99-T8|TF[- ]?V[67]\.?0|HN368001|HN368206",
        "danger_version_regex": r"V[67]\.?0|HN368001|HN368206",
        "danger_bios_date": ["2026-04-17", "2026-09-11"],
        "pcb_check_note": "X99-TF V3.0 / V1.1 已实测。V1.0 / V2.0 必须核对原厂 BIOS 批次和 $FID，本版为 G3X99916，G3X99016 请用 V1.0 专版。严禁刷入 TF V6.0 (HN368001) 或 V7.0 (HN368206)！",
    },
    "Huananzhi-X99-TF-V6.0": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-TF|TF-V60",
        "danger_product_regex": r"X99-F8|X99-T8",
        "danger_version_regex": r"V[123]\.?0|TF-?V3R|TFV30|G3X99916",
        "danger_bios_date": "",
        "pcb_check_note": "请务必肉眼核对主板 PCB 丝印为 X99-TF V6.0！严禁刷入 X99-TF V1/V2/V3 批次，也勿刷入共 $FID(HN368001) 的 X99-T8 V6.0！",
    },
    "Huananzhi-X99-F8-V5.0": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-F8",
        "danger_product_regex": r"X99-TF|X99-T8",
        "danger_version_regex": r"V6\.?0",
        "danger_bios_date": "",
        "pcb_check_note": "目标板为 X99-F8 V5.0（DDR4）。请核对 V5.0 丝印和内存规格。",
    },
    "Huananzhi-X99-T8-V2.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-T8",
        "danger_product_regex": r"X99-TF|X99-F8",
        "danger_version_regex": r"V6\.?0|T8-?V60|HN368001",
        "danger_bios_date": "2026-04-17",
        "pcb_check_note": "目标板为 X99-T8 V2.0（DDR3），不适用于 T8 V6.0 / V7.0。请核对完整版本号，不能仅凭 DDR3 判断。",
    },
    "Huananzhi-X99-T8-V6.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-T8",
        "danger_product_regex": r"X99-TF|X99-F8",
        "danger_version_regex": r"V2\.?0|T8V20|G3X99916",
        "danger_bios_date": "2022-10-29",
        "pcb_check_note": "HN368001 为 X99-T8 V6.0 / X99-TF V6.0 共用 $FID；本板仅限 X99-T8 V6.0 (DDR3)，严禁与 X99-T8 V2.0 或 X99-TF 混刷！",
    },
    "Jingyue-X99M-PLUS-D3-V4.1": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M-PLUS D3|X99MD3",
        "danger_product_regex": r"X99M-PLUS D4|X99MD4|^X99M$",
        "danger_version_regex": r"MD4|V5\.",
        "danger_bios_date": "",
        "pcb_check_note": "X9MP2009 为精粤 X99M-PLUS D3 V4.1 与 D4 V4.1 共用 $FID！本固件仅限 DDR3 内存插槽的 D3 V4.1/V4.2，切勿刷入 D4 版！",
    },
    "Jingyue-X99M-PLUS-D4-V4.1": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M|MD4V41",
        "danger_product_regex": r"X99M-PLUS D4 V5|X99M-PLUS D3 V5",
        "danger_version_regex": r"V5\.|X9MP2014|X9MP2004",
        "danger_bios_date": "",
        "pcb_check_note": "X9MP2009（2022-06-15 通用底包，MD5 1F7E630B4FFB5C9D8C18561857261495）同时兼容精粤 X99M-PLUS D4 V4.1、X99M PRO D3 以及夸克备份的 X99M-PLUS D3 V4.1/V4.2（2022-06-15 批次，100% 逐字节相同）；若原厂为 2023-04-25 批次 D3 V4.1/V4.2 请使用 Jingyue-X99M-PLUS-D3-V4.1，严禁与 V5.X (X9MP2014) 或 V4.0 (X9MP2004) 混刷！",
    },
    "Huananzhi-X99-F8D-PLUS-V1.3": {
        "expected_memory": "DDR4",
        "expected_sockets": 2,
        "expected_product_regex": r"X99-F8D PLUS",
        "danger_product_regex": r"X99-F8D(?!\s*PLUS)|X99-TF|X99-T8|X99-QD4",
        "danger_version_regex": r"F8DV2|F8DV3|X9F8D006|X9F8D012",
        "danger_bios_date": "",
        "pcb_check_note": "本固件仅限双路 12 层板 HUANANZHI X99-F8D PLUS V1.3 (X9F8P009，双 2.5G 网卡)！严禁刷入老款 X99-F8D V2.0 (X9F8D006) 或 F8D V3.x！",
    },
    "Angxun-X99-XD3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-XD3|X9XD3003",
        "danger_product_regex": r"X99-XD4|X99\s*DS3|X99-DS3|X99\s*DS4|X99-DS4|X99-QD3|X99-2D3|X99-DD31|X99-DD41|X99-P3|X99-P8D3|X99M-DM3|X99-?DM3",
        "danger_version_regex": r"X9XD4|X9DS3|X9DS4|X9QD3|X92D3|X9D31|X9D41|X99P3|XP8D3|X9DM3",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印与底包为 昂迅 X99-XD3 V2.11（单路 DDR3，C612 南桥 SPS，PCHSTRP0=0x41209783，$FID=X9XD3003，2026-05-07，NCT5532D，16MB SPI）；严禁与 DDR4 版 X99-XD4 (X9XD4001/X9XD4006)、桌面桥 X99-DS3 (X9DS3009)、X99-QD3、双路 DD31/DD41/2D3 或其他非 X9XD3003 批次混刷！",
    },
    "Angxun-X99-XD4": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-XD4",
        "danger_product_regex": r"X99-XD3|X99-2D3|X99-DD31|X99-DD41",
        "danger_version_regex": r"X9XD3003|XD3",
        "danger_bios_date": "",
        "pcb_check_note": "本固件仅限单路 DDR4 主板 昂迅 X99-XD4 V2.0 (X9XD4001)！严禁与 DDR3 版 X99-XD3 (X9XD3003) 或双路 DD41 混刷！",
    },
    "Jingyue-X99-TITANIUM-D4-V1.21": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"TITANIUM\s*D4",
        "danger_product_regex": r"X99M-H|TI\s*D3|M-PLUS|GAMING",
        "danger_version_regex": r"MHD3|TI\s*D3|J99TI302",
        "danger_bios_date": "",
        "pcb_check_note": "X99H8816 为精粤部分 8 系/9 系桌面南桥公版共用 $FID！本固件仅限 DDR4 大板 X99 TITANIUM D4 V1.21 (2024-05-08 原生 ReBAR 底包)，严禁刷入 DDR3 的 X99M-H D3 或 X99-TI D3/D4 PLUS！",
    },
    "HSGM-X99-YF3": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99",
        "danger_product_regex": "",
        "danger_version_regex": "",
        "danger_bios_date": "",
        "pcb_check_note": "火神革命 (HSGM) X99-YF3（16 MB SPI Flash，$FID=G3X99911，2021-06-28；与 X99-PF7 同底包架构，请确认主板为火神革命 X99-YF3，勿刷入其他品牌或非 G3X99911 批次）",
    },
    "Yingjie-ZX-X99D3M-V2.1": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99",
        "danger_product_regex": r"X99-F8|X99-T8|X99-TF|X99-AD3|X99-QD4|X99D4M4|X99-EV3",
        "danger_version_regex": r"X99D3201|JX9D3205",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 鹰捷 ZX-X99D3M V2.1（$FID=9D3MR202，2026-01-29，8系拆机桥 ME 9.1.37.1002，DDR3 四通道，16MB SPI Flash）；严禁与科脑 ZX-X99D3 V2.0 (X99D3201 / JX9D3205) 或其他 X99D3 批次混刷！",
    },
    "Huananzhi-X99-8M-T-V1.3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-8M-T|X98MT",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-8M-F",
        "danger_version_regex": r"G3X99916|HN368001|X98MF",
        "danger_bios_date": "",
        "pcb_check_note": "请确认主板 PCB 丝印为 华南金牌 X99-8M-T V1.3（DDR3，$FID=X98MT005，2022-12-01，ME 9.1.30.1008，NCT5532D + ALC897）；严禁刷入 DDR4 版 X99-8M-F 或其他华南 X99 型号！",
    },
    "Huananzhi-X99-AD4-V2.3": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-AD4",
        "danger_product_regex": r"X99-AD3|X99-BD3|X99-CD4|X99-TF|X99-T8|X99-F8|X99-QD4",
        "danger_version_regex": r"X9AD3010|X9AD3008|AD3V3",
        "danger_bios_date": "",
        "pcb_check_note": "请务必肉眼核对主板 PCB 丝印为 华南金牌 X99-AD4 V2.3（DDR4，正统 C612 服务器南桥 SPS 3.1.3.72，$FID=X9AD4010，2023-11-21，16MB SPI Flash，NCT5532D）；严禁与 DDR3 版 X99-AD3 / AD3 V3.0 (X9AD3010) 或 8 系桌面拆机桥批次混刷！",
    },
    "Koenao-ZX-X99D3-V1.5": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|KLX99",
        "danger_product_regex": r"X99-F8|X99-T8|X99-TF|X99-AD3|X99-QD4|X99D4M4|X99-EV3",
        "danger_version_regex": r"JX9D3205|X99D3201|9D3MR202",
        "danger_bios_date": "",
        "pcb_check_note": "本固件为 8MB 纯 BIOS 区底包（$FID=KLX99117，科脑 ZX-X99D3 V1.5，DDR3），仅支持 -bios 刷写 8MB BIOS 区；严禁与 ZX-X99D3 V2.0 (JX9D3205/X99D3201) 或鹰捷 9D3MR202 混刷！",
    },
    "Aigo-X99L-D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99L|AGX99",
        "danger_product_regex": r"D3MAX|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"X9MD3001|D3MAX",
        "danger_bios_date": "",
        "pcb_check_note": "请确认主板为爱国者 aigo X99L D3 V1.0（DDR3，$FID=AGX99111，ME 9.1.37.1002，16MB SPI）；严禁与 C612 南桥的爱国者 X99-D3MAX (X9MD3001) 混刷！",
    },
    "Jingyue-X99M-PLUS-D3-V5.1": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M-PLUS D3|X99M",
        "danger_product_regex": r"X99M-PLUS D4|X99MD4|TITANIUM|X99M-H",
        "danger_version_regex": r"D4|X9MP2009|X9MP2004|X9MPS002",
        "danger_bios_date": "",
        "pcb_check_note": "X9MP2014 为精粤 X99M-PLUS D3 V5.1/V5.3 与 D4 V5.X 共用 $FID！本固件仅限 DDR3 内存槽的 D3 V5.1/V5.3 (2024-01-17，ME 9.1.30.1008)；切勿刷入 D4 版或 V4.x (X9MP2004/X9MP2009) 或 C612 版 X99M PLUS V1.0 (X9MPS002)！",
    },
    "Angxun-X99-DS4-V1.6": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99\s*DS4|X99-DS4",
        "danger_product_regex": r"X99\s*DS3|X99-DS3|X99-XD4|X99-XD3|DD41|DD31",
        "danger_version_regex": r"X9DS3|X9XD4|X9XD3",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 昂迅 X99-DS4 V1.6（DDR4，$FID=X9DS4006，2025-11-17，ME 9.1.30.1008）；严禁与 C612 南桥的 X99-XD4 或 DDR3 版 X99-DS3 混刷！",
    },
    "Angxun-X99-DS3-V4.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99\s*DS3|X99-DS3",
        "danger_product_regex": r"X99\s*DS4|X99-DS4|X99-XD4|X99-XD3|DD41|DD31",
        "danger_version_regex": r"X9DS4|X9XD4|X9XD3",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 昂迅 X99-DS3（DDR3，$FID=X9DS3009，2026-06-30，ME 9.1.30.1008，16MB SPI）；严禁与 DDR4 版 X99-DS4 或 C612 版 X99-XD3/XD4 混刷！（老版本 X9DS3005 建议优先使用 -bios 仅刷 8MB BIOS 区）",
    },
    "Jingyue-X99M-PLUS-V1.0": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M\s*PLUS|X9MPS",
        "danger_product_regex": r"TITANIUM|X99M-H|X99-TF|X99-F8",
        "danger_version_regex": r"X9MP2014|X9MP2009|X9MP2004",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 精粤 X99M PLUS V1.0（正统 C612 服务器南桥 SPS 3.1.3.72，$FID=X9MPS002，2023-11-27，16MB SPI）；严禁与 8 系桌面拆机桥批次 X99M-PLUS D3/D4 V4.x/V5.x (X9MP2004/2009/2014) 混刷！",
    },
    "Juxieshi-X99-K9-D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-K9\s*D3|X9XK9",
        "danger_product_regex": r"F-X9D|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"X9XK9008",
        "danger_bios_date": "2025-05-05",
        "pcb_check_note": "请务必肉眼核对主板为 巨械师 X99-K9-D3 V1.0（DDR3 内存插槽，正统 C612 南桥 SPS 3.1.3.72，$FID=X9XK9007，2023-12-25，16MB SPI）；严禁刷入 DDR4 版 X99-K9 V5.2 (X9XK9008) 或桌面拆机桥同名 K9 批次！",
    },
    "Huananzhi-X99-4MT-PLUS-V1.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-4MT|X94TP",
        "danger_product_regex": r"X99-8M|X99-TF|X99-F8|X99-T8|X99-QD4|X99SE",
        "danger_version_regex": r"X98MT|X98MF|G3X99|HN368|SnowMod-JSSED3",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 华南金牌 X99-4MT PLUS V1.0（DDR3，正统 C612 服务器南桥 SPS 3.1.3.72，$FID=X94TP001，2024-12-26，16MB SPI）；严禁与 X99-8M-T/F、非 PLUS 老款 4MT 或共享 $FID=X94TP001 但为非 C612 8 系桥 (ME 9.1.40.1000) 的劲鲨 X99SE_D3 混刷！",
    },
    "Huananzhi-X99-4MF": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-4MF|X94MF",
        "danger_product_regex": r"X99-4MT|X99-AD3|X99-BD3|X99-8M|X99-TF|X99-F8|X99-T8|X99-QD4",
        "danger_version_regex": r"X94TP|X9AD3|X98MT|X98MF|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 华南金牌 X99-4MF V1.0（DDR4，桌面 8 系南桥 H81 / ME 9.1.30.1008，$FID=X94MF005，2023-11-20，NCT5532D，16MB SPI）；严禁与 DDR3 版 X99-4MT PLUS (X94TP001) 或 C612 平台 X99-AD3 V3.0/V4.5 (X9AD3010) 混刷！",
    },
    "HSGM-X99-S680": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|S680|FLX99",
        "danger_product_regex": r"X99-PF7|X99-YF3|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"G3X99911|G3X99916|HN368001",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板为 火神革命 X99-S680（DDR3，$FID=FLX99011，2022-05-07，非 C612 ME 9.1.37.1002，16MB SPI）；严禁与 PF7/YF3 (G3X99911) 或其他品牌 X99 混刷！",
    },
    "Koenao-ZX-X99D3T-V1.01": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|X993T|D3T",
        "danger_product_regex": r"X99-F8|X99-T8|X99-TF|X99-AD3|X99D4M4|X99-EV3",
        "danger_version_regex": r"KLX99117|KLX99109|JX9D3205|X99D3201|9D3MR202",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板为 科脑 ZX-X99D3T V1.01（DDR3，$FID=X993T001，2020-07-02，ME 9.1.37.1002，16MB SPI）；严禁与 ZX-X99D3 V1.2/V1.5/V2.0 或其他型号混刷！",
    },
    "Koenao-ZX-X99D3-V1.2": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|KLX99",
        "danger_product_regex": r"X99-F8|X99-T8|X99-TF|X99-AD3|X99D4M4|X99-EV3",
        "danger_version_regex": r"KLX99117|X993T001|JX9D3205|X99D3201|9D3MR202",
        "danger_bios_date": "",
        "pcb_check_note": "本固件为 8MB 纯 BIOS 区底包（$FID=KLX99109，2020-12-23，科脑 ZX-X99D3 V1.2，DDR3），仅支持 -bios 刷写 8MB BIOS 区；严禁与 V1.5 (KLX99117)、V2.0 (JX9D3205/X99D3201) 或 D3T 混刷！",
    },
    "Huananzhi-X99-TF-V1.0": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-TF|G3X99",
        "danger_product_regex": r"X99-F8|X99-T8|X99-QD4|TF[- ]?V[67]\.?0|HN368001|HN368206",
        "danger_version_regex": r"V[67]\.?0|HN368001|HN368206",
        "danger_bios_date": ["2026-04-17", "2026-09-11"],
        "pcb_check_note": "请核对主板 PCB 丝印与底包批次为 华南金牌 X99-TF V1.0（$FID=G3X99016，2021-10-01，ME 9.1.40.1000）；严禁刷入 X99-TF V6.0 (HN368001)、V7.0 (HN368206) 或 F8/T8 系列！",
    },
    "Huananzhi-X99-F8D-PLUS-V1.2": {
        "expected_memory": "DDR4",
        "expected_sockets": 2,
        "expected_product_regex": r"X99-F8D|X9F8P",
        "danger_product_regex": r"X99-T8|X99-TF|X99-AD|X99-BD|X99-QD|X99-4MT",
        "danger_version_regex": r"X9F8P009|X9F8D006|X9F8D012|X9T8D003",
        "danger_bios_date": "2023-12-12",
        "pcb_check_note": "请核对主板为 华南金牌 X99-F8D PLUS V1.2 双路（DDR4，$FID=X9F8P003，2022-12-10，C612 SPS 3.1.3.72，双 Realtek 千兆网卡）；严禁与 F8D PLUS V1.3 (X9F8P009)、F8D V2/V3 或 T8D (DDR3) 混刷！",
    },
    "Huananzhi-X99-T8D-V2.4": {
        "expected_memory": "DDR3",
        "expected_sockets": 2,
        "expected_product_regex": r"X99-T8D|X9T8D",
        "danger_product_regex": r"X99-F8|X99-TF|X99-AD|X99-BD|X99-QD|X99-4MT",
        "danger_version_regex": r"X9F8P003|X9F8P009|X9F8D006|G3X99916|HN368001",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板为 华南金牌 X99-T8D V2.4 双路（DDR3，$FID=X9T8D003，2022-07-12，C612 SPS 3.1.3.72）；严禁与单路 X99-T8 V2.0/V6.0 或 DDR4 版 X99-F8D 系列混刷！",
    },
    "Huananzhi-X99-QD3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-QD3|H81X9903",
        "danger_product_regex": r"X99-QD4|X99-TF|X99-T8|X99-F8|X99-BD|X99-AD",
        "danger_version_regex": r"GHX99|G3X99|HN368|X9BD|X9AD",
        "danger_bios_date": "",
        "pcb_check_note": "请核对 PCB 丝印为华南金牌 X99-QD3 V1.0（DDR3，非 C612 8 系桥 ME 9.1.30.1008，$FID=H81X9903，2023-06-16，16MB SPI，保留原厂 PpmInitialize 防 12x 锁频，移植原生 ReBAR PciBus）；与华南 X99-QD4 V1.0/V3.0 (DDR4) 共享 $FID=H81X9903，严禁跨内存类型混刷（混刷必不开机）！",
    },
    "Juxieshi-X99-V9S-MV872000": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-V9S|MV872000",
        "danger_product_regex": r"X99-K9|F-X9D|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"G796K010|X9XK9008|X9XK9007|G3X99916|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板底包为巨械师 MACHINIST X99-V9S 新批次（DDR4，$FID=MV872000，2026-07-08，NCT6796D，非 C612 8 系桥 ME 9.1.40.1000，PCHSTRP0=0x0020D483，16MB SPI，原厂原生 ReBAR 双开关）；严禁与旧批次 X99-V9S (G796K010，2025-09-05) 或 X99-K9 / K9-D3 混刷！",
    },
    "Juxieshi-X99-V9S": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99|G796K",
        "danger_product_regex": r"X99-K9|F-X9D|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"MV872000|X9XK9008|X9XK9007|G3X99916|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印与底包为 巨械师 MACHINIST X99-V9S (G796K-V1.0，DDR4，$FID=G796K010，2025-09-05，非 C612 8 系桥 PCHSTRP0=0x0020D483，16MB SPI)；严禁与新批次 X99-V9S (MV872000，2026-07-08，NCT6796D) 或 X99-K9 / K9-D3 及其他品牌 X99 混刷！",
    },
    "Jingyue-X99-8D4-2.5G-V1.41": {
        "expected_memory": "DDR4",
        "expected_sockets": 2,
        "expected_product_regex": r"X99-8D4",
        "danger_product_regex": r"X99-8D3|X99-F8D|X99-T8D|X99M|TITANIUM",
        "danger_version_regex": r"8D3|X9F8P|X9T8D|X9MP2",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 精粤 X99-8D4/2.5G 双路大板 V1.41（DDR4 8 槽，正统 C612 服务器南桥，$FID=J9984402，2024-09-19，16MB SPI，NCT5532D）；严禁与 DDR3 版 X99-8D3/2.5G 混刷！",
    },
    "Huananzhi-X99-T8-V7.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-T8|HN368",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8D|X99-QD4",
        "danger_version_regex": r"G3X99916|HN368001|X9T8D003|T8V20",
        "danger_bios_date": "2022-10-29",
        "pcb_check_note": "请务必肉眼核对主板 PCB 丝印为 华南金牌 X99-T8 V7.0（DDR3，$FID=HN368206，2026-09-11 官方默认底包 99t8v70.bin / 2026-09-14 包，非 C612 8 系桥 ME 9.1.40.1000 / PCHSTRP0=0x0020D483，NCT6796D，16MB SPI）；严禁与 X99-T8 V2.0 (G3X99916)、X99-T8 V6.0 (HN368001)、X99-TF 或双路 X99-T8D 混刷！",
    },
    "Aigo-X99M-D3": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M D3|A99M4301|X99M",
        "danger_product_regex": r"D3MAX|D4 MAX|X99L|X99-TF|X99-F8|X99-T8",
        "danger_version_regex": r"X9MD3001|X9MDM001|AGX99111|G3X99|HN368",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 为爱国者 aigo X99M D3（DDR3，$FID=A99M4301，2023-11-21，非 C612 8 系桥 ME 9.1.37.1002，PCHSTRP0=0x0020D783，NCT5532D，16MB SPI，原厂原生 ReBAR）；严禁与 C612 的 X99-D3MAX (X9MD3001)、X99M D4 MAX (X9MDM001) 或 X99L D3 (AGX99111) 混刷！",
    },
    "Huananzhi-X99-AD4-V2.0": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-AD4|X9AD4008",
        "danger_product_regex": r"X99-AD3|X99-BD3|X99-CD4|X99-TF|X99-T8|X99-F8|X99-QD4",
        "danger_version_regex": r"X9AD4010|X9AD3010|X9AD3008|AD3V3|AD4V23",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为华南金牌 X99-AD4 V2.0/V2.2（DDR4，正统 C612 服务器南桥 SPS 3.1.3.72，PCHSTRP0=0x41209783，$FID=X9AD4008，2022-12-08，ALC897，NCT5532D，16MB SPI，同源移植 AD4 V2.3 原生 ReBAR）；严禁与 V2.3 (X9AD4010) 或 DDR3 版 X99-AD3 / AD3 V3.0 (X9AD3010) 混刷！",
    },
    "Koenao-X99Z-V102-C612RD25": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99Z|C612RD25",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-QD4|X99-AD|X99-BD|X99D4M4|X99-EV3",
        "danger_version_regex": r"C612RD23|C612RD24|G3X99|HN368|X99M4|99EV3",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板为 X99Z V102 C612RD25 批次（2023-07-14，SMBIOS MACHINIST / X99Z V102 / iEngineer / C612RD25；虽含 C612 字样，前 8MB 实测为非 C612 8 系桥 ME 9.1.37.1002，PCHSTRP0=0x8020D783，NCT5532D，16MB SPI）；与旧版 C612RD24R (C612RD23 / 2020-11-02) 前 8MB 差异 45,440 字节，严禁混刷！",
    },
    "PASN-X99-I9T-V1.3": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"I9T|X9I9T006|PASN",
        "danger_product_regex": r"X99-TF|X99-F8|X99-T8|X99-QD4|X99-AD|X99-BD|X99D4M4|X99-EV3",
        "danger_version_regex": r"G3X99916|HN368|H81X99|X99M4|99EV3",
        "danger_bios_date": "",
        "pcb_check_note": "请核对主板 PCB 丝印为 PASN I9T V1.3（单路，桌面 8 系桥 ME 9.1.40.1000 / PCHSTRP0=0x0020D783，$FID=X9I9T006，2018-01-26，NCT6792D，16MB SPI，ReBarDxe + ReBarState.exe）；原厂 SMBIOS Type 2 为 Default string / I9T，切勿与其他品牌 X99 主板混刷！",
    },
}

STRICT_MEMORY_BOARDS: dict[str, str] = {
    "Aigo-X99-D3MAX": "DDR3",
    "Angxun-X99-2D3": "DDR3",
    "Angxun-X99-DD31-V1.1": "DDR3",
    "Angxun-X99-DD41-V1.0": "DDR4",
    "Angxun-X99-P3-V5.23": "DDR3",
    "Angxun-X99-P8D3": "DDR3",
    "Angxun-X99-XD3": "DDR3",
    "Angxun-X99-XD4": "DDR4",
    "Angxun-X99M-DM3-V3.2": "DDR3",
    "Huananzhi-X99-AD3": "DDR3",
    "Huananzhi-X99-AD3-V3.0": "DDR3",
    "Aigo-X99M-D3": "DDR3",
    "Huananzhi-X99-AD4-V2.0": "DDR4",
    "Huananzhi-X99-AD4-V2.3": "DDR4",
    "Huananzhi-X99-BD3": "DDR3",
    "Huananzhi-X99-CD4-GAMING": "DDR4",
    "Huananzhi-X99-F8-V5.0": "DDR4",
    "Huananzhi-X99-F8D-PLUS-V1.3": "DDR4",
    "Huananzhi-X99-F8D-V2.0": "DDR4",
    "Huananzhi-X99-QD4-V1.0": "DDR4",
    "Huananzhi-X99-QD4-V3.0": "DDR4",
    "Huananzhi-X99-T8-V2.0": "DDR3",
    "Huananzhi-X99-T8-V6.0": "DDR3",
    "Jingsha-X99-8D3": "DDR3",
    "Jingsha-X99SE-D3": "DDR3",
    "Jingsha-X99-V1.0": "DDR3",
    "Jingyue-X99-8D3-2.5G": "DDR3",
    "Jingyue-X99-TITANIUM-D4-V1.21": "DDR4",
    "Jingyue-X99M-GAMING-D3": "DDR3",
    "Jingyue-X99M-GAMING-D3-ARGB": "DDR3",
    "Jingyue-X99M-H-D3": "DDR3",
    "Jingyue-X99M-PLUS-D3-V4.0": "DDR3",
    "Jingyue-X99M-PLUS-D3-V4.1": "DDR3",
    "Jingyue-X99M-PLUS-D4-V5.X": "DDR4",
    "Juxieshi-F-X9D-D4": "DDR4",
    "Juxieshi-X99-K9": "DDR4",
    "Kingbox-X99-Ultra-D3": "DDR3",
    "Kingbox-X99-Ultra-D4": "DDR4",
    "Koenao-X99-D3M4": "DDR3",
    "Koenao-X99-EV3-V2.0": "DDR4",
    "Koenao-X99D4M4": "DDR4",
    "Koenao-ZX-X99D3-V2.0": "DDR3",
    "Koenao-ZX-X99D3-V2.0-X99D3201": "DDR3",
    "Soyo-X99E-D3": "DDR3",
    "Aigo-X99L-D3": "DDR3",
    "Huananzhi-X99-8M-T-V1.3": "DDR3",
    "Koenao-ZX-X99D3-V1.5": "DDR3",
    "Yingjie-ZX-X99D3M-V2.1": "DDR3",
    "Jingyue-X99M-PLUS-D3-V5.1": "DDR3",
    "Angxun-X99-DS4-V1.6": "DDR4",
    "Angxun-X99-DS3-V4.0": "DDR3",
    "Juxieshi-X99-K9-D3": "DDR3",
    "Huananzhi-X99-4MT-PLUS-V1.0": "DDR3",
    "Huananzhi-X99-4MF": "DDR4",
    "HSGM-X99-S680": "DDR3",
    "Koenao-ZX-X99D3T-V1.01": "DDR3",
    "Koenao-ZX-X99D3-V1.2": "DDR3",
    "Huananzhi-X99-F8D-PLUS-V1.2": "DDR4",
    "Huananzhi-X99-T8D-V2.4": "DDR3",
    "Juxieshi-X99-V9S": "DDR4",
    "Jingyue-X99-8D4-2.5G-V1.41": "DDR4",
    "Huananzhi-X99-T8-V7.0": "DDR3",
}

DUAL_SOCKET_BOARDS = {
    "Angxun-X99-2D3",
    "Angxun-X99-2D3-V1.0",
    "Angxun-X99-DD31-V1.1",
    "Angxun-X99-DD41-V1.0",
    "Huananzhi-X99-F8D-PLUS-V1.2",
    "Huananzhi-X99-F8D-PLUS-V1.3",
    "Huananzhi-X99-F8D-V2.0",
    "Huananzhi-X99-T8D-V2.4",
    "Jingyue-X99-8D3-2.5G",
    "Jingyue-X99-8D4-2.5G-V1.41",
    "Supermicro-X10DRi",
}

# Boards where base product regex shouldn't warn on generic OEM/rebadged SMBIOS
OEM_GENERIC_PRODUCT_OK = {
    "Angxun-X99-2D3",
    "Angxun-X99-A3-V1.2",
    "Angxun-X99-DD31-V1.1",
    "Angxun-X99-DD41-V1.0",
    "Angxun-X99-P3-V5.23",
    "Angxun-X99-P8D3",
    "Angxun-X99M-DM3-V3.2",
    "Jingsha-X99-8D3",
    "Jingsha-X99SE-D3",
    "Jingsha-X99-V1.0",
    "Jingyue-X99M-GAMING-D3-ARGB",
    "Jingyue-X99M-H-D3",
    "Jingyue-X99M-PLUS-D4-V5.X",
    "Koenao-X99-D3M4",
    "Koenao-X99-EV3",
    "Koenao-X99-EV3-V1.23",
    "Koenao-X99-EV3-V2.0",
    "Koenao-X99D4M4",
    "Koenao-ZX-X99D3-V1.5",
    "Koenao-ZX-X99D3-V2.0",
    "Koenao-ZX-X99D3-V2.0-X99D3201",
    "Yingjie-ZX-X99D3M-V2.1",
    "Huananzhi-X99-4MT-PLUS-V1.0",
    "Jingyue-X99M-PLUS-D3-V5.1",
    "Juxieshi-X99-V9S",
}


def _extract_brand_fields(brand_pe: bytes) -> dict:
    strs = [s.decode("ascii", "ignore") for s in re.findall(rb"[A-Za-z0-9][A-Za-z0-9 \-_/\.\(\)\|:\+]{3,120}", brand_pe)]
    vendor = next((s for s in strs if "SnowMod-X99BIOS (" in s), "SnowMod-X99BIOS (AMI)")
    oem = next((s for s in strs if "SnowMod-X99BIOS | Build:" in s), "")
    tag = ""
    if oem:
        m = re.search(r"Build:\s*([^\s|]+)", oem)
        if m:
            tag = m.group(1)
    if not tag:
        tag = next((s for s in strs if s.startswith("SnowMod-") and " (" not in s and " |" not in s), "")
    sys_prod = next((s for s in strs if "(SnowMod-X99BIOS)" in s), "")
    bios_date = next((s for s in strs if re.fullmatch(r"\d{2}/\d{2}/\d{4}", s)), "")
    bb_ver = next((s for s in strs if " / " in s and "Build:" not in s), "")
    return {
        "brand_vendor": vendor,
        "brand_tag": tag,
        "brand_bios_date": bios_date,
        "brand_sys_product": sys_prod,
        "brand_bb_version": bb_ver,
        "brand_oem_string": oem,
    }


def _detect_rebar_info(mods: dict, baks: dict, extra_bins: list[str]) -> dict:
    has_rebar_dxe = any("rebar" in (m.get("ui") or "").lower() for m in mods.values())
    pcibus_same = mods.get(ac.GUID_PCIBUS, {}).get("pe") == baks.get(ac.GUID_PCIBUS, {}).get("pe")
    has_native_variant = any("_NATIVE_" in x for x in extra_bins)
    if has_rebar_dxe and has_native_variant:
        strategy = "hybrid_rebar_dxe_and_native"
    elif has_rebar_dxe:
        strategy = "rebar_dxe"
    elif pcibus_same:
        strategy = "native_stock_pcibus"
    else:
        strategy = "native_transplanted_pcibus"
    return {
        "strategy": strategy,
        "has_rebar_dxe": has_rebar_dxe,
        "pcibus_modified": not pcibus_same,
    }


def build_board_entry(bdir: pathlib.Path) -> dict:
    bak_f = cr._find_bak_rom(bdir)
    bak_raw = bak_f.read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) >= 0x1000000 else bak_raw
    p8m = ac.find_primary_8m(bdir)
    mod8 = p8m.read_bytes()

    fid = xri.extract_fid(bak8)
    intel_sz = cr.get_intelsetup_size(bak8)
    intel_profile = cr.INTEL_SETUP_PROFILES[intel_sz]

    ffs0 = mod8[0x48 + 0x17] if mod8[0x28:0x2C] == b"_FVH" else 0
    rs = 0x000000 if ffs0 == 0xF8 else 0x040000
    bak_std = xri.extract_stddef_vars(bak8, rs)
    mod_std = xri.extract_stddef_vars(mod8, rs)
    bs_setup = bak_std.get("Setup", b"")
    ms_setup = mod_std.get("Setup", b"")
    setup_deltas = [
        {"offset": f"0x{i:X}", "stock": bs_setup[i], "sweetspot": ms_setup[i]}
        for i in range(min(len(bs_setup), len(ms_setup)))
        if bs_setup[i] != ms_setup[i]
    ]

    mods, _ = ac.extract_modules(mod8)
    baks, _ = ac.extract_modules(bak8)

    a134_info = ac.analyze_a134(mods[ac.GUID_A134]["pe"])
    ppm_info = ac.analyze_ppm(baks[ac.GUID_PPM]["pe"], mods[ac.GUID_PPM]["pe"])
    mp_mod = mods.get(ac.GUID_MPALL)
    mp_ui = mp_mod["ui"] if mp_mod else None
    mp_prefix = mp_ui.replace("MpAll", "") if mp_ui and mp_ui.endswith("MpAll") else None

    brand_pe = mods.get(ac.GUID_BRAND, {}).get("pe") or b""
    brand_fields = _extract_brand_fields(brand_pe)

    bak_fit = xri.parse_fit_entries(bak8)
    mod_fit = xri.parse_fit_entries(mod8)
    bak_uc = [f"{u['cpuid']}:{u['rev']}" for u in bak_fit["ucodes"]]
    mod_uc = [f"{u['cpuid']}:{u['rev']}" for u in mod_fit["ucodes"]]

    from flash_kit import allowed
    bins_8m = sorted(p.name for p in bdir.glob("*_8M.bin") if allowed(p.name))
    roms = sorted(p.name for p in bdir.glob("*.ROM") if allowed(p.name))
    bat_prefix = p8m.stem.removesuffix("_8M")
    spec = xri.inspect_special_ffs(bak8)
    static_smbios = spec.get("DAF4BF89", {}).get("strings", [])[:15]

    curated = CURATED_BOARD_META.get(bdir.name, {})
    shared_siblings = [x for x in SHARED_FID_GROUPS.get(fid, []) if x != bdir.name]

    # Auto-derive expected_product_regex if not curated
    exp_prod_rx = curated.get("expected_product_regex")
    if not exp_prod_rx:
        if bdir.name in OEM_GENERIC_PRODUCT_OK:
            exp_prod_rx = ""
        else:
            # Build safe product token from directory name
            parts = [p for p in bdir.name.split("-") if p.startswith("X99") or len(p) >= 3]
            exp_prod_rx = re.escape(parts[1]) if len(parts) >= 2 else ""

    exp_mem = curated.get("expected_memory", STRICT_MEMORY_BOARDS.get(bdir.name, "ANY"))
    exp_sockets = curated.get("expected_sockets", 2 if bdir.name in DUAL_SOCKET_BOARDS else 1)
    if bdir.name == "Jingsha-X99-V1.0":
        exp_sockets = 1

    readme = (bdir / "README.md").read_text(encoding="utf-8")
    status = "verified" if "✅ 已实机验证" in readme else ("community" if "✅" in readme else "untested")

    return {
        "board": bdir.name,
        "status": status,
        "fid": fid,
        "bak_file": f"原厂底包/{bak_f.name}",
        "bak_size": len(bak_raw),
        "images": {
            "primary_8m": p8m.name,
            "def_8m": p8m.name.replace("_8M.bin", "_DEF_8M.bin") if (bdir / p8m.name.replace("_8M.bin", "_DEF_8M.bin")).exists() else None,
            "all_8m": bins_8m,
            "all_rom": roms,
        },
        "flash_script_prefix": bat_prefix,
        "sockets": exp_sockets,
        "a134": {
            "primary_gen": "Classic" if bdir.name in cr.CLASSIC_BOARDS else "v5-C",
            "diag_tag": None if a134_info["diag"] == "-" else a134_info["diag"],
            "has_opt_v5": any("_V5_8M.bin" in x for x in bins_8m),
            "intel_setup_size": f"0x{intel_sz:04X}",
            "intel_setup_offsets": {k: f"0x{v:04X}" for k, v in intel_profile.items()},
        },
        "mp_all": {
            "enabled": mp_ui is not None,
            "module_name": mp_ui,
            "var_prefix": mp_prefix,
            "has_sa_csr": bool(mp_ui and bdir.name not in cr.CLASSIC_BOARDS),
        } if mp_ui else {"enabled": False},
        "ppm": {
            "strategy": "patched_3site" if ppm_info["patched"] else "stock",
            "sig": ppm_info["sig"],
        },
        "setup": {
            "setup_size": f"0x{len(bs_setup):X}",
            "sweetspot_deltas": setup_deltas,
        },
        "rebar": _detect_rebar_info(mods, baks, bins_8m),
        "microcode": {
            "strategy": "remove_0x306F2_keep_v4_mpdt",
            "removed": [u for u in bak_uc if u not in mod_uc],
            "kept": mod_uc,
            "has_mpdt": mod_fit["has_mpdt"],
        },
        "brand": brand_fields,
        "flash_precheck": {
            "fid": fid,
            "shared_fid_siblings": shared_siblings,
            "expected_memory": exp_mem,
            "expected_sockets": exp_sockets,
            "expected_product_regex": exp_prod_rx,
            "danger_product_regex": curated.get("danger_product_regex", ""),
            "danger_version_regex": curated.get("danger_version_regex", ""),
            "danger_bios_date": curated.get("danger_bios_date", ""),
            "pcb_check_note": curated.get("pcb_check_note", ""),
            "static_smbios_sample": static_smbios,
        },
    }


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def cmd_sync_manifest(_args: argparse.Namespace) -> int:
    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
        key=lambda p: p.name,
    )
    previous = {b["board"]: b for b in load_manifest()["boards"]}
    entries = [b for b in previous.values() if b.get("programmer_only")]
    for d in bdirs:
        old = previous.get(d.name, {})
        if old.get("programmer_only"):
            continue
        refreshed = build_board_entry(d)
        for k in ("images", "flash_precheck", "flash_script_prefix", "windows_tools", "allow_full"):
            if k in old:
                refreshed[k] = old[k]
        entries.append(refreshed)
    if previous.keys() - {b["board"] for b in entries}:
        raise ValueError("Missing registered board")
    payload = {
        "schema_version": 1,
        "board_count": len(entries),
        "shared_fid_groups": SHARED_FID_GROUPS,
        "intel_setup_profiles": {
            f"0x{sz:04X}": {k: f"0x{v:04X}" for k, v in prof.items()}
            for sz, prof in cr.INTEL_SETUP_PROFILES.items()
        },
        "boards": entries,
    }
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    eol = "\r\n" if (MANIFEST_PATH.exists() and b"\r\n" in MANIFEST_PATH.read_bytes()) else "\n"
    manifest_text = json.dumps(payload, indent=2, ensure_ascii=False).replace("\n", eol) + eol
    MANIFEST_PATH.write_bytes(manifest_text.encode("utf-8"))
    print(f"Wrote manifest with {len(entries)} boards -> {MANIFEST_PATH}")
    return 0


def compile_from_common(board_entry: dict, out_dir: pathlib.Path) -> list[pathlib.Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    ml64 = cr.find_msvc_tool("ml64.exe")
    cl = cr.find_msvc_tool("cl.exe")
    link = cr.find_msvc_tool("link.exe")

    chk_obj = out_dir / "chkstk.obj"
    proc = subprocess.run(
        [ml64, "/nologo", "/c", f"/Fo{chk_obj}", str(COMMON_SRC / "chkstk.asm")],
        cwd=out_dir, capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"ml64 failed:\n{proc.stdout}\n{proc.stderr}")

    built: list[pathlib.Path] = []
    offsets = board_entry["a134"]["intel_setup_offsets"]

    def _compile_link(src_c: pathlib.Path, out_name: str, defs: list[str]) -> pathlib.Path:
        obj = out_dir / f"{out_name}.obj"
        efi = out_dir / f"{out_name}.efi"
        cmd_cl = [cl, "/nologo", "/c", "/utf-8", "/O1", "/Gs999999", "/kernel", "/Zl", "/GS-", "/D_AMD64_"] + defs + [
            f"/Fo{obj}", str(src_c)
        ]
        p1 = subprocess.run(cmd_cl, cwd=out_dir, capture_output=True, text=True)
        if p1.returncode != 0:
            raise RuntimeError(f"cl failed for {out_name}:\n{p1.stdout}\n{p1.stderr}")
        cmd_lk = [
            link, "/nologo", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0",
            "/ENTRY:EfiDriverEntry", "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF",
            "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
            str(obj), str(chk_obj), f"/OUT:{efi}",
        ]
        p2 = subprocess.run(cmd_lk, cwd=out_dir, capture_output=True, text=True)
        if p2.returncode != 0:
            raise RuntimeError(f"link failed for {out_name}:\n{p2.stdout}\n{p2.stderr}")
        pe = cr.recompute_pe_checksum(efi.read_bytes())
        efi.write_bytes(pe)
        pe_audit = ad.audit_pe_bytes(pe)
        if not pe_audit["passed"]:
            raise AssertionError(f"PE audit failed for {out_name}: {pe_audit['issues']}")
        return efi

    # 1. A134C001 v5-C (when primary_gen == v5-C or has_opt_v5)
    a134_cfg = board_entry["a134"]
    if a134_cfg["primary_gen"] == "v5-C" or a134_cfg["has_opt_v5"]:
        diag_tag = a134_cfg["diag_tag"] or f"{re.sub(r'[^A-Za-z0-9]', '', board_entry['board'])[:5]}A134Dig"
        defs = [f"/D{k}={v}U" for k, v in offsets.items()] + [f'/DDIAG_VAR_NAME="{diag_tag}"']
        built.append(_compile_link(COMMON_SRC / "A134C001.c", "A134C001", defs))

    # 2. SnowModBrandDxe
    br = board_entry["brand"]
    if br.get("brand_tag"):
        bdefs = [
            f'/DBRAND_VENDOR="{br["brand_vendor"]}"',
            f'/DBRAND_TAG="{br["brand_tag"]}"',
            f'/DBRAND_BIOS_DATE="{br["brand_bios_date"] or "12/11/2026"}"',
            f'/DBRAND_SYS_PRODUCT="{br["brand_sys_product"]}"',
            f'/DBRAND_BB_VERSION="{br["brand_bb_version"]}"',
        ]
        if br.get("brand_oem_string"):
            bdefs.append(f'/DBRAND_OEM_STRING="{br["brand_oem_string"]}"')
        built.append(_compile_link(COMMON_SRC / "SnowModBrandDxe.c", "SnowModBrandDxe", bdefs))

    # 3. X99MpAll (if board uses MpAll)
    mp_cfg = board_entry["mp_all"]
    if mp_cfg.get("enabled"):
        mdefs = [f"/D{k}={v}U" for k, v in offsets.items() if k in (
            "INTEL_SETUP_SIZE", "OFF_OC_FEATURE", "OFF_PL1_VAL", "OFF_CORE_VOLT_MV", "OFF_CORE_VOLT_NEG",
            "OFF_CLR_VOLT_MV", "OFF_CLR_VOLT_NEG", "OFF_SA_VOLT_MV", "OFF_SA_VOLT_NEG",
        )]
        mdefs.append(f'/DMP_VAR_PREFIX="{mp_cfg["var_prefix"]}"')
        mdefs.append(f'/DMP_ENABLE_SA_CSR={1 if mp_cfg.get("has_sa_csr", True) else 0}')
        built.append(_compile_link(COMMON_SRC / "X99MpAll.c", mp_cfg["module_name"], mdefs))

    return built


def cmd_build_drivers(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    entry = next((b for b in manifest["boards"] if b["board"] == args.board), None)
    if entry is None:
        raise SystemExit(f"Board not found in manifest: {args.board}")
    if args.out_dir:
        out_dir = args.out_dir
        built = compile_from_common(entry, out_dir)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            built = compile_from_common(entry, pathlib.Path(tmp))
            for p in built:
                print(f"[BUILT+PASS] {args.board}: {p.name} ({p.stat().st_size}B)")
            return 0
    for p in built:
        print(f"[BUILT+PASS] {args.board}: {p} ({p.stat().st_size}B)")
    return 0


def _apply_pack_and_sync(entry: dict, apply_changes: bool) -> int:
    """Manifest-driven compile -> FFS pack/relocate -> Ppm patch -> NVRAM sync -> verify."""
    bdir = ROOT / entry["board"]
    bak_path = bdir / entry["bak_file"]
    bak_raw = bak_path.read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) >= 0x1000000 else bak_raw
    ifd_me = bak_raw[:0x800000] if len(bak_raw) == 0x1000000 else None
    baks, _ = ac.extract_modules(bak8)
    keep_stock_ppm = (entry["board"] in cr.ORIG_PPM_BOARDS) or (
        entry.get("ppm", {}).get("strategy") == "stock"
    )

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        built = {p.stem: p.read_bytes() for p in compile_from_common(entry, tmp_dir)}

        for img_name in entry["images"]["all_8m"]:
            path8 = bdir / img_name
            orig_8m = path8.read_bytes()
            buf = bytearray(orig_8m)
            changes: list[str] = []

            is_classic = entry["a134"]["primary_gen"] == "Classic" and "_V5_" not in img_name
            if not is_classic and "A134C001" in built:
                mods, errs = ac.extract_modules(bytes(buf))
                if errs:
                    raise RuntimeError(f"Pre-existing error in {path8}: {errs}")
                cur_pe = mods[ac.GUID_A134]["pe"]
                if cur_pe != built["A134C001"]:
                    ui = "A134C001\x00".encode("utf-16le")
                    body = cr.build_sections([(0x13, cr.A134_DEPEX), (0x10, built["A134C001"]), (0x15, ui)])
                    new_ffs = cr.build_ffs(cr.G_A134_LE, 0x07, 0x00, body, state=0xF8)
                    cr.replace_or_relocate_ffs(buf, cr.G_A134_LE, new_ffs)
                    changes.append(f"A134C001({len(built['A134C001'])}B)")

                if not keep_stock_ppm and ac.GUID_PPM in mods:
                    new_ppm_pe, ppm_changed = cr.patch_ppm_pe(mods[ac.GUID_PPM]["pe"])
                    if ppm_changed:
                        orig_ftype, orig_attr, orig_body = 0x07, 0x00, b""
                        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
                            fv_sub = bytes(buf[fv_s : fv_s + fv_l])
                            for fpos, fguid, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                                if fguid == cr.G_PPM_LE:
                                    orig_ftype = ft
                                    orig_attr = fv_sub[fpos + 0x13]
                                    orig_body = fb
                                    break
                        new_body = cr.rebuild_ppm_body_with_pe(orig_body, new_ppm_pe)
                        new_ffs = cr.build_ffs(cr.G_PPM_LE, orig_ftype, orig_attr, new_body, state=0xF8)
                        cr.replace_or_relocate_ffs(buf, cr.G_PPM_LE, new_ffs)
                        changes.append(f"PpmInit({len(new_ppm_pe)}B)")

            nv_actions = cr.sync_nvram(buf, bak8, is_def=("_DEF_" in img_name))
            changes.extend(nv_actions)
            changes.extend(cr.normalize_fvs_pads_and_alignment(buf))

            post_bytes = bytes(buf)
            fit_ok, fit_msg = ac.check_fit_and_ucode(post_bytes)
            if not fit_ok:
                raise AssertionError(f"FIT check failed on {path8}: {fit_msg}")
            p_mods, p_errs = ac.extract_modules(post_bytes)
            p_errs.extend(ac.check_spf_integrity(bak8, post_bytes, baks, p_mods))
            if p_errs:
                raise AssertionError(f"Post container/SPF errors on {path8}: {p_errs}")
            nv_chk = ac.audit_nvram(bak8, post_bytes, is_def=("_DEF_" in img_name))
            if nv_chk["issues"]:
                raise AssertionError(f"Post NVRAM errors on {path8}: {nv_chk['issues']}")
            dxe_items = ad.audit_rom_ffs(post_bytes)
            dxe_bad = [it for it in dxe_items if not it["passed"]]
            if dxe_bad:
                raise AssertionError(f"DXE audit failed on {path8}: {dxe_bad}")
            loc_res = xbl.verify_localization(post_bytes)
            if not loc_res["passed"]:
                raise AssertionError(f"Localization check failed on {path8}: {loc_res['issues']}")

            if post_bytes != orig_8m:
                print(f"[{'WRITE' if apply_changes else 'DRY'}] {entry['board']}/{img_name}: {', '.join(changes)}")
                if apply_changes:
                    path8.write_bytes(post_bytes)
                    rom_path = path8.with_name(img_name.replace("_8M.bin", ".ROM"))
                    if rom_path.exists():
                        use_prefix = ifd_me if ifd_me is not None else rom_path.read_bytes()[:0x800000]
                        rom_path.write_bytes(use_prefix + post_bytes)
            else:
                print(f"[CLEAN] {entry['board']}/{img_name}: converged (no diff)")
    return 0


def cmd_pack_and_sync(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    entry = next((b for b in manifest["boards"] if b["board"] == args.board), None)
    if entry is None:
        raise SystemExit(f"Board not found in manifest: {args.board}")
    return _apply_pack_and_sync(entry, apply_changes=args.apply)


def cmd_verify_all(_args: argparse.Namespace) -> int:
    manifest = load_manifest()
    bm.validate_manifest(manifest, require_reviewed=True, check_top_level=True)
    failures = 0
    for entry in manifest["boards"]:
        if entry.get("programmer_only") or not entry.get("images", {}).get("primary_8m"):
            print(f"[SKIP] {entry['board']} (programmer_only / non-standard layout)")
            continue
        bdir = ROOT / entry["board"]
        bak_path = bdir / entry["bak_file"]
        p8m = bdir / entry["images"]["primary_8m"]
        rom_p = bdir / p8m.name.replace("_8M.bin", ".ROM")
        target = rom_p if rom_p.exists() else p8m

        r_ver = xri.verify_image(target, bak_path)
        dxe_items = ad.audit_rom_ffs(p8m.read_bytes())
        dxe_bad = [it for it in dxe_items if not it["passed"]]
        loc_res = xbl.verify_localization(p8m.read_bytes())

        errs = list(r_ver["errors"])
        for it in dxe_bad:
            errs.append(f"DXE {it['label']}: {it['issues']}")
        if not loc_res["passed"]:
            errs.extend(f"Localize: {x}" for x in loc_res["issues"])

        # Verify no outer 0x13 (DXE_DEPEX) section present in bak was dropped
        bak_bytes = bak_path.read_bytes()
        bak8 = bak_bytes[0x800000:] if len(bak_bytes) == 0x1000000 else bak_bytes
        cur8 = p8m.read_bytes()
        bak_depex: dict[bytes, bytes] = {}
        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bak8):
            fv_sub = bak8[fv_s : fv_s + fv_l]
            for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                if ft != 0xF0:
                    for st, sd in cr.parse_outer_sections(fb):
                        if st == 0x13:
                            bak_depex[fg] = sd
                            break
        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(cur8):
            fv_sub = cur8[fv_s : fv_s + fv_l]
            for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                if ft != 0xF0 and fg in bak_depex:
                    cur_depex = next((sd for st, sd in cr.parse_outer_sections(fb) if st == 0x13), None)
                    if cur_depex != bak_depex[fg]:
                        errs.append(f"Missing/mismatched outer DXE_DEPEX on {uuid.UUID(bytes_le=fg)}")

        if entry["fid"] != r_ver["fid"]:
            errs.append(f"Manifest FID mismatch: {entry['fid']} != {r_ver['fid']}")

        if errs:
            failures += 1
            print(f"[FAIL] {entry['board']}: {errs}")
        else:
            print(
                f"[PASS] {entry['board']:35} | $FID={entry['fid']:9} | "
                f"DXE={len(dxe_items)} | Glyphs={loc_res['total_glyphs']}(miss=0)"
            )
    print(f"\nVerified {len(manifest['boards'])} boards: {failures} failed.")
    return 1 if failures else 0


def cmd_gen_flash_scripts(args: argparse.Namespace) -> int:
    from flash_kit import build
    build(args.board, dry=args.dry_run)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="SnowMod-X99BIOS unified board pipeline")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sm = sub.add_parser("sync-manifest", help="Generate/refresh common/boards.json from repo")
    p_sm.set_defaults(func=cmd_sync_manifest)

    p_va = sub.add_parser("verify-all", help="Verify all boards against common/boards.json")
    p_va.set_defaults(func=cmd_verify_all)

    p_bd = sub.add_parser("build-drivers", help="Compile DXE drivers for a board from common/src/")
    p_bd.add_argument("--board", required=True)
    p_bd.add_argument("--out-dir", type=pathlib.Path, default=None)
    p_bd.set_defaults(func=cmd_build_drivers)

    p_ps = sub.add_parser("pack-and-sync", help="Compile, relocate, sync NVRAM, and verify a board")
    p_ps.add_argument("--board", required=True)
    p_ps.add_argument("--apply", action="store_true", help="Write changes to disk (default dry-run)")
    p_ps.set_defaults(func=cmd_pack_and_sync)

    p_gf = sub.add_parser("gen-flash-scripts", help="Build v6.5 flash kits")
    p_gf.add_argument("--board", default=None)
    p_gf.add_argument("--dry-run", action="store_true")
    p_gf.set_defaults(func=cmd_gen_flash_scripts)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
