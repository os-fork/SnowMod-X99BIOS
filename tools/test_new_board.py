"""在独立临时仓库中测试新增主板和固件，不复制、不调用 FPT。"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from flash_kit import ROOT, COMMON, TOOLS, encode


def verify():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        common = root/"common"
        common.mkdir()
        for path in COMMON.glob("flash-*"):
            shutil.copyfile(path, common/path.name)
        (root/"tools").mkdir()
        tool = root/"tools/flash_kit.py"
        shutil.copyfile(ROOT/"tools/flash_kit.py", tool)
        shutil.copyfile(ROOT/"tools/hardware.py", tool.with_name("hardware.py"))
        shutil.copyfile(ROOT/"tools/board_metadata.py", tool.with_name("board_metadata.py"))
        data = json.loads((COMMON/"boards.json").read_bytes())
        board = next(b for b in data["boards"] if b["board"] == "Aigo-X99-D3MAX")
        board["board"] = "Demo-X99"
        board["sockets"] = 1
        board["flash_precheck"]["expected_sockets"] = 1
        board["flash_precheck"]["shared_fid_siblings"] = []
        board["flash_precheck"]["fid"] = board["fid"]
        board["images"].update(all_8m=["DEMO_8M.bin"], primary_8m="DEMO_8M.bin", def_8m=None, all_rom=[])
        folder = root/board["board"]
        folder.mkdir()
        for name in TOOLS:
            (folder/name).write_bytes(b"fixture only")
        for name in ("DEMO_8M.bin","DEMO_DEF_8M.bin","BACKUP_INITIAL_BIOS_8M.bin"):
            (folder/name).write_bytes(board["fid"].encode().ljust(8388608,b"_"))
        (common/"boards.json").write_bytes(encode(dict(boards=[board])))
        (root/"manifest.json").write_bytes(encode(dict(boards=[],boardCount=0)))
        wf = root/".github/workflows/build-flash-kits.yml"
        wf.parent.mkdir(parents=True)
        wf.write_text('package_and_upload "Demo" "Demo-X99" "demo.zip"')
        command = [sys.executable,tool,"--board","Demo-X99"]
        # 未审核新板（precheck_reviewed=false）必须被构建和登记入口拦截。
        board["precheck_reviewed"] = False
        (common/"boards.json").write_bytes(encode(dict(boards=[board])))
        assert subprocess.run(command,capture_output=True).returncode != 0
        assert subprocess.run(command+["--register","DEMO_DEF_8M.bin"],capture_output=True).returncode != 0
        board["precheck_reviewed"] = True
        (common/"boards.json").write_bytes(encode(dict(boards=[board])))
        subprocess.run(command,check=True)
        bat = folder/"一键刷写BIOS.bat"
        before = bat.read_bytes()
        assert before == (ROOT/"Aigo-X99-D3MAX/一键刷写BIOS.bat").read_bytes()
        assert subprocess.run(command+["--register","BACKUP_INITIAL_BIOS_8M.bin"],capture_output=True).returncode
        subprocess.run(command+["--register","DEMO_DEF_8M.bin"],check=True)
        subprocess.run(command+["--check"],check=True)
        assert before == bat.read_bytes()
        cfg = json.loads((folder/"board.json").read_bytes())
        assert [v["role"] for v in cfg["variants"]] == ["bios_8m_primary","bios_8m_default"]
        if sys.platform == "win32":
            # 使用纯文本假工具和函数替身，只运行 BAT 内嵌菜单。
            body = before.decode().split("#===PS===")[1]
            assert body.count("& $Exe @Options") == 1
            body = body.replace("& $Exe @Options","Invoke-Fixture @Options")
            body = body.replace("    Wait-KeyExit $ExitCode","    exit $ExitCode")
            mocks = r"""
