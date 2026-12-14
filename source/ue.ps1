param([Parameter(Mandatory=$true)][string]$Task,[int]$Timeout=3600)
$ErrorActionPreference='Stop'
$game=Join-Path (Split-Path $PSScriptRoot) 'Titan'
$project=Join-Path $game 'Titan.uproject'
$script=(Join-Path $PSScriptRoot ($Task+'.py')).Replace('\','/')
$log=Join-Path $game ('Saved\Logs\'+$Task+'.log')
$exe='D:\UE_5.9\Engine\Binaries\Win64\UnrealEditor-Cmd.exe'
$opts=@(('"'+$project+'"'),'-run=pythonscript',('-script="'+$script+'"'),'-unattended','-NoSplash','-nosound','-nullrhi','-nop4','-NoLiveCoding',('-abslog="'+$log+'"'))
$p=Start-Process -FilePath $exe -WindowStyle Hidden -WorkingDirectory $game -ArgumentList $opts -PassThru
try{$p.PriorityClass='BelowNormal'}catch{}
if(-not $p.WaitForExit($Timeout*1000)){ $p.Kill(); 'TIMEOUT' }
Select-String -LiteralPath $log -Pattern 'BR: |Error|error:' | Select-Object -Last 60 | ForEach-Object { $_.Line }
exit $p.ExitCode
