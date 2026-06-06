# Manufacturing Dimension Package — 制造业扩展包

**适用场景：** 工厂/制造业/供应链分析，含国内生产 + 海外销售场景。
**叠加于：** base.md（基础包必选）。

## 字段列表

| 维度 | 字段名 | 描述 | 搜索关键词模板 | 类型 |
|------|--------|------|----------------|------|
| 产能 | production_capacity | 月产能、年产能、产能利用率 | `"{industry} production capacity {country}"`, `"{company} factory output"` | numeric |
| 单位成本 | unit_cost | 单品制造成本、BOM 成本 | `"{product} manufacturing cost per unit"`, `"bom cost breakdown {product}"` | numeric |
| 原材料 | raw_materials | 核心原材料、供应商集中度 | `"{product} raw material suppliers"`, `"key raw materials for {product}"` | qualitative |
| 良率 | yield_rate | 良品率、返工率、损耗率 | `"{industry} yield rate average"`, `"{industry} defect rate benchmark"` | numeric |
| 工艺壁垒 | process_barriers | 核心技术工艺、专利壁垒 | `"{industry} manufacturing process technology"`, `"{industry} patent landscape"` | qualitative |
| 设备投资 | capex | 生产线投资、设备折旧 | `"{industry} factory setup cost"`, `"{industry} capex requirements"` | numeric |
| 人工成本 | labor_cost | 单位人工成本、人均产值 | `"{industry} labor cost per unit"`, `"{country} manufacturing wage rate"` | numeric |
| 环保合规 | environmental_compliance | 排污标准、环保认证 | `"{industry} environmental regulations"`, `"{industry} ISO 14001"` | qualitative |
| 出口资质 | export_qualification | 出口资质、外贸备案 | `"{industry} export license requirements {country}"` | qualitative |
| ODM/OEM | odm_oem | 代工模式、ODM 溢价 | `"{product} ODM OEM pricing difference"`, `"odm vs oem margins {industry}"` | qualitative |
| 交期 | lead_time | 生产周期、订单交付周期 | `"{industry} production lead time"`, `"{product} order fulfillment time"` | numeric |
| 最小起订量 | moq | 工厂最小起订量要求 | `"{product} minimum order quantity factory"` | numeric |

## 字段定义（JSON）

```json
[
  {
    "name": "production_capacity",
    "dimension": "产能",
    "description": "月/年产能及产能利用率",
    "search_keywords": ["{industry} production capacity {country}", "{company} factory output"],
    "type": "numeric"
  },
  {
    "name": "unit_cost",
    "dimension": "单位成本",
    "description": "单品制造成本及 BOM 成本结构",
    "search_keywords": ["{product} manufacturing cost per unit", "bom cost breakdown {product}"],
    "type": "numeric"
  },
  {
    "name": "raw_materials",
    "dimension": "原材料",
    "description": "核心原材料及供应商集中度",
    "search_keywords": ["{product} raw material suppliers", "key raw materials for {product}"],
    "type": "qualitative"
  },
  {
    "name": "yield_rate",
    "dimension": "良率",
    "description": "良品率、返工率、损耗率",
    "search_keywords": ["{industry} yield rate average", "{industry} defect rate benchmark"],
    "type": "numeric"
  },
  {
    "name": "process_barriers",
    "dimension": "工艺壁垒",
    "description": "核心技术工艺及专利壁垒",
    "search_keywords": ["{industry} manufacturing process technology", "{industry} patent landscape"],
    "type": "qualitative"
  },
  {
    "name": "capex",
    "dimension": "设备投资",
    "description": "生产线投资及设备折旧",
    "search_keywords": ["{industry} factory setup cost", "{industry} capex requirements"],
    "type": "numeric"
  },
  {
    "name": "labor_cost",
    "dimension": "人工成本",
    "description": "单位人工成本及人均产值",
    "search_keywords": ["{industry} labor cost per unit", "{country} manufacturing wage rate"],
    "type": "numeric"
  },
  {
    "name": "environmental_compliance",
    "dimension": "环保合规",
    "description": "排污标准及环保认证要求",
    "search_keywords": ["{industry} environmental regulations", "{industry} ISO 14001"],
    "type": "qualitative"
  },
  {
    "name": "export_qualification",
    "dimension": "出口资质",
    "description": "出口资质及外贸备案要求",
    "search_keywords": ["{industry} export license requirements {country}"],
    "type": "qualitative"
  },
  {
    "name": "odm_oem",
    "dimension": "ODM/OEM",
    "description": "代工模式及 ODM 溢价差异",
    "search_keywords": ["{product} ODM OEM pricing difference", "odm vs oem margins {industry}"],
    "type": "qualitative"
  },
  {
    "name": "lead_time",
    "dimension": "交期",
    "description": "生产周期及订单交付周期",
    "search_keywords": ["{industry} production lead time", "{product} order fulfillment time"],
    "type": "numeric"
  },
  {
    "name": "moq",
    "dimension": "最小起订量",
    "description": "工厂最小起订量要求",
    "search_keywords": ["{product} minimum order quantity factory"],
    "type": "numeric"
  }
]
```

## 使用规则

- 使用时按 `{industry}` 替换为具体行业（如"宠物用品"、"塑料制品"），`{product}` 替换为具体产品
- 与 base.md 合并时，去重字段（如 base 已有 cost_structure，manufacturing 不重复）
- manufacturing 独有字段 12 个，加上 base 12 个 = **共 24 个字段**
- 工厂出海场景建议叠加 ecommerce 包（24 + 12 = 36 个字段）
