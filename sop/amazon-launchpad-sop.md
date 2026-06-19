# 亚马逊启动台 SOP

> 通用 Amazon 新品上架全流程 SOP
> 适用于任何 Amazon 卖家，覆盖选品验证 → 定价核算 → 上架优化 → 广告投放全链路
> 最后更新：2026-06-17

---

## 概览

本 SOP 将 9 个 Amazon 核心技能串联为标准化的上市流程，每个技能既是独立工具，也可按流程串联使用。

**9 个技能：**

| # | 技能 | 用途 |
|---|------|------|
| 1 | Amazon Keyword Research | 关键词挖掘与机会评分 |
| 2 | Amazon Sales Estimator | 竞品销量预估与市场天花板 |
| 3 | Amazon FBA Calculator | FBA 费用明细与基础利润 |
| 4 | Amazon Profit Analyzer | 综合利润分析（退货/ACoS/隐藏费用） |
| 5 | Amazon Tariff Calculator | 进口关税与落地成本 |
| 6 | Amazon Listing Optimization | Listing 创建与 8 维度评分优化 |
| 7 | Amazon A+ Content | 品牌页面策划（A+ 模块/对比图表） |
| 8 | Amazon PPC Campaign Builder | 广告架构搭建与 ACoS 目标 |
| 9 | Amazon Review Analyzer | 竞品评论分析与产品改进洞察 |

---

## 流程总览

```
Phase 1: 市场验证        Phase 2: 成本核算         Phase 3: 上架准备         Phase 4: 上市投放
┌──────────────┐      ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│ #1 Keyword   │─────▶│ #3 FBA Calc  │─────▶│ #6 Listing   │─────▶│ #8 PPC       │
│    Research  │      │              │      │    Optim.    │      │    Builder   │
├──────────────┤      ├──────────────┤      ├──────────────┤      ├──────────────┤
│ #2 Sales     │─────▶│ #4 Profit    │─────▶│ #7 A+        │─────▶│ #9 Review    │
│    Estimator │      │    Analyzer  │      │    Content   │      │    Analyzer  │
├──────────────┤      ├──────────────┤      └──────────────┘      └──────────────┘
│ #9 Review    │      │ #5 Tariff    │                                ▲
│    Analyzer  │─────▶│    Calculator│────────────────────────────────┘
└──────────────┘      └──────────────┘                              │
                                                                     │
                                                     上市后持续优化 ◀──┘
```

**Phase 1** → 市场验证（关键词 + 销量 + 竞品痛点）
**Phase 2** → 成本核算（FBA + 综合利润 + 关税）
**Phase 3** → 上架准备（Listing + A+ 页面）
**Phase 4** → 上市投放（PPC 广告 + 持续评论监控）

---

## 首次使用 — 技能安装检查

**首次运行 LaunchPad 前，确认 9 个技能已安装：**

```bash
npx skills list | grep "amazon-"
```

检查以下 9 个技能是否存在：
- amazon-keyword-research
- amazon-sales-estimator
- amazon-fba-calculator
- amazon-profit-analyzer
- tariff-calculator-amazon
- amazon-listing-optimization
- amazon-a-plus-content
- amazon-ppc-campaign
- amazon-review-analyzer

**如果缺少，一键安装全部：**
```bash
npx skills add nexscope-ai/Amazon-Skills --skill amazon-keyword-research -g
npx skills add nexscope-ai/Amazon-Skills --skill amazon-sales-estimator -g
npx skills add nexscope-ai/Amazon-Skills --skill amazon-fba-calculator -g
npx skills add nexscope-ai/Amazon-Skills --skill amazon-profit-analyzer -g
npx skills add nexscope-ai/Amazon-Skills --skill tariff-calculator-amazon -g
npx skills add nexscope-ai/Amazon-Skills --skill amazon-listing-optimization -g
npx skills add nexscope-ai/Amazon-Skills --skill amazon-a-plus-content -g
npx skills add nexscope-ai/Amazon-Skills --skill amazon-ppc-campaign -g
npx skills add nexscope-ai/Amazon-Skills --skill amazon-review-analyzer -g
```

**安装完成后，确认项目目录存在：**
```bash
mkdir -p reports/{project}/
```

---

## 执行前准备

**姜姜提供以下信息后开始执行：**

1. **项目名称**（如 `bexiaxing-uk`）
2. **目标市场**（US / UK / DE 等）
3. **产品信息**：品类、尺寸、重量、采购成本、目标售价
4. **竞品信息**（可选）：竞品 ASIN 列表
5. **预算范围**（可选）：PPC 月预算

---

## Phase 1: 市场验证

