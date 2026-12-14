# Imports each GLB in its own Unreal process so memory is freed between heavy Nanite builds.
param([string[]]$Names)
$models=Join-Path (Split-Path (Split-Path $PSScriptRoot)) 'models'
$Names=@($Names -join "," -split "," | ? {$_})
if(-not $Names){$Names=Get-ChildItem $models -Filter *.glb | % BaseName}
foreach($n in $Names){
  $os=Get-CimInstance Win32_OperatingSystem
  while((100-($os.FreePhysicalMemory/$os.TotalVisibleMemorySize*100)) -gt 80){Start-Sleep 20;$os=Get-CimInstance Win32_OperatingSystem}
  $env:TITAN_ONLY=$n
  & (Join-Path $PSScriptRoot 'ue.ps1') -Task import_models -Timeout 1800 | Select-String 'BR: |Fatal' | % { $_.Line.Substring(0,[Math]::Min(220,$_.Line.Length)) }
}
