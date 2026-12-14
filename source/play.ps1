param([string]$Mode='TitanLook',[int]$Timeout=600,[string]$Extra='')
# Runs the game offscreen in the editor binary (no window on the user's screen).
$ErrorActionPreference='Stop'
$game=Join-Path (Split-Path $PSScriptRoot) 'Titan'
$log=Join-Path $game ('Saved\Logs\'+$Mode+'.log')
$exe='D:\UE_5.9\Engine\Binaries\Win64\UnrealEditor-Cmd.exe'
$opts=@(('"'+$game+'\Titan.uproject"'),'/Game/Titan/Junkyard','-game','-RenderOffscreen','-windowed','-ResX=1920','-ResY=1080','-ForceRes','-NoSplash','-NoScreenMessages','-unattended','-nosound','-nop4','-NoLiveCoding',('-abslog="'+$log+'"'),('-'+$Mode))
if($Extra){$opts+=$Extra.Split(' ')}
$p=Start-Process -FilePath $exe -WindowStyle Hidden -WorkingDirectory $game -ArgumentList $opts -PassThru
try{$p.PriorityClass='BelowNormal'}catch{}
if(-not $p.WaitForExit($Timeout*1000)){ $p.Kill(); 'TIMEOUT' }
Select-String -LiteralPath $log -Pattern 'BRTEST|Error|error:|Shader|Screenshot' | Select-Object -Last 40 | ForEach-Object { $_.Line }
exit $p.ExitCode
