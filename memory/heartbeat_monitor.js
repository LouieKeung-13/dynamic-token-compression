#!/usr/bin/env node
// Heartbeat Memory Monitoring Script (v4)
// 执行时机：每次 heartbeat 检查时

const fs = require('fs');
const path = require('path');

const workspaceRoot = path.join(process.env.USERPROFILE, '.openclaw', 'workspace');
const memoryDir = path.join(workspaceRoot, 'memory');
const memoryMd = path.join(workspaceRoot, 'MEMORY.md');
const thresholdBytes = 5000;     // 增量日志体积阈值：5KB
const thresholdDays = 3;         // 距上次更新天数阈值
const minValidBytes = 500;       // 触发时间阈值的最小实质增量
const actionFlag = '[Action Required]';

// 1. 获取时间与增量
const stats = fs.statSync(memoryMd);
const lastModified = stats.mtimeMs;
const daysSinceUpdate = (Date.now() - lastModified) / (1000 * 60 * 60 * 24);

const mdFiles = fs.readdirSync(memoryDir)
  .filter(f => f.endsWith('.md') && f !== 'token_optimization_plan.md' && f !== 'heartbeat_monitor.js' && f !== 'heartbeat_monitor.ps1')
  .map(f => fs.statSync(path.join(memoryDir, f)));

const totalSize = mdFiles.reduce((sum, f) => sum + f.size, 0);

// 2. 核心判定逻辑 (跃迁式判定)
let needsAction = false;
let reason = '';

if (totalSize > thresholdBytes) {
  needsAction = true;
  reason = `增量积压 (${totalSize}B > ${thresholdBytes}B)`;
} else if (daysSinceUpdate >= thresholdDays && totalSize > minValidBytes) {
  needsAction = true;
  reason = `时间阈值触达 (${daysSinceUpdate.toFixed(1)}天) 且存在有效增量`;
}

// 3. 状态输出
if (needsAction) {
  console.log(`${actionFlag} | 触发源: ${reason} | 待提炼大小: ${totalSize} bytes`);
} else {
  console.log(`OK | 状态: 记忆水位安全 | 当前增量: ${totalSize} bytes`);
}