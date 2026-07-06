# Heartbeat Memory Monitoring Script (v4)
# 执行时机：每次 heartbeat 检查时

$WorkspaceRoot = Join-Path $env:USERPROFILE ".openclaw\workspace"
$MemoryDir = Join-Path $WorkspaceRoot "memory"
$MemoryMd = Join-Path $WorkspaceRoot "MEMORY.md"
$ThresholdBytes = 5000      # 增量日志体积阈值：5KB
$ThresholdDays = 3          # 距上次更新天数阈值
$MinValidBytes = 500        # 触发时间阈值的最小实质增量
$ActionRequiredFlag = "[Action Required]"

# 1. 获取时间与增量
$LastModified = (Get-Item $MemoryMd).LastWriteTime
$DaysSinceUpdate = (New-TimeSpan -Start $LastModified -End (Get-Date)).TotalDays

$MdFiles = Get-ChildItem $MemoryDir -Filter "*.md" -File | Where-Object { $_.Name -ne "token_optimization_plan.md" }
$TotalSize = if ($MdFiles) { ($MdFiles | Measure-Object -Property Length -Sum).Sum } else { 0 }

# 2. 核心判定逻辑 (跃迁式判定)
$NeedsAction = $false
$Reason = ""

if ($TotalSize -gt $ThresholdBytes) {
    $NeedsAction = $true
    $Reason = "增量积压 ($($TotalSize)B > $($ThresholdBytes)B)"
}
elseif ($DaysSinceUpdate -ge $ThresholdDays -and $TotalSize -gt $MinValidBytes) {
    $NeedsAction = $true
    $Reason = "时间阈值触达 ($($DaysSinceUpdate.ToString('F1'))天) 且存在有效增量"
}

# 3. 状态输出
if ($NeedsAction) {
    Write-Output "$ActionRequiredFlag | 触发源: $Reason | 待提炼大小: $TotalSize bytes"
}
else {
    Write-Output "OK | 状态: 记忆水位安全 | 当前增量: $TotalSize bytes"
}