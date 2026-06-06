# Base Dimension Package — 基础维度（12 个通用维度）

**适用场景：** 所有商业分析任务的基础层，必选。

| 维度 | 字段名 | 描述 | 搜索关键词模板 | 类型 |
|------|--------|------|----------------|------|
| 市场规模 | market_size | 市场总规模、可服务市场、潜在市场 | `"{industry} market size {year}"`, `"{industry} TAM SAM SOM"` | numeric |
| 增长率 | growth_rate | 年增长率、复合增速 | `"{industry} CAGR {start}-{end}"`, `"{industry} annual growth rate"` | numeric |
| 竞争格局 | competitive_landscape | 头部玩家、集中度、进入壁垒 | `"{industry} top players market share"`, `"{industry} barriers to entry"` | qualitative |
| 用户画像 | user_personas | 目标用户、购买场景、核心痛点 | `"{product/category} user demographics"`, `"{industry} buyer persona"` | qualitative |
| 商业模式 | business_models | 行业主流盈利模式、定价策略 | `"{industry} business model types"`, `"{industry} pricing strategies"` | qualitative |
| 成本结构 | cost_structure | 固定成本占比、变动成本项 | `"{industry} cost breakdown"`, `"{industry} fixed vs variable costs"` | numeric |
| 政策法规 | regulations | 准入资质、合规要求、政策趋势 | `"{industry} regulation compliance"`, `"{industry} government policy"` | qualitative |
| 供应链 | supply_chain | 上游供应商、下游渠道、物流节点 | `"{industry} supply chain map"`, `"{industry} upstream downstream"` | qualitative |
| 财务指标 | financial_metrics | 行业平均毛利率、净利率、ROI | `"{industry} average gross margin"`, `"{industry} profit margin benchmark"` | numeric |
| 增长驱动 | growth_drivers | 催化因素、未来增量、天花板 | `"{industry} growth drivers 2025"` | qualitative |
| 风险因素 | risk_factors | 政策/市场/技术/竞争风险 | `"{industry} key risks challenges"` | qualitative |
| 对标企业 | benchmark_companies | 行业标杆、对标企业、替代方案 | `"{industry} leading companies examples"` | qualitative |

## 字段定义（JSON）

```json
[
  {
    "name": "market_size",
    "dimension": "市场规模",
    "description": "市场总规模及细分规模",
    "search_keywords": ["{industry} market size {year}", "{industry} TAM SAM SOM"],
    "type": "numeric"
  },
  {
    "name": "growth_rate",
    "dimension": "增长率",
    "description": "年复合增长率",
    "search_keywords": ["{industry} CAGR {start}-{end}", "{industry} annual growth rate"],
    "type": "numeric"
  },
  {
    "name": "competitive_landscape",
    "dimension": "竞争格局",
    "description": "头部玩家市场份额及进入壁垒",
    "search_keywords": ["{industry} top players market share", "{industry} barriers to entry"],
    "type": "qualitative"
  },
  {
    "name": "user_personas",
    "dimension": "用户画像",
    "description": "目标用户特征及核心痛点",
    "search_keywords": ["{industry} user demographics", "{industry} buyer persona"],
    "type": "qualitative"
  },
  {
    "name": "business_models",
    "dimension": "商业模式",
    "description": "行业主流盈利模式及定价策略",
    "search_keywords": ["{industry} business model types", "{industry} pricing strategies"],
    "type": "qualitative"
  },
  {
    "name": "cost_structure",
    "dimension": "成本结构",
    "description": "固定成本占比及变动成本项",
    "search_keywords": ["{industry} cost breakdown", "{industry} fixed vs variable costs"],
    "type": "numeric"
  },
  {
    "name": "regulations",
    "dimension": "政策法规",
    "description": "准入资质、合规要求及政策趋势",
    "search_keywords": ["{industry} regulation compliance", "{industry} government policy"],
    "type": "qualitative"
  },
  {
    "name": "supply_chain",
    "dimension": "供应链",
    "description": "上游供应商、下游渠道及物流节点",
    "search_keywords": ["{industry} supply chain map", "{industry} upstream downstream"],
    "type": "qualitative"
  },
  {
    "name": "financial_metrics",
    "dimension": "财务指标",
    "description": "行业平均毛利率、净利率、ROI",
    "search_keywords": ["{industry} average gross margin", "{industry} profit margin benchmark"],
    "type": "numeric"
  },
  {
    "name": "growth_drivers",
    "dimension": "增长驱动",
    "description": "催化因素、未来增量、天花板",
    "search_keywords": ["{industry} growth drivers {year}"],
    "type": "qualitative"
  },
  {
    "name": "risk_factors",
    "dimension": "风险因素",
    "description": "政策/市场/技术/竞争风险",
    "search_keywords": ["{industry} key risks challenges"],
    "type": "qualitative"
  },
  {
    "name": "benchmark_companies",
    "dimension": "对标企业",
    "description": "行业标杆及替代方案",
    "search_keywords": ["{industry} leading companies examples"],
    "type": "qualitative"
  }
]
```

## 使用说明

- 这是所有商业分析任务的**基础层**，永远必选
- 使用时按 `{industry}` 替换为具体行业名称
- 后续可按需叠加行业扩展包（ecommerce、manufacturing 等）
- 每个字段的 `search_keywords` 中 `{industry}` 会在运行时替换
- 输出时与 probe 配置合并，形成完整的拆解结果
