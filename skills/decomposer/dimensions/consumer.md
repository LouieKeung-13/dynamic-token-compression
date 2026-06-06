# Consumer Dimension Package — 消费者/客群细分扩展包

**适用场景：** B2C 消费者分析、用户画像、市场调研、客群细分。
**叠加于：** base.md（基础包必选）。

## 字段列表

| 维度 | 字段名 | 描述 | 搜索关键词模板 | 类型 |
|------|--------|------|----------------|------|
| 人口统计 | demographics | 年龄、性别、收入、教育、城市分布 | `"{product/category} consumer demographics {country}"`, `"{category} buyer age gender distribution"` | qualitative |
| 消费力 | purchasing_power | 客单价、月支出占比、收入区间 | `"{product/category} average spending per capita {country}"`, `"{category} buyer income level"` | numeric |
| 购买动机 | purchase_motivation | 核心痛点、购买驱动因素 | `"{product/category} consumer survey key purchase drivers"`, `"{category} why people buy"` | qualitative |
| 购买频次 | purchase_frequency | 年购买次数、复购率 | `"{product/category} purchase frequency annual"`, `"{category} repurchase rate benchmark"` | numeric |
| 购买渠道 | purchase_channel | 线上/线下占比、平台偏好 | `"{product/category} purchase channel share {country}"`, `"{category} online vs offline sales split"` | numeric |
| 品牌认知 | brand_awareness | 品牌提及率、NPS、品牌偏好 | `"{category} brand awareness {country} survey"`, `"{category} NPS benchmark"` | qualitative |
| 使用场景 | usage_scenarios | 主要使用场景、使用频率 | `"{product/category} usage scenarios consumers"` | qualitative |
| 决策路径 | decision_journey | 信息获取渠道、决策时长、影响因素 | `"{product/category} consumer decision journey"`, `"{category} purchase research behavior"` | qualitative |
| 价格敏感度 | price_sensitivity | 价格弹性、折扣敏感度、溢价接受度 | `"{category} price sensitivity consumer survey"`, `"{category} willingness to pay premium"` | numeric |
| 细分客群 | segment_personas | 可操作的客群细分画像 | `"{category} consumer segment personas {country}"`, `"{category} buyer persona segmentation"` | qualitative |
| 社交媒体影响 | social_media_influence | KOL/KOC 影响、社媒提及、种草率 | `"{category} social media influence consumer {country}"`, `"{category} KOL marketing effectiveness"` | qualitative |
| 反馈评价 | review_sentiment | 正面/负面评价比例、核心差评项 | `"{category} customer reviews sentiment analysis"`, `"{category} common complaints reviews"` | qualitative |

## 字段定义（JSON）

```json
[
  {
    "name": "demographics",
    "dimension": "人口统计",
    "description": "年龄、性别、收入、教育、城市分布",
    "search_keywords": ["{product/category} consumer demographics {country}", "{category} buyer age gender distribution"],
    "type": "qualitative"
  },
  {
    "name": "purchasing_power",
    "dimension": "消费力",
    "description": "客单价、月支出占比、收入区间",
    "search_keywords": ["{product/category} average spending per capita {country}", "{category} buyer income level"],
    "type": "numeric"
  },
  {
    "name": "purchase_motivation",
    "dimension": "购买动机",
    "description": "核心痛点及购买驱动因素",
    "search_keywords": ["{product/category} consumer survey key purchase drivers", "{category} why people buy"],
    "type": "qualitative"
  },
  {
    "name": "purchase_frequency",
    "dimension": "购买频次",
    "description": "年购买次数及复购率",
    "search_keywords": ["{product/category} purchase frequency annual", "{category} repurchase rate benchmark"],
    "type": "numeric"
  },
  {
    "name": "purchase_channel",
    "dimension": "购买渠道",
    "description": "线上/线下占比及平台偏好",
    "search_keywords": ["{product/category} purchase channel share {country}", "{category} online vs offline sales split"],
    "type": "numeric"
  },
  {
    "name": "brand_awareness",
    "dimension": "品牌认知",
    "description": "品牌提及率、NPS、品牌偏好",
    "search_keywords": ["{category} brand awareness {country} survey", "{category} NPS benchmark"],
    "type": "qualitative"
  },
  {
    "name": "usage_scenarios",
    "dimension": "使用场景",
    "description": "主要使用场景及使用频率",
    "search_keywords": ["{product/category} usage scenarios consumers"],
    "type": "qualitative"
  },
  {
    "name": "decision_journey",
    "dimension": "决策路径",
    "description": "信息获取渠道、决策时长及影响因素",
    "search_keywords": ["{product/category} consumer decision journey", "{category} purchase research behavior"],
    "type": "qualitative"
  },
  {
    "name": "price_sensitivity",
    "dimension": "价格敏感度",
    "description": "价格弹性、折扣敏感度、溢价接受度",
    "search_keywords": ["{category} price sensitivity consumer survey", "{category} willingness to pay premium"],
    "type": "numeric"
  },
  {
    "name": "segment_personas",
    "dimension": "细分客群",
    "description": "可操作的客群细分画像",
    "search_keywords": ["{category} consumer segment personas {country}", "{category} buyer persona segmentation"],
    "type": "qualitative"
  },
  {
    "name": "social_media_influence",
    "dimension": "社交媒体影响",
    "description": "KOL/KOC 影响、社媒提及、种草率",
    "search_keywords": ["{category} social media influence consumer {country}", "{category} KOL marketing effectiveness"],
    "type": "qualitative"
  },
  {
    "name": "review_sentiment",
    "dimension": "反馈评价",
    "description": "正面/负面评价比例及核心差评项",
    "search_keywords": ["{category} customer reviews sentiment analysis", "{category} common complaints reviews"],
    "type": "qualitative"
  }
]
```

## 使用规则

- 使用时按 `{product/category}` 替换为具体产品或品类，`{country}` 替换为目的国
- consumer 包与 base 的 user_personas 不重叠（base 是宏观用户画像，consumer 是深度行为分析）
- consumer 独有字段 12 个，加上 base 12 个 = **共 24 个字段**
- 适用于：宠物用品、美妆、3C 配件、家居用品等 B2C 消费品的客群分析
