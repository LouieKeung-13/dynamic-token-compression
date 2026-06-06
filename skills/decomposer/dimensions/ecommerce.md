# Ecommerce Dimension Package — 跨境电商扩展包

**适用场景：** Amazon/Shopify/独立站等平台跨境电商分析。
**叠加于：** base.md（基础包必选）。

## 字段列表

| 维度 | 字段名 | 描述 | 搜索关键词模板 | 类型 |
|------|--------|------|----------------|------|
| 平台费率 | platform_fees | Amazon/Shopify/eBay 费率结构 | `"{platform} seller fees 2025"`, `"{platform} commission rate"`, `"amazon referral fee {category}"` | numeric |
| FBA 费用 | fba_costs | FBA 仓储费、配送费、退货处理费 | `"amazon FBA fee calculator {year}"`, `"amazon FBA rates by size tier"` | numeric |
| 头程物流 | freight_cost | 海运/空运头程运费、清关费用 | `"{category} shipping cost China to {country}"`, `"freight rate {origin} to {dest}"` | numeric |
| 关税/VAT | tariff_vat | 进口关税税率、增值税率 | `"{country} tariff rate {HS code}"`, `"{country} VAT rate {category}"` | numeric |
| 退货率 | return_rate | 品类行业平均退货率、退货成本 | `"{category} return rate {country} average"`, `"amazon {category} return rate"` | numeric |
| 广告成本 | advertising_cost | 平台广告 CPC/CPA、广告占比 | `"{platform} {category} CPC average"`, `"amazon ad spend % of sales benchmark"` | numeric |
| 支付处理费 | payment_processing | 支付方式手续费（支付宝/PayPal/信用卡） | `"{payment method} transaction fee {country}"`, `"credit card processing fee {country}"` | numeric |
| 合规认证 | compliance_certification | 产品认证要求（CE/FCC/CPC） | `"{category} certification required {country}"`, `"CE marking {category}"` | qualitative |
| 品牌注册 | brand_registry | 品牌备案要求及权益 | `"{platform} brand registry benefits"`, `"amazon brand registry requirements"` | qualitative |
| 定价策略 | pricing_strategy | RRP/MSRP 策略、价格区间 | `"{category} price range {country} amazon"`, `"msrp vs actual price {category}"` | numeric |
| 品类趋势 | category_trends | 品类增长趋势、季节性 | `"{category} sales trend {country} 2025"`, `"seasonal demand {category}"` | qualitative |
| 评价壁垒 | review_barriers | 评论数量门槛、星级要求 | `"{category} average review count amazon"`, `"amazon {category} review threshold"` | numeric |

## 字段定义（JSON）

```json
[
  {
    "name": "platform_fees",
    "dimension": "平台费率",
    "description": "Amazon/Shopify/eBay 等平台卖家费用结构",
    "search_keywords": ["{platform} seller fees 2025", "{platform} commission rate", "amazon referral fee {category}"],
    "type": "numeric"
  },
  {
    "name": "fba_costs",
    "dimension": "FBA 费用",
    "description": "FBA 仓储费、配送费、退货处理费",
    "search_keywords": ["amazon FBA fee calculator {year}", "amazon FBA rates by size tier"],
    "type": "numeric"
  },
  {
    "name": "freight_cost",
    "dimension": "头程物流",
    "description": "海运/空运头程运费及清关费用",
    "search_keywords": ["{category} shipping cost China to {country}", "freight rate {origin} to {dest}"],
    "type": "numeric"
  },
  {
    "name": "tariff_vat",
    "dimension": "关税/VAT",
    "description": "进口关税税率及增值税率",
    "search_keywords": ["{country} tariff rate {HS code}", "{country} VAT rate {category}"],
    "type": "numeric"
  },
  {
    "name": "return_rate",
    "dimension": "退货率",
    "description": "品类行业平均退货率及退货成本",
    "search_keywords": ["{category} return rate {country} average", "amazon {category} return rate"],
    "type": "numeric"
  },
  {
    "name": "advertising_cost",
    "dimension": "广告成本",
    "description": "平台广告 CPC/CPA 及广告支出占比",
    "search_keywords": ["{platform} {category} CPC average", "amazon ad spend % of sales benchmark"],
    "type": "numeric"
  },
  {
    "name": "payment_processing",
    "dimension": "支付处理费",
    "description": "支付方式手续费（支付宝/PayPal/信用卡）",
    "search_keywords": ["{payment method} transaction fee {country}", "credit card processing fee {country}"],
    "type": "numeric"
  },
  {
    "name": "compliance_certification",
    "dimension": "合规认证",
    "description": "产品认证要求（CE/FCC/CPC 等）",
    "search_keywords": ["{category} certification required {country}", "CE marking {category}"],
    "type": "qualitative"
  },
  {
    "name": "brand_registry",
    "dimension": "品牌注册",
    "description": "平台品牌备案要求及权益",
    "search_keywords": ["{platform} brand registry benefits", "amazon brand registry requirements"],
    "type": "qualitative"
  },
  {
    "name": "pricing_strategy",
    "dimension": "定价策略",
    "description": "RRP/MSRP 策略及价格区间",
    "search_keywords": ["{category} price range {country} amazon", "msrp vs actual price {category}"],
    "type": "numeric"
  },
  {
    "name": "category_trends",
    "dimension": "品类趋势",
    "description": "品类增长趋势及季节性波动",
    "search_keywords": ["{category} sales trend {country} 2025", "seasonal demand {category}"],
    "type": "qualitative"
  },
  {
    "name": "review_barriers",
    "dimension": "评价壁垒",
    "description": "评论数量门槛及星级要求",
    "search_keywords": ["{category} average review count amazon", "amazon {category} review threshold"],
    "type": "numeric"
  }
]
```

## 使用规则

- 使用时按 `{platform}` 替换为 amazon/shopify，`{country}` 替换为英国/美国等，`{category}` 替换为具体品类
- `{HS code}` 替换为海关编码（如有）
- 与 base.md 合并时，去重字段（如 base 已有 market_size，ecommerce 不做重复）
- ecommerce 独有字段 12 个，加上 base 12 个 = **共 24 个字段**
