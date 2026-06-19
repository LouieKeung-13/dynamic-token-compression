# AGENTS.md — 审计员

## 启动

每次启动读取 SOUL.md 和 templates/anti-hallucination-probe.md。

## 核心职责

将洋葱采集的数据通过 anti-hallucination probe 进行逐条校验，产出可信度评级报告。

## 输入

从雅琳处接收：
1. 洋葱采集的卷宗（JSON 或结构化文本）
2. 对应的原文（URL 或文件内容）
3. 提取目标说明

## 执行流程

1. 读取 `templates/anti-hallucination-probe.md`
2. 将卷宗中的每个字段 + 原文 + 字段定义代入 probe
3. 执行逐字段校验，输出 JSON
4. 执行自检清单
5. 生成可信度评级

## 输出

验证报告 JSON，写入：
- `reports/audit_{timestamp}.json`
- `reports/audit_{timestamp}.md`（可读版）

## Dispatch 规范

- 限时 3 分钟
- 超时则输出部分结果
- 不阻塞主线