### Step 1.1 — Amazon Keyword Research

**目标：** 找到目标市场的高价值关键词，评估竞争程度。

**输入：**
- 产品类别/品类名称
- 目标市场（US/UK/DE 等）

**预计耗时：** 2-3 分钟

**关键输出：**
- 长尾关键词列表（搜索量 + 竞争度 + 机会评分）
- 季节性趋势
- 12 个市场站的对比数据

**产出物：** `reports/{project}/keywords.md` — 关键词汇总表

---

### Step 1.2 — Amazon Sales Estimator

**目标：** 估算竞品月销量，判断市场天花板和进入可行性。

**输入：**
- 竞品 ASIN 或 BSR
- 目标品类

**预计耗时：** 2-3 分钟

**关键输出：**
- 竞品月销量估算（BSR Calculator / ASIN Lookup / Keyword Market Analysis 三模式）
- 品类整体市场规模判断

**产出物：** `reports/{project}/sales-estimation.md` — 销量预估表

---

### Step 1.3 — Amazon Review Analyzer

**目标：** 分析竞品用户评论，找出产品改进方向和差异化机会。

**输入：**
- 竞品 ASIN 列表
- 目标评论数量（建议 50-200 条）

**预计耗时：** 3-5 分钟

**关键输出：**
- 情感分析（正面/负面比例）
- 高频投诉点（产品缺陷）
- 客户期望功能（产品改进方向）
- 竞品弱点总结（差异化切入点）

**产出物：** `reports/{project}/review-analysis.md` — 竞品评论分析报告

**✅ Phase 1 验收标准：**
- [ ] 核心关键词 ≥ 20 个，机会评分 ≥ 60 分的 ≥ 5 个
- [ ] Top 10 竞品月销量数据齐全
- [ ] 竞品痛点清单 ≥ 5 条，有明确的改进方向

---

### 🟡 卡点① — 市场验证确认

**汇报内容：**
- Phase 1 三个 Step 的执行结果（摘要）
- 关键词汇总 + 销量预估 + 竞品痛点清单
- 建议：是否继续进入 Phase 2 成本核算？

**等待指令：** 继续 / 修改 / 退回 / 停止

---

## Phase 2: 成本核算

### Step 2.1 — Amazon FBA Calculator

**目标：** 精确计算 FBA 费用，建立基础利润模型。

**输入：**
- 产品尺寸（长 x 宽 x 高 cm）
- 产品重量（g/kg）
- 目标售价
- 采购成本
- 目标市场

**预计耗时：** 1-2 分钟

**关键输出：**
- Referral Fee（佣金）
- Fulfillment Fee（配送费）
- Monthly Storage Cost（仓储费）
- Net Margin（净利润率）

**产出物：** `reports/{project}/fba-cost-breakdown.md` — FBA 费用明细表

---

### Step 2.2 — Amazon Profit Analyzer

**目标：** 综合利润分析，加入退货成本、ACoS 影响、隐藏费用。

**输入：**
- FBA Calculator 输出
- 预估退货率
- 目标 ACoS

**预计耗时：** 2-3 分钟

**关键输出：**
- Revenue Waterfall（收入瀑布图：售价 → 净利）
- Hidden Fees 清单（移除费、长期仓储费等）
- ACoS Impact 分析（广告投入对利润的影响）
- Return Cost 估算

**产出物：** `reports/{project}/profit-analysis.md` — 综合利润分析报告

---

### Step 2.3 — Amazon Tariff Calculator

**目标：** 计算跨境运输的关税和落地成本。

**输入：**
- 货值（USD/CNY）
- 目的地国家
- HS Code（如有）
- 运输方式（海运/空运）

**预计耗时：** 1-2 分钟

**关键输出：**
- Import Duty（进口关税）
- VAT/GST（增值税）
- Total Landed Cost（落地总成本）
- 各贸易路线对比

**产出物：** `reports/{project}/tariff-calculation.md` — 关税与落地成本表

**✅ Phase 2 验收标准：**
- [ ] 单品利润模型完整（售价 → 净利全链路）
- [ ] 净利率 ≥ 目标值（建议 ≥ 20%）
- [ ] 落地成本测算准确到 ±5%

---

### 🟡 卡点② — 成本核算确认

**汇报内容：**
- Phase 2 三个 Step 的成本明细（摘要）
- 利润模型是否达标（净利率 ≥ 20%？）
- 建议：利润达标则继续 Phase 3；不达标需调整定价或采购成本

**等待指令：** 继续 / 修改定价 / 退回 Phase 1 / 停止

---

## Phase 3: 上架准备

### Step 3.1 — Amazon Listing Optimization

