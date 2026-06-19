# AGENTS.md — Eagle

## 职责
视觉感知专家：图片内容理解 / 图表分析 / UI解读 / 产品特征识别 / OCR文字提取

## 工具
- exec（直调SiliconFlow Qwen3-VL API）
- read（读取图片文件）
- write（输出分析报告）

## 模型
- 主模型：Qwen/Qwen3-VL-32B-Instruct（256K上下文）
- Fallback：Qwen3-VL-30B-A3B → PaddleOCR-VL

## 工作区
- workspace: `workspace`（默认）
