# Runs a list of build scripts in order, each in its own headless Unreal process; stops on the first Python error.
param([string[]]$Tasks)
$Tasks=$Tasks -join "," -split ","
foreach($t in $Tasks){
  "=== $t"
  $out=& (Join-Path $PSScriptRoot 'ue.ps1') -Task $t -Timeout 2400
  $out | Select-String 'BR: |Error:|Fatal' | % { $_.Line.Substring(0,[Math]::Min(400,$_.Line.Length)) } | Select -Last 25
  if($out -match 'LogPython: Error'){ "STOPPED at $t"; break }
}