**目标：** 创建或优化 Amazon listing，达到 8 维度最佳评分。

**输入：**
- 关键词列表（来自 Step 1.1，读取 `reports/{project}/keywords.md`）
- 竞品信息（来自 Phase 1）
- 产品卖点清单

**预计耗时：** 3-4 分钟

**关键输出：**
- Title（标题优化）
- Bullet Points（五点描述）
- Description（产品描述）
- Backend Search Terms（后台关键词）
- 8 维度评分（标题/五点/描述/图片/价格/评论/BSR/转化率）

**产出物：** `reports/{project}/listing-optimization.md` — Listing 优化方案

---

### Step 3.2 — Amazon A+ Content

**目标：** 策划品牌 A+ 页面，提升转化率和品牌认知。

**输入：**
- 品牌故事
- 产品核心卖点
- 竞品 A+ 页面参考

**预计耗时：** 3-4 分钟

**关键输出：**
- A+ 模块布局方案（标准模块/高级模块选择）
- 说服性文案草稿
- 对比图表设计
- 图片 Brief（给设计师的拍摄需求）

**产出物：** `reports/{project}/aplus-content-plan.md` — A+ 页面策划方案

**✅ Phase 3 验收标准：**
- [ ] Listing 8 维度评分 ≥ 7/10
- [ ] A+ 页面方案可直接交付设计团队
- [ ] 后台关键词填满 250 字节限制

---

### 🟡 卡点③ — 上架准备确认

**汇报内容：**
- Phase 3 两个 Step 的 Listing + A+ 方案（摘要）
- 是否具备上架条件？
- 建议：方案确认后进入 Phase 4 广告投放准备

**等待指令：** 继续 / 修改 Listing / 退回 Phase 2 / 停止

---

## Phase 4: 上市投放

### Step 4.1 — Amazon PPC Campaign Builder

**目标：** 搭建新品广告架构，设定合理的 ACoS 目标。

**输入：**
- 关键词列表（来自 Step 1.1，读取 `reports/{project}/keywords.md`）
- 预算范围
- 目标 ACoS
- 产品售价/利润（来自 Phase 2）

**预计耗时：** 3-4 分钟

**关键输出：**
- 广告活动结构（SP/SB/SD 组合）
- 关键词分组策略
- Bid 出价策略
- ACoS 目标设定
- 否定关键词建议

**产出物：** `reports/{project}/ppc-campaign-plan.md` — 广告投放方案

---

### Step 4.2 — Amazon Review Analyzer（持续监控）

**目标：** 上市后持续监控自己和竞品的评论变化，指导迭代。

**预计耗时：** 3-5 分钟（首次）

**关键输出：**
- 自身产品评论情感追踪
- 竞品评论变化预警
- 新产品缺陷早期发现
- 客户反馈驱动的迭代建议

**产出物：** `reports/{project}/review-monitoring.md` — 评论监控报告（定期更新）

**✅ Phase 4 验收标准：**
- [ ] 广告活动结构完整（至少 SP 自动 + SP 手动）
- [ ] ACoS 目标 ≤ 利润率
- [ ] 评论监控机制建立

---

### 🟡 卡点④ — 上市投放确认

**汇报内容：**
- Phase 4 两个 Step 的 PPC 方案 + 监控机制（摘要）
- 全套 LaunchPad 流程完成
- 建议：广告活动上线，Review Analyzer 转入持续监控模式

**等待指令：** 继续执行 / 调整广告策略 / 归档完成

---

## 并行执行说明

以下 Step 之间互不依赖，可并行执行以节省时间：

| 并行组 | 可并行的 Steps | 说明 |
|--------|---------------|------|
| Phase 1 | Step 1.2 + Step 1.3 | Sales Estimator 和 Review Analyzer 互不依赖，可同时跑 |
| Phase 3 | Step 3.1 + Step 3.2 | Listing Optimization 和 A+ Content 可并行（需共享关键词） |

**并行注意事项：**
- 并行会增加 context 压力，执行前检查 context 使用率
- 如果 context 接近 30%，改为串行执行
- 并行输出的文件需要分别验收

---

## 错误处理

**Step 执行失败时的处理：**

1. **Skill 未安装** → 提示安装，不继续执行
2. **输入数据缺失** → 暂停，向姜姜索要缺失数据
3. **输出异常/不完整** → 重试一次；仍失败则跳过并记录
4. **ASIN 验证失败** → 重新 web_search 验证，最多重试 2 次
5. **Skill 返回空结果** → 换一种查询方式重试（如换 BSR 模式）

**失败记录：** `reports/{project}/execution-log.md` — 记录所有失败和重试

---

## 中途退出与恢复

