@echo off
setlocal
set "REC=%~f0"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=[IO.File]::ReadAllText($env:REC); & ([scriptblock]::Create(($s -split ('#==BODY'+'=='),2)[1]))"
pause
exit /b
#==BODY==
$ErrorActionPreference='Stop'
$root=Split-Path $env:REC
Add-Type -TypeDefinition @"
using System;
using System.IO.MemoryMappedFiles;
using System.Text;
using System.Collections.Generic;
using System.Globalization;
public class SnowSensors:IDisposable {
 MemoryMappedFile m;
 MemoryMappedViewAccessor v;
 public List<string> names=new List<string>();
 List<long> offsets=new List<long>();
 long poll;
 public string Str(long p,int n){
  byte[] a=new byte[n]; v.ReadArray(p,a,0,n);
  int z=Array.IndexOf(a,(byte)0);
  return Encoding.Default.GetString(a,0,z<0?n:z).Replace(',',' ').Trim();
 }
 public void Open(string path){
  m=path==null||path==""?MemoryMappedFile.OpenExisting(@"Global\HWiNFO_SENS_SM2",MemoryMappedFileRights.Read):MemoryMappedFile.CreateFromFile(path);
  v=m.CreateViewAccessor(0,0,MemoryMappedFileAccess.Read);
  if(v.ReadUInt32(0)!=0x53695748)throw new Exception("HWiNFO signature");
  foreach(int p in new int[]{12,16}){
   long r=v.ReadUInt32(p+20), sz=v.ReadUInt32(p+24), n=v.ReadUInt32(p+28);
   if(sz<316||sz>8192||n<1||n>30000||r+n*sz>v.Capacity)continue;
   poll=p;
   for(int j=0;j<n;j++){
    long a=r+j*sz;
    string label=Str(a+12,128);
    if(!System.Text.RegularExpressions.Regex.IsMatch(label,@"core|cpu|ring|uncore|cache|memory|dimm|dram|bus clock|^IA|^PL[12]|^SA |^CLR|^GPU (Clock|Core|Utilization|D3D|Power|Temperature|Load)|frame|fps|limit|thermal|throttl|EDP|WHEA|VCC|VRM|PROCHOT",System.Text.RegularExpressions.RegexOptions.IgnoreCase))continue;
    names.Add(j+" "+label+" ["+Str(a+268,16)+"]"); offsets.Add(a+284);
   }
   return;
  }
  throw new Exception("Invalid SM2 layout");
 }
 public long Stamp(){return v.ReadInt64(poll);}
 public double[] Sample(){
  if(v.ReadUInt32(0)!=0x53695748)throw new Exception("HWiNFO stopped");
  double[] a=new double[offsets.Count];
  for(int i=0;i<a.Length;i++)a[i]=v.ReadDouble(offsets[i]);
  return a;
 }
 public string Csv(double[] a){
  return String.Join(",",Array.ConvertAll(a,x=>x.ToString("0.####",CultureInfo.InvariantCulture)));
 }
 public void Dispose(){if(v!=null)v.Dispose();if(m!=null)m.Dispose();}
}
public static class SnowLoad {
 static volatile int sink;
 public static volatile bool stop;
 public static void Start(int n,bool burst){
  stop=false;
  var sw=System.Diagnostics.Stopwatch.StartNew();
  for(int i=0;i<n;i++){
   var t=new System.Threading.Thread(delegate(){
    int x=1;
    while(!stop && sw.ElapsedMilliseconds<12000){
     if(burst && sw.ElapsedMilliseconds%1000>=400){System.Threading.Thread.Sleep(10);continue;}
     for(int j=0;j<50000;j++)x=unchecked(x*1664525+1013904223);
     sink=x;
    }
    GC.KeepAlive(sink);
   });
   t.IsBackground=true;
   t.Start();
  }
 }
}
"@
$h=New-Object SnowSensors
$w=$null
try {
 $h.Open('')
 $temp=@(for($i=0;$i -lt $h.names.Count;$i++){if($h.names[$i] -match '^\d+ CPU Package \[(?!W|V).{1,3}\]$'){$i}})
 if(!$temp.Count){throw '未找到 CPU Package 温度，检查 HWiNFO 共享设置'}
 if((Read-Host '约 100 秒分线程测试，CPU 封装温度达到 85 度停止。输入 YES 开始') -ne 'YES'){return}
 $file=Join-Path $root ("Threads-"+(Get-Date -Format yyyyMMdd-HHmmss)+".csv")
 $w=[IO.StreamWriter]::new($file,$false,[Text.Encoding]::UTF8)
 $w.AutoFlush=$true
 $w.WriteLine('Time,Phase,Stamp,'+($h.names -join ','))
 Write-Host $file
 $usage=@{}
 for($i=0;$i -lt $h.names.Count;$i++){
  if($h.names[$i] -match '^\d+ (Core (\d+) T\d+) Usage '){
   $thread=$Matches[1]
   $core=$Matches[2]
   $eff=$h.names -match "^\d+ $thread Effective Clock "
   $clk=$h.names -match "^\d+ Core $core Clock "
   if($eff -and $clk){$usage[$i]=@($h.names.IndexOf($eff[0]),$h.names.IndexOf($clk[0]))}
  }
 }
 $last=-1
 $timer=[Diagnostics.Stopwatch]::StartNew()
 foreach($n in 0,1,2,4,6,8,12,-1){
  $phase=if($n -eq -1){'Burst4'}else{"Threads$n"}
  Write-Host $phase
  $t=[Diagnostics.Stopwatch]::StartNew()
  $started=$false
  while($t.ElapsedMilliseconds -lt 12000){
   $stamp=$h.Stamp()
   if($stamp -ne $last){
    $a=$h.Sample()
    $last=$stamp
    $timer.Restart()
    $tag=if($started){$phase}else{"Before-$phase"}
    $w.WriteLine((Get-Date -Format o)+",$tag,$stamp,"+$h.Csv($a))
    if($started -and $usage.Count){
     $busy=-1
     foreach($idx in $usage.Keys){if($busy -lt 0 -or $a[$idx] -gt $a[$busy]){$busy=$idx}}
     $pair=$usage[$busy]
     Write-Host ('最忙线程 {0:F1}% 核心 {1:F0} MHz 有效 {2:F0} MHz' -f $a[$busy],$a[$pair[1]],$a[$pair[0]])
    }
    foreach($k in $temp){if(!($a[$k] -gt 0 -and $a[$k] -lt 85)){throw '温度过高或读数无效'}}
    if(!$started){
     if($n -gt 0){[SnowLoad]::Start($n,$false)}
     if($n -lt 0){[SnowLoad]::Start(4,$true)}
     $started=$true
    }
   }
   if($timer.Elapsed.TotalSeconds -gt 6){throw '共享数据已停止刷新'}
   Start-Sleep -Milliseconds 250
  }
  [SnowLoad]::stop=$true
  Start-Sleep -Milliseconds 500
 }
} finally {
 [SnowLoad]::stop=$true
 if($w){$w.Dispose()}
 $h.Dispose()
}
