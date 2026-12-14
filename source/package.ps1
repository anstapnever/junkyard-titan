# Cooks and packages the game into Build\Windows (Shipping, hidden, low priority).
$root=Split-Path (Split-Path $PSScriptRoot)
$proj=Join-Path $root 'Game\Titan\Titan.uproject'
$out=Join-Path $root 'Build'
$log=Join-Path $root 'Game\Titan\Saved\Logs\package.log'
$args=@('BuildCookRun',('-project="'+$proj+'"'),'-noP4','-platform=Win64','-clientconfig=Shipping','-cook','-map=/Game/Titan/Junkyard','-stage','-pak','-archive',('-archivedirectory="'+$out+'"'),'-unattended','-utf8output','-nocompileeditor','-skipbuildeditor','-nodebuginfo','-prereqs')
$p=Start-Process -FilePath 'D:\UE_5.9\Engine\Build\BatchFiles\RunUAT.bat' -ArgumentList $args -WindowStyle Hidden -PassThru -RedirectStandardOutput $log -RedirectStandardError ($log+'.err')
try{$p.PriorityClass='BelowNormal'}catch{}
$p.WaitForExit()
Get-Content $log | Select-String 'BUILD SUCCESSFUL|BUILD FAILED|AutomationTool exiting|Error:' | Select-Object -Last 15 | % { $_.Line.Substring(0,[Math]::Min(300,$_.Line.Length)) }
Get-ChildItem $out -Recurse -Filter *.exe -ErrorAction SilentlyContinue | % FullName
