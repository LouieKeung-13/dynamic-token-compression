# 🧠 Dynamic Token Compression — 动态 Token 压缩策略验证

[![License: Internal](https://img.shields.io/badge/License-Internal-red.svg)](LICENSE)

<p align="center">
  <a href="README.md">
    🇺🇸 English Version
  </a>
</p>

> **项目：** 验证 Parallel Search + Tavily 双源上的动态 Token 压缩策略  
> **作者：** LouieKeung  
> **日期：** 2026-07-08  
> **版本：** V1.0  

---

## 📌 概述

Dynamic Token Compression 在 40 个 Amazon 研究关键词上，使用两个搜索源（Parallel Search 和 Tavily）验证了 4 种压缩策略的效果。目标是为 Amazon 产品调研、竞品分析和社媒趋势追踪提供最优的 token 压缩方案。

**核心成果：Structured 策略 + Parallel Search 实现 15.8:1 压缩比，节省约 95% token。**

---

## ⚡ 关键数据

| 指标 | 数值 |
|------|------|
| 测试关键词 | 40 个 |
| 分析记录 | 78 条（39 对 × 2 源） |
| 最佳压缩比 | 15.8:1（Structured + PS） |
| Token 节省 | ~95% |
| 统计显著性 | p < 0.001（Structured vs Hybrid） |
| 交叉验证 MAE | 2.38（Hybrid）、3.29（Summarization）、4.42（Structured） |

---

## 📂 目录结构

```
reports/dynamic-token-compression/
├── README.md                          # 英文版（默认展示）
├── README_zh-CN.md                    # 中文版
├── final-report.md                    # 最终项目报告
├── ps-vs-tavily-report.md             # PS vs Tavily 初步报告
├── workflow-guide.md                  # 工作流和应用指南
├── data/
│   ├── keywords_master_list.md        # 40 关键词主列表
│   ├── round_ps_r001.md ~ round_ps_r040.md  # 40 个 Parallel Search 结果
│   ├── round_tavily_r001.md ~ round_tavily_r040.md  # 40 个 Tavily 结果
│   ├── all_rounds_merged.json         # 所有轮次合并数据
│   ├── ps_vs_tavily_comparison.json   # PS vs Tavily 配对对比
│   ├── statistical_results.json       # 统计测试结果
│   ├── visualizations.png             # 数据可视化图表
│   ├── visualization_data.json        # 可视化原始数据
│   ├── all_strategies_analysis.json   # 4 种策略参数分析
│   ├── advanced_statistical_analysis.json  # 高级统计（Bonferroni、回归、ANOVA）
│   ├── holm_correction.json           # Holm-Bonferroni 校正
│   ├── effect_sizes.json              # 效应量报告
│   ├── sensitivity_analysis.json      # 敏感性分析
│   ├── cross_validation.json          # 5 折 + 10 折交叉验证
│   ├── information_retention_analysis.json  # 信息保留分析
│   ├── test_results.json              # 测试套件结果
│   └── test_suite.py                  # 自动化测试脚本
├── *.py                               # 分析脚本
└── *.json                             # 数据文件
```

---

## 🔑 核心发现

### 1. 压缩策略对比

| 策略 | PS 平均 | Tavily 平均 | Cohen's d | 显著性 |
|------|---------|-------------|-----------|--------|
| **Structured** | **15.8:1** | 15.0:1 | 0.123 | ns |
| **Summarization** | 14.4:1 | 13.5:1 | 0.158 | ns |
| **Hybrid** | 11.2:1 | 11.1:1 | 1.841 | *** |
| **Truncation** | 3.3:1 | 3.3:1 | — | 固定 |

**Structured 是最佳策略** — 最高压缩比且稳定性可接受。

### 2. PS vs Tavily

- **压缩比：** 无统计学差异 (p > 0.05)
- **响应时间：** PS **快 50%**（3,075ms vs 4,616ms, p < 0.001）
- **数据量：** PS 返回 **少 40% 数据**但信息密度更高
- **成本：** PS 免费，Tavily 付费

### 3. 决策规则

| 场景 | 推荐策略 | 预期比率 |
|------|---------|---------|
| 大数据 (>15K 字符) | Structured | ~16.5:1 |
| 小数据 (<5K 字符) | Summarization | ~4.2:1 |
| 需要稳定性 | Hybrid | ~11.2:1 |
| 保留原始片段 | Truncation | 3.3:1 |
| 缓存数据 (<2s 响应) | 重新抓取 | — |

---

## 🛠️ 使用方法

### 基本工作流

```
用户请求 → 提取关键词 → Parallel Search → 原始数据
                                       → 压缩 (Structured)
                                       → 压缩数据 → AI 上下文
```

### 分步操作

1. **定义关键词** — 根据研究目标提取 1-3 个搜索关键词
2. **执行搜索** — 使用 `web_search` 工具，`count=10`
3. **应用压缩** — 使用 Structured 策略（表格化、去冗余）
4. **放入上下文** — 将压缩数据插入 AI 助手上下文
5. **输出分析** — 生成研究报告、产品推荐、竞品分析

### 应用场景

| 场景 | 策略 | Token 节省 |
|------|------|-----------|
| Amazon 产品调研 | Structured | ~95% |
| 竞品 Review 分析 | Summarization | ~93% |
| 社媒趋势追踪 | Hybrid | ~91% |
| 快速市场调研 | Truncation | ~70% |

---

## 🧪 测试

### 运行测试

```bash
cd reports/dynamic-token-compression/data
python test_suite.py
```

### 测试覆盖

- ✅ 文件存在性（80 个轮次文件 + 4 份报告）
- ✅ 数据完整性（78 条记录、必填字段、压缩比）
- ✅ 压缩比验证（正值、一致性、策略排序）
- ✅ 主列表一致性（40 个关键词齐全）
- ✅ 统计分析完整性（结果、交叉验证、敏感性）

**当前结果：22/22 测试通过**

---

## 📐 方法论

### 统计方法

- **配对 t检验**（双尾）— 策略和来源对比
- **Cohen's d** — 效应量估计
- **Bonferroni + Holm-Bonferroni** — 多重比较校正
- **单因素 ANOVA** — 含 post-hoc Tukey 检验
- **5 折 + 10 折交叉验证** — 泛化评估
- **敏感性分析** — 剔除顶部/底部 5%
- **简单线性回归** — 因子分析

### 显著性等级

- `***` p < 0.001（高度显著）
- `**` p < 0.01（显著）
- `*` p < 0.05（边缘显著）
- `ns` p ≥ 0.05（不显著）

---

## 📊 局限性

1. **样本偏差：** 40 个关键词仅覆盖 3C + 智能家居品类
2. **时间偏差：** 所有数据采集于 2026-07-07 至 2026-07-08
3. **估算方法：** 字符/token 为近似值，非精确 tokenizer 测量
4. **样本量：** 主要分析基于 28 对观测值
5. **固定参数：** max_results=10, search_depth=basic
6. **简化压缩：** 策略为简化实现，非生产级算法

---

## 🔬 复现指南

### 环境配置

| 项目 | 数值 |
|------|------|
| 模型 | Agnes 2.0 Flash (agnes-ai/agnes-2.0-flash) |
| 搜索工具 | `web_search`（PS）、`tavily_search`（Tavily） |
| 搜索参数 | max_results=10, search_depth=basic |
| 存储格式 | Markdown 文件，UTF-8 编码 |
| 统计工具 | Python 3.x，配对 t 检验 |
| 可视化 | Matplotlib 3.x |

### 复现步骤

1. 从 `keywords_master_list.md` 获取 40 个关键词
2. 对每个关键词执行 PS 和 Tavily 搜索
3. 记录搜索结果并估算原始数据量
4. 应用 4 种压缩策略并记录压缩后大小
5. 计算压缩比并保存为 JSON
6. 执行配对 t 检验验证统计显著性
7. 生成可视化图表

---

## 🔗 相关项目

### Preload & Cache — 静态文档复用

Dynamic Token Compression 与 Preload & Cache 共同构成 AI 辅助研究的完整上下文管理策略：

| 维度 | Dynamic Token Compression | Preload & Cache |
|------|--------------------------|-----------------|
| **数据类型** | 实时动态搜索结果 | 静态长文档 |
| **使用场景** | 对新鲜数据的单次查询 | 对同一份报告的反复查询 |
| **核心技术** | 结构化压缩 + 比率优化 | 上下文缓存 + 注入 |
| **最佳用途** | 对抓取数据的单次查询 | 对一份文档 5+ 次查询 |
| **参考** | 本文档 | [../preload-and-cache/](../preload-and-cache/) |

**两者共同构成完整管线：**

```
实时数据 → Dynamic Token Compression → 压缩结果
                                            ↓
                                  若反复使用 → Preload & Cache
```

详见 [Preload & Cache README](../preload-and-cache/README_zh-CN.md)，了解上下文缓存模式、基线命中率和 A/B 测试方法。

---

## 📄 许可证

本项目仅供内部研究和实际应用目的使用。

---

*Compiled by LouieKeung · 2026 · Dynamic Token Compression Project*

For more detailed information, please send an email to: markdlouis1995@gmail.com