function Get-CimInstance($Class) {
    [pscustomobject]@{Product='X99';UUID='aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa';Name='CPU';SMBIOSMemoryType=24}
}
function Get-ItemProperty { @{PEFirmwareType=2} }
function Get-Partition { @{DiskNumber=0} }
function Get-Disk { @{PartitionStyle='GPT'} }
function Read-Host { $script:Answers.Dequeue() }
function Invoke-Fixture {
    $script:LASTEXITCODE = 0
    Add-Content -Encoding UTF8 events.txt ($args -join ' ')
    if ($env:CASE -eq '201') { return 'Error 201: cannot be run on the current platform' }
    if ($args[0] -eq '-d') {
        if ($args.Count -eq 2) { Copy-Item DEMO.ROM $args[1] }
        else { Copy-Item DEMO_DEF_8M.bin $args[1] }
    }
    if ($env:CASE -eq 'verify' -and $args[1] -like '日志*') { return 'Error 280: simulated' }
    return 'FPT Operation Passed'
}
$script:Answers = [Collections.Queue]::new()
$sequence = switch ($env:CASE) {
    'extract' { 'A','E','1','YES' }
    'backup' { 'A','B' }
    'blocked' { 'A','F' }
    'romonly' { '2','Y' }
    default { '2','YES' }
}
foreach ($x in $sequence) { $script:Answers.Enqueue($x) }
"""
            runner = folder/"simulate.ps1"
            runner.write_text(body.replace("Clear-Host", mocks),encoding="utf-8-sig")
            import os
            for case in ("201","ok","verify","extract","backup","blocked","romonly"):
                if case == "extract":
                    prefix = bytearray(8388608)
                    prefix[16:20] = bytes.fromhex("5aa5f00f")
                    prefix[22] = 4
                    prefix[68:72] = bytes.fromhex("0008ff0f")
                    (folder/"DEMO.ROM").write_bytes(prefix+(folder/"DEMO_8M.bin").read_bytes())
                    subprocess.run(command+["--register","DEMO.ROM"],check=True)
                if case == "romonly":
                    (folder/"DEMO_8M.bin").rename(folder/"not-listed.bak")
                prior = set(folder.glob("日志/*-兼容性报告.json"))
                events = folder/"events.txt"
                events.write_text("")
                r = subprocess.run(["powershell.exe","-NoProfile","-NonInteractive","-ExecutionPolicy","Bypass","-File",runner,bat],
                                   env=dict(os.environ,CASE=case),capture_output=True)
                calls = events.read_text(encoding="utf-8-sig").splitlines()
                reports = set(folder.glob("日志/*-兼容性报告.json")) - prior
                if case != "blocked":
                    assert len(reports) == 1, (case,r.stdout[-450:],r.stderr[-450:])
                    report = json.loads(reports.pop().read_bytes())
                    assert all(v is None or isinstance(v,(str,int,bool)) for v in report.values()), report
                    assert report["source"] == "windows"
                    assert report["stage"] == {"201":"probe","backup":"backup"}.get(case,"verify"), (case,report,calls,r.stdout.decode("utf8","replace")[:800])
                    assert report["errorCode"] == {"201":201,"verify":280}.get(case), (case,report,calls,r.stdout[-500:])
                    assert report["result"] == ("failed" if case in ("201","verify") else "success")
                if case == "201":
                    ok = r.returncode == 1 and calls == ["-i"]
                elif case in ("extract","romonly"):
                    ok = r.returncode == 0 and len(calls)==5 and calls[3].endswith("-提取BIOS.bin -bios")
                elif case == "blocked":
                    ok = r.returncode == 1 and calls == ["-i"]
                elif case == "backup":
                    ok = r.returncode == 0 and len(calls)==2 and "本机备份\\" in calls[1] and calls[1].endswith("-完整SPI备份.bin")
                elif case == "verify":
                    ok = r.returncode == 1 and len(calls) == 4 and b"DO NOT REBOOT" in r.stdout
                else:
                    ok = r.returncode == 0 and len(calls)==4 and calls[2] == "-f DEMO_DEF_8M.bin -bios"
                if not ok:
                    raise RuntimeError((calls, (r.stdout+r.stderr).decode("utf8","replace")[-950:]))
        print("PASS new board + registration + backup exclusion + menu")


if __name__ == "__main__":
    verify()

