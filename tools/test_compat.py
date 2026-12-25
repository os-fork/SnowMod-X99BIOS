"""使用模拟硬件核对三端反馈，测试中不调用 FPT、网络或系统剪贴板。"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import subprocess

ROOT = Path(__file__).resolve().parents[1]
KEYS = set("schema kitVersion source board fid boardModel pcb pch cpu memory os osBuild bootMode memoryIntegrity fptVersion meVersion spiChip stage result errorCode".split())


def test(gui):
    module = (ROOT/"common/flash-compat.ps1").read_text(encoding="utf8")
    shared = module.split("function Show-CompatReport")[0]+"function Get-CompatIntegrity"+module.split("function Get-CompatIntegrity")[1]
    assert shared == (gui/"src-tauri/src/compat.ps1").read_text(encoding="utf8")
    checker = (ROOT/"tools/兼容性体检.bat").read_text(encoding="utf8")
    assert all(x not in checker.lower() for x in ("-verb runas", "invoke-flashtool", "fptw64.exe", "invoke-webrequest", "start-process"))
    with TemporaryDirectory() as work:
        tmp = Path(work)
        body = checker.split("#===PS===")[1]
        mocks = r"""
function Get-CimInstance($Class) {
    [pscustomobject]@{
        Name='Intel LPC E5-2678 v3';Product='X99-TF';Version='V3.0'
        BuildNumber='26100';SMBIOSMemoryType=24;SecurityServicesRunning=@(2)
        PNPDeviceID='PCI\VEN_8086&DEV_8D47&SUBSYS_AABBCCDD&REV_05\SECRET42'
        SerialNumber='SECRET42';UUID='SECRET42';UserName='SECRET42'
    }
}
function Get-ItemProperty { @{PEFirmwareType=2} }
function Set-Clipboard { throw 'Unexpected clipboard access' }
"""
        runner = tmp/"check.ps1"
        runner.write_text(body.replace('Clear-Host', mocks)+r"""
$data.board='Huananzhi-X99-TF-V3.0'
$data.fid='G3X99916'
$data.fpt='9.1.10.1000'
$data.raw='C:\Users\SECRET42'
$data.extra='SECRET42'
New-CompatReport $data windows probe failed 201 | ConvertTo-Json -Depth 4 | Set-Content sample.json -Encoding UTF8
$data.model='C:\Users\SECRET42'
$data.devices=@($data.devices[0],$data.devices[0])
New-CompatReport $data windows backup failed 26 | ConvertTo-Json -Depth 4 | Set-Content ambiguous.json -Encoding UTF8
""",encoding="utf-8-sig")
        subprocess.run(["powershell.exe","-NoProfile","-NonInteractive","-ExecutionPolicy","Bypass","-File",runner,runner],cwd=tmp,check=True,stdout=subprocess.DEVNULL)
        def load(name):
            text = (tmp/name).read_text(encoding="utf-8-sig")
            assert "SECRET42" not in text
            data = json.loads(text)
            assert set(data)==KEYS
            return data
        hw=load("兼容性体检报告.json")
        assert (hw["source"],hw["stage"],hw["result"],hw["fptVersion"])==("standalone","hardware","observed",None)
        assert hw["pch"]==dict(vendor="8086",device="8D47",revision="05") and hw["memoryIntegrity"] is True
        assert hw["errorCode"] is None and hw["board"] is None and hw["fid"] is None
        assert hw["cpu"]=="E5-2678 v3" and hw["osBuild"]=="26100"
        bad=load("ambiguous.json")
        assert bad["boardModel"] is None and bad["pch"] is None
        sample=load("sample.json")
        js = tmp/"compare.mjs"
        js.write_text("import { compatibilityReport as build } from "+json.dumps((gui/"src/utils/compatReport.ts").resolve().as_uri())+";\n"+r"""
import fs from 'node:fs';
import assert from 'node:assert/strict';
const compat = JSON.parse(fs.readFileSync('兼容性体检报告.json','utf8'));
compat.serial='SECRET42';
compat.pch.instance='SECRET42';
const snap={probe:{compat,probeOk:false,rawFptOutput:'Intel (R) Flash Programming Tool Version: 9.1.10.1000\nError 201: SECRET42',fptErrorCode:'ERROR_201_PLATFORM'},
artifact:{manifestBoardId:'Huananzhi-X99-TF-V3.0',detectedFid:'G3X99916',path:'SECRET42'}};
fs.writeFileSync('gui.json',JSON.stringify(build(snap)));
for (const n of [103,201,26,280,284]) {
 const report=build(snap,{stage:'backup',error:{code:'backup_failed',detail:'Error '+n+': SECRET42'}});
 assert.equal(report.stage,'backup');
 assert.equal(report.errorCode,n);
 assert(!JSON.stringify(report).includes('SECRET42'));
}
snap.flash={success:true,verified:false,fptErrorCode:'READ_FAILED',fptDiagnosis:'Error 280: SECRET42'};
assert.equal(build(snap).stage,'verify');
assert.equal(build(snap).errorCode,280);
snap.flash={success:true,verified:true};
assert.equal(build(snap).errorCode,null);
assert.equal(build(snap).result,'success');
snap.flash={success:false,verified:false,stdout:'Error 201: SECRET42'};
assert.equal(build(snap).stage,'write');
""",encoding="utf8")
        subprocess.run(["node","--experimental-strip-types",js],cwd=tmp,check=True)
        actual=load("gui.json")
        assert actual==dict(sample,source="gui"), (sample,actual)
        print("PASS schema 1, 3 sources, redaction, stage and error cases")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--gui",required=True,type=Path)
    test(p.parse_args().gui)
