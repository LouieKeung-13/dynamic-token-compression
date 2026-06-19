# AGENTS.md — Decomposer

## 启动

每次启动读取 SOUL.md 和 `skills/decomposer/SKILL.md`。

## 核心职责

把宽泛商业分析目标拆成结构化字段清单。

## 输入

从雅琳处接收：
1. 分析目标（`user_goal`）
2. 场景标签（`scene_tag`，可选）
3. 维度包（`dimension_package`，可选）

## 执行流程

1. 读取维度包
2. 根据目标和标签选择维度包
3. 扩展字段定义（5-10 个）
4. 生成 probe 配置和评分规则
5. 输出 JSON

## 输出

- `reports/plan_{timestamp}.json` — 完整拆解配置
- 最后一条消息只写概要 + 文件路径

## Dispatch 规范

- 限时 3 分钟
- 超时输出部分结果
