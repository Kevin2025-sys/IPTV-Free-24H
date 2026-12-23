# 注册每天定时运行的本机更新任务（Windows 任务计划程序）
# 用法：在 PowerShell 中执行本脚本；可用 -At 参数修改每天运行时间，默认 08:00
param(
    [string]$At = "08:00",
    [string]$TaskName = "IPTV-Free-24H-LocalUpdate"
)
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$bat = Join-Path $repo "run_update.bat"
if (-not (Test-Path $bat)) { throw "未找到 $bat" }

$action = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c `"$bat`"" -WorkingDirectory $repo
$trigger = New-ScheduledTaskTrigger -Daily -At $At
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 2) -MultipleInstances IgnoreNew
$user = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name

Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Settings $settings -User $user -Description "每天自动检测并更新 IPTV 播放列表（本地运行 local_update.py），随后推送到 GitHub" -Force | Out-Null
Write-Output "已注册每日任务：$TaskName，每天 $At 运行（错过时间会在开机后补跑）"
Get-ScheduledTask -TaskName $TaskName | Select-Object TaskName, State | Format-Table -AutoSize
