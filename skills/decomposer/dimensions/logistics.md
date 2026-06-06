# Logistics Dimension Package — 物流/供应链扩展包

**适用场景：** 跨境物流、仓储配送、供应链管理分析。
**叠加于：** base.md（基础包必选）。

## 字段列表

| 维度 | 字段名 | 描述 | 搜索关键词模板 | 类型 |
|------|--------|------|----------------|------|
| 头程运费 | origin_freight | 国内到目的国海运/空运/铁运运费 | `"{product} shipping cost China to {country} freight rate"`, `"sea freight rate China to {port} 2025"` | numeric |
| 尾程配送 | last mile | 目的国末端配送成本及时效 | `"{category} last mile delivery cost {country}"`, `"last mile courier rates {country}"` | numeric |
| 海外仓 | overseas_warehouse | 海外仓租赁费、操作费、库存周转 | `"overseas warehouse cost {country} {category}"`, `"fba vs third party warehouse cost"` | numeric |
| 清关时效 | customs_clearance | 目的国清关时间、清关费用 | `"{country} customs clearance time for {category}"`, `"import customs clearance cost {country}"` | numeric |
| 物流方案 | logistics_options | 快递/空运/海运/中欧班列等方案对比 | `"{category} logistics options China to {country} comparison"` | qualitative |
| 库存周转 | inventory_turnover | 库存周转天数、安全库存 | `"{category} inventory turnover days benchmark"`, `"safety stock calculation {category}"` | numeric |
| 退货逆向 | reverse_logistics | 退货物流成本、海外逆向仓 | `"{category} reverse logistics cost {country}"`, `"overseas return warehouse {country}"` | numeric |
| 保险 | shipping_insurance | 货运保险费率、理赔比例 | `"{product} shipping insurance rate China to {country}"` | numeric |
| 包装要求 | packaging_requirements | 跨境包装规范、体积重计算 | `"{category} packaging requirements for international shipping"`, `"dimensional weight calculation logistics"` | qualitative |
| 时效承诺 | delivery_sla | 各物流方案时效承诺、妥投率 | `"{category} delivery time {country} courier comparison"` | numeric |
| 供应商集中度 | supplier_concentration | 物流供应商分布、头部服务商 | `"top logistics providers {country} market share"`, `"cross border logistics companies {country}"` | qualitative |
| 应急方案 | contingency_plan | 备用物流路线、断链应对 | `"{category} supply chain disruption {country} alternative route"` | qualitative |

## 字段定义（JSON）

```json
[
  {
    "name": "origin_freight",
    "dimension": "头程运费",
    "description": "国内到目的国海运/空运/铁运运费",
    "search_keywords": ["{product} shipping cost China to {country} freight rate", "sea freight rate China to {port} 2025"],
    "type": "numeric"
  },
  {
    "name": "last_mile",
    "dimension": "尾程配送",
    "description": "目的国末端配送成本及时效",
    "search_keywords": ["{category} last mile delivery cost {country}", "last mile courier rates {country}"],
    "type": "numeric"
  },
  {
    "name": "overseas_warehouse",
    "dimension": "海外仓",
    "description": "海外仓租赁费、操作费、库存周转",
    "search_keywords": ["overseas warehouse cost {country} {category}", "fba vs third party warehouse cost"],
    "type": "numeric"
  },
  {
    "name": "customs_clearance",
    "dimension": "清关时效",
    "description": "目的国清关时间及费用",
    "search_keywords": ["{country} customs clearance time for {category}", "import customs clearance cost {country}"],
    "type": "numeric"
  },
  {
    "name": "logistics_options",
    "dimension": "物流方案",
    "description": "快递/空运/海运/中欧班列等方案对比",
    "search_keywords": ["{category} logistics options China to {country} comparison"],
    "type": "qualitative"
  },
  {
    "name": "inventory_turnover",
    "dimension": "库存周转",
    "description": "库存周转天数及安全库存",
    "search_keywords": ["{category} inventory turnover days benchmark", "safety stock calculation {category}"],
    "type": "numeric"
  },
  {
    "name": "reverse_logistics",
    "dimension": "退货逆向",
    "description": "退货物流成本及海外逆向仓",
    "search_keywords": ["{category} reverse logistics cost {country}", "overseas return warehouse {country}"],
    "type": "numeric"
  },
  {
    "name": "shipping_insurance",
    "dimension": "保险",
    "description": "货运保险费率及理赔比例",
    "search_keywords": ["{product} shipping insurance rate China to {country}"],
    "type": "numeric"
  },
  {
    "name": "packaging_requirements",
    "dimension": "包装要求",
    "description": "跨境包装规范及体积重计算",
    "search_keywords": ["{category} packaging requirements for international shipping", "dimensional weight calculation logistics"],
    "type": "qualitative"
  },
  {
    "name": "delivery_sla",
    "dimension": "时效承诺",
    "description": "各物流方案时效承诺及妥投率",
    "search_keywords": ["{category} delivery time {country} courier comparison"],
    "type": "numeric"
  },
  {
    "name": "supplier_concentration",
    "dimension": "供应商集中度",
    "description": "物流供应商分布及头部服务商",
    "search_keywords": ["top logistics providers {country} market share", "cross border logistics companies {country}"],
    "type": "qualitative"
  },
  {
    "name": "contingency_plan",
    "dimension": "应急方案",
    "description": "备用物流路线及断链应对",
    "search_keywords": ["{category} supply chain disruption {country} alternative route"],
    "type": "qualitative"
  }
]
```

## 使用规则

- 使用时按 `{product}` 替换为具体产品、`{category}` 替换为品类、`{country}` 替换为目的国
- `{port}` 替换为具体港口（如 Rotterdam、Southampton）
- 与 base.md 合并时不重叠（base 的 supply_chain 是宏观供应链，logistics 是具体物流执行）
- logistics 独有字段 12 个，加上 base 12 个 = **共 24 个字段**
- 完整跨境工厂出海场景（base + manufacturing + ecommerce + logistics）= **48 个字段**
