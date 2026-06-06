# Finance Dimension Package — 金融投资扩展包

**适用场景：** 一级市场（PE/VC）、二级市场（股票）、并购分析、IPO 尽调。
**叠加于：** base.md（基础包必选）。

## 字段列表

| 维度 | 字段名 | 描述 | 搜索关键词模板 | 类型 |
|------|--------|------|----------------|------|
| 估值倍数 | valuation_multiples | P/E、P/S、EV/EBITDA | `"{sector/company} P/E ratio 2025"`, `"{sector} EV/EBITDA multiple benchmark"` | numeric |
| 营收增速 | revenue_growth | 营收增长率、增速趋势 | `"{company} revenue growth rate {year}"`, `"{sector} revenue CAGR"` | numeric |
| 毛利率 | gross_margin | 毛利率、毛利率趋势 | `"{company} gross margin {year}"`, `"{sector} average gross margin benchmark"` | numeric |
| 净利率 | net_margin | 净利率、ROE、ROA | `"{company} net profit margin {year}"`, `"{sector} ROE benchmark"` | numeric |
| 融资历史 | funding_history | 融资轮次、金额、投资方、估值 | `"{company} funding rounds history investors valuation"` | qualitative |
| 资产负债率 | debt_ratio | 资产负债率、利息覆盖倍数 | `"{company} debt to equity ratio"`, `"{company} interest coverage ratio"` | numeric |
| 现金流 | cash_flow | 经营性现金流、自由现金流 | `"{company} free cash flow {year}"`, `"{sector} cash flow benchmark"` | numeric |
| 市销率 | ps_ratio | P/S 比率（适用于未盈利公司） | `"{company} price to sales ratio"`, `"{sector} P/S multiple {year}"` | numeric |
| 员工规模 | employee_count | 员工总数、人均产出 | `"{company} number of employees"`, `"{sector} employees per revenue"` | numeric |
| 客户集中度 | customer_concentration | 大客户占比、客户流失率 | `"{company} top customer revenue concentration"`, `"{sector} customer churn rate"` | numeric |
| 同业对标 | peer_comparison | 同业估值区间、对标企业 | `"{sector} peer valuation comparison"`, `"{company} vs {competitor} valuation"` | qualitative |
| 退出路径 | exit_paths | IPO/并购/回购退出可行性 | `"{sector} IPO vs M&A exit comparison"`, `"{sector} exit strategy trends"` | qualitative |

## 字段定义（JSON）

```json
[
  {
    "name": "valuation_multiples",
    "dimension": "估值倍数",
    "description": "P/E、P/S、EV/EBITDA 等估值指标",
    "search_keywords": ["{sector/company} P/E ratio 2025", "{sector} EV/EBITDA multiple benchmark"],
    "type": "numeric"
  },
  {
    "name": "revenue_growth",
    "dimension": "营收增速",
    "description": "营收增长率及增速趋势",
    "search_keywords": ["{company} revenue growth rate {year}", "{sector} revenue CAGR"],
    "type": "numeric"
  },
  {
    "name": "gross_margin",
    "dimension": "毛利率",
    "description": "毛利率及趋势",
    "search_keywords": ["{company} gross margin {year}", "{sector} average gross margin benchmark"],
    "type": "numeric"
  },
  {
    "name": "net_margin",
    "dimension": "净利率",
    "description": "净利率、ROE、ROA",
    "search_keywords": ["{company} net profit margin {year}", "{sector} ROE benchmark"],
    "type": "numeric"
  },
  {
    "name": "funding_history",
    "dimension": "融资历史",
    "description": "融资轮次、金额、投资方、估值",
    "search_keywords": ["{company} funding rounds history investors valuation"],
    "type": "qualitative"
  },
  {
    "name": "debt_ratio",
    "dimension": "资产负债率",
    "description": "资产负债率及利息覆盖倍数",
    "search_keywords": ["{company} debt to equity ratio", "{company} interest coverage ratio"],
    "type": "numeric"
  },
  {
    "name": "cash_flow",
    "dimension": "现金流",
    "description": "经营性现金流、自由现金流",
    "search_keywords": ["{company} free cash flow {year}", "{sector} cash flow benchmark"],
    "type": "numeric"
  },
  {
    "name": "ps_ratio",
    "dimension": "市销率",
    "description": "P/S 比率（适用于未盈利公司）",
    "search_keywords": ["{company} price to sales ratio", "{sector} P/S multiple {year}"],
    "type": "numeric"
  },
  {
    "name": "employee_count",
    "dimension": "员工规模",
    "description": "员工总数及人均产出",
    "search_keywords": ["{company} number of employees", "{sector} employees per revenue"],
    "type": "numeric"
  },
  {
    "name": "customer_concentration",
    "dimension": "客户集中度",
    "description": "大客户占比及客户流失率",
    "search_keywords": ["{company} top customer revenue concentration", "{sector} customer churn rate"],
    "type": "numeric"
  },
  {
    "name": "peer_comparison",
    "dimension": "同业对标",
    "description": "同业估值区间及对标企业",
    "search_keywords": ["{sector} peer valuation comparison", "{company} vs {competitor} valuation"],
    "type": "qualitative"
  },
  {
    "name": "exit_paths",
    "dimension": "退出路径",
    "description": "IPO/并购/回购退出可行性",
    "search_keywords": ["{sector} IPO vs M&A exit comparison", "{sector} exit strategy trends"],
    "type": "qualitative"
  }
]
```

## 使用规则

- 使用时按 `{company}` 替换为具体公司名，`{sector}` 替换为行业（如"pet supplies"、"SaaS"）
- `{year}` 替换为年份（如"2025"、"FY24"）
- 与 base.md 合并时去重字段（如 base 已有 financial_metrics，finance 包细化为 gross_margin/net_margin 等更具体的字段）
- finance 独有字段 12 个，加上 base 12 个 = **共 24 个字段**
- 适用于 PE/VC 尽调、二级市场选股、IPO 分析、并购估值等场景
