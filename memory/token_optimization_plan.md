# Token 优化方案 - 阶段备忘

> 记录日期：2026-07-06
> 状态：阶段一待执行，阶段二已确认逻辑

## 阶段一：立即执行（待姜姜确认）
1. MEMORY.md 瘦身 → ARCHIVE.md 冷归档
2. bootstrapMaxChars 压降至 12,000
3. compaction 激进参数调整
4. 监控缓存命中率

## 阶段二：技术备忘（缓存问题解决后执行）
### 底层解决逻辑
- 路径纠正为 `sop/`（非 `sops/`）
- Spawn 时通过 payload 注入 `sop/data/maker_checker_etl.md` 绝对路径或核心规则文本
- Auditor 设置降级容错机制：
  - JSON Schema 校验失败 → 标为 `flagged`（非 `rejected`）
  - 附带 Error Log 返回主控
  - 主控决定重新抓取或人工介入
