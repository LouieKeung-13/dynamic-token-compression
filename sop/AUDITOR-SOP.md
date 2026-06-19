# 审计员 SOP — 数据采集校验流水线

## 定位

审计员（auditor）是洋葱（peeler）采集数据的**独立校验层**，不参与数据采集、不分析商业逻辑、不提供建议。

## 触发条件

雅琳收到洋葱采集的卷宗后，判断需要事实校验时：

1. **强制校验**：数据将被用于正式报告/决策 → 100% 校验
2. **抽样校验**：数据用于初步参考 → 抽样 30%
3. **不校验**：纯主观描述类数据 → 跳过

## 调度流程

```
洋葱采集 → 产出卷宗
    ↓
雅琳判断是否需要校验
    ↓
Spawn 审计员（auditor），传入：
  - 洋葱卷宗（JSON）
  - 原文/URL
  - 提取目标说明
    ↓
审计员执行 anti-hallucination probe
    ↓
产出验证报告 → 回传雅琳
    ↓
雅琳 review 评级 → 决定下一步
```

## 调度指令模板

```
审计员，以下是洋葱采集的卷宗和原文。

任务：使用 anti-hallucination probe 逐条校验以下字段的数据真实性。

【洋葱卷宗】
{{peeler_output_json}}

【原文】
{{source_text_or_url}}

【字段定义】
{{field_definitions}}

输出要求：
1. 执行 probe 校验，输出结构化 JSON
2. 生成可信度评级报告
3. 将报告写入 reports/audit_{timestamp}.json
4. 最后一条消息只写评级概要 + 文件路径
```

## 可信度评级标准

| 评级 | 条件 | 处理方式 |
|------|------|----------|
| ✅ **trusted** | 所有非 null 字段 confidence ≥ 0.9，且 source 明确 | 直接进下游 |
| ⚠️ **flagged** | 任意字段 0.6 ≤ confidence < 0.9 或 ambiguous | 标注需 review 的字段列表 |
| ❌ **rejected** | 任意字段 confidence < 0.6 或 null 占比 > 50% | 标注原因，回洋葱重采 |

## 红线

- 🚫 审计员和洋葱互不读取对方的 output
- 🚫 审计员不写商业分析、不写建议
- 🚫 不美化 null 值
- ✅ 每条非 null 数据必须有 source_url + source_anchor

## 超时

- 3 分钟无产出 → 中断，输出部分结果
- 原文过长（>50KB）→ 先摘要再校验