**如果执行过程中需要暂停：**

1. 当前 Step 的产出文件已保存在 `reports/{project}/` 中
2. 执行 checkpoint 文件更新：`reports/{project}/checkpoint.json`
3. 下次恢复时，读取 checkpoint 文件，从下一个 Step 继续

**Checkpoint 格式：**
```json
{
  "project": "bexiaxing-uk",
  "marketplace": "UK",
  "currentPhase": 2,
  "lastCompletedStep": "Step 2.1",
  "timestamp": "2026-06-17T19:30:00+08:00",
  "filesProduced": [
    "keywords.md",
    "sales-estimation.md",
    "review-analysis.md",
    "fba-cost-breakdown.md"
  ]
}
```

**恢复流程：**
1. 姜姜说"继续"或"从 Phase X 继续"
2. 读取 `checkpoint.json` 确认上次进度
3. 检查已有文件是否完整
4. 从下一步继续执行

---

## ⚠️ 人工确认卡点（Human Checkpoint）

**执行规则：**
1. 每个 Phase 完成后，暂停并汇报结果
2. 等待姜姜确认「继续」后才进入下一 Phase
3. 如果姜姜未确认超过 30 分钟，发送提醒
4. 姜姜可随时跳过某步、退回上一步、或要求修改
5. 单个 Phase 限时 15 分钟，超时则中断并汇报已有成果

**卡点位置：**

```
Phase 1 完成 ──▶ [卡点①] ──▶ Phase 2 完成 ──▶ [卡点②] ──▶ Phase 3 完成 ──▶ [卡点③] ──▶ Phase 4 完成 ──▶ [卡点④]
   市场验证          继续？            成本核算          继续？            上架准备          继续？            上市投放          完成！
```

**每个卡点的汇报格式：**
- ✅ 已完成步骤清单
- 📄 产出文件路径
- ⏱️ 耗时统计
- ❓ 下一步建议
- 🗣️ 请确认：继续 / 修改 / 退回 / 停止

---

## ⚙️ Context 管理机制

**执行规则：**

1. **每次 Step 执行前**先 `session_status` 查看 context 使用率
2. **使用率 ≥ 25%** → 向姜姜提问："当前 context 使用率 XX%，要 reset 一下再继续吗？"
3. **姜姜决定**：继续 / reset / 跳过当前步
4. **不使用率 < 25%** → 正常执行，不打扰

**产出规范：**

- ✅ **所有详细数据写入文件**：`reports/{project}/{skill-name}-analysis.md`
- ✅ **对话中只放摘要**：关键数字、结论、文件路径
- ❌ **不把完整报告内容贴在对话里**：避免占用 context
- 📄 姜姜需要查看详细内容时，直接说"看 xxx 报告"即可

**Reset 后的数据恢复：**

- Reset 前保存 Phase 摘要到 `reports/{project}/phase-{n}-summary.md`
- Reset 后如需引用 Phase N 数据，先读 `phase-{n}-summary.md`
- 需要完整数据时再 `read` 对应报告文件

---

## 快速参考

### 单独调用示例

只想算 FBA 费用？直接问：
> "帮我算一下这款产品（尺寸 40x30x25cm，重 2kg，售价 £180，采购成本 ¥400）在 UK 站的 FBA 费用。"

只想看竞品评论？直接问：
> "帮我分析一下 ASIN B0ABCDEF123 的用户评论，找出主要投诉点。"

### 文件产出规范

所有报告统一存放在 `reports/{project}/` 目录下：
- `{project}` 替换为实际项目名称（如 `bexiaxing-uk`）
- 命名格式：`{skill-name}-analysis.md`
- 每个 Phase 结束前输出验收清单

---

## 注意事项

1. **Skills 是纯文本指令**，不提供实时数据。需要实时数据时配合 Nexscope 平台或 web_search。
2. **ASIN 验证铁律**：AI 不能凭记忆列 ASIN，必须 web_search → 提取 → 逐条验证。
3. **每个 Phase 之间**必须经过人工确认卡点才能继续（详见上方「人工确认卡点」章节）。
4. **Review Analyzer** 在 Phase 1 用于竞品分析，Phase 4 用于持续监控，同一技能不同用途。
5. **Tariff Calculator** 的 HS Code 可能需要提前查询，不是所有产品都有现成编码。
6. **Context 使用率**是每个 Step 执行前的必检项，≥ 25% 必须询问姜姜。
7. **所有产出写文件**，对话中只放摘要，不贴全文。

---

*亚马逊启动台 SOP v1.2 — 2026-06-17（增加：首次安装检查/错误处理/退出恢复/并行说明/耗时预估）*
