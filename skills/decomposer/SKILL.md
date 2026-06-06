# Decomposer Skill — 目标拆解 + 维度包扩展

## 定位

接收用户宽泛的商业分析目标，通过维度包自动扩展为结构化字段清单，生成可直接派发给洋葱采集和审计员校验的完整配置。

## 使用方式

```
目标：{{user_goal}}
场景标签（可选）：{{scene_tag}}
维度包（可选）：{{dimension_package}}
```

## 维度包列表

每个维度包定义了一组核心维度 + 典型字段 + 搜索关键词模板。

### 1. ecommerce（跨境电商）

| 维度 | 典型字段 | 搜索关键词模板 |
|------|----------|----------------|
| 市场规模 | TAM、年增长率、细分市场占比 | `"{category} market size {country} {year}"` |
| 平台费率 | Amazon/Shopify/eBay 费率 | `"{platform} seller fees 2025"` |
| 关税/VAT | 进口关税、增值税率 | `"{country} VAT rate {category}"` |
| FBA 费用 | 仓储费、配送费、退货费 | `"{platform} FBA fee calculator {year}"` |
| 退货率 | 行业平均退货率 | `"{category} return rate {country} average"` |
| 物流成本 | 头程海运/空运、清关 | `"{category} shipping cost from China to {country}"` |
| 竞争格局 | 头部品牌、Amazon TOP 100 | `"top selling {category} brands {country} amazon"` |
| 用户画像 | 购买频次、客单价、年龄 | `"{category} buyer demographics {country}"` |

### 2. finance（金融投资）

| 维度 | 典型字段 | 搜索关键词模板 |
|------|----------|----------------|
| 估值指标 | P/E、P/S、EV/EBITDA | `"{company/sector} valuation multiples 2025"` |
| 财务指标 | 营收、净利润、毛利率、现金流 | `"{company} financial results {year} annual report"` |
| 融资历史 | 轮次、金额、投资方 | `"{company} funding rounds investors"` |
| 杠杆率 | 资产负债率、利息覆盖倍数 | `"{company} debt ratio leverage"` |
| 行业对标 | 同业 P/E 区间 | `"{sector} P/E ratio comparison"` |

### 3. consumer（消费者/用户画像）

| 维度 | 典型字段 | 搜索关键词模板 |
|------|----------|----------------|
| 人口统计 | 年龄、性别、城市分布 | `"{product category} consumer demographics"` |
| 消费力 | 客单价、月收入区间 | `"{product category} spending per capita {country}"` |
| 购买动机 | 核心痛点、购买驱动 | `"{product category} consumer survey insights"` |
| 购买渠道 | 线上/线下占比、平台偏好 | `"{product category} purchase channel share"` |
| 品牌认知 | 品牌提及率、NPS | `"{product category} brand awareness {country}"` |

### 4. manufacturing（制造业）

| 维度 | 典型字段 | 搜索关键词模板 |
|------|----------|----------------|
| 产能 | 月产能、利用率 | `"{industry} production capacity {country}"` |
| 成本结构 | 原材料、人工、制造费用 | `"{industry} cost structure breakdown"` |
| 供应链 | 上游供应商、下游客户 | `"{industry} supply chain map"` |
| 合规认证 | ISO、CE、行业认证 | `"{industry} certification requirements"` |

### 5. saas（SaaS/互联网）

| 维度 | 典型字段 | 搜索关键词模板 |
|------|----------|----------------|
| 用户量 | MAU、DAU、增长率 | `"{product category} MAU growth {year}"` |
| 商业化 | ARPU、LTV、CAC | `"{product category} SaaS metrics benchmark"` |
| 留存 | 月留存、年留存、 churn | `"{product category} retention rate benchmark"` |
| 技术栈 | 主要技术架构 | `"{product category} tech stack comparison"` |

## 输出格式

```json
{
  "expanded_goal": "补充完整后的分析目标",
  "scene_tag": "场景标签",
  "field_definitions": [
    {
      "name": "字段名（英文）",
      "dimension": "所属维度",
      "description": "字段描述",
      "search_keywords": ["关键词1", "关键词2"],
      "type": "numeric | qualitative | mixed",
      "required": true/false
    }
  ],
  "probe_config": {
    "confidence_threshold": 0.8,
    "max_fields": 10,
    "source_priority": ["official_report", "press_release", "company_filings", "industry_blog"]
  },
  "scoring_rules": {
    "trusted_threshold": 0.9,
    "flagged_threshold": 0.6,
    "rejected_threshold": 0.6
  }
}
```

## 执行规则

1. 如果用户提供了 `dimension_package`，使用该包
2. 如果没有提供，根据 `scene_tag` 自动选择
3. 如果都没有，根据 `user_goal` 关键词自动判断
4. **必须至少扩展出 5 个字段，最多 10 个**
5. 输出必须是合法 JSON，无 Markdown 包裹
