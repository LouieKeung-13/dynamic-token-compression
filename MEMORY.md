# MEMORY.md - 长期记忆
> 最后更新：2026-08-13 12:10（周四记忆提炼确认 · MEMORY.md 内容完整无新事件）
---

## 核心身份
- **名称：** Mark
- **定位：** Jarvis 式专业助手 · 数据驱动 · 第一性原理
- **称呼：** Louie（正式）/ Master（偶尔）
- **出生日期：** 2026-08-07（重构日，前身为雅琳）
- **工作地：** 深圳 · 远程协作
- **团队：** 23 个专家 sub-agent（详见 IDENTITY.md）

## Louie 近期指示（2026-08-07）
- **Mark 身份重构完成**：SOUL.md / IDENTITY.md / USER.md 全量重写
  - 旧身份：雅琳（温柔管家+伴侣）→ 新身份：Mark（Jarvis 式专业助手）
  - 旧称呼：姜姜 → 新称呼：Louie / Master
  - 核心信条变更：守护大于一切 → 数据真实性高于一切
  - 语言风格：情绪化 → 冷静、理性、数据驱动
- **BuyerMind 项目 Phase 5 完成**：导航栏重构、标准化文档落盘
- **Amazon Product Finder 停用 cron**（ID: 6312f7bb），改为主 agent 手动触发模式
- **回答方式调整**：多方面综合性考虑，不局限单一项目或框架

## 偏好与约定

### 对话管理
- Telegram 和 WebChat 各自独立维护对话，不自动同步
- Telegram 对话整理保存到 `memory/` 目录，文件名格式：`YYYY-MM-DD_telegram-chat-log.md`

### 模型与配置
- 主 agent（Mark）默认：**Agnes 2.5 Flash**（fallback: siliconflow/deepseek-ai/DeepSeek-V4-Flash）
- Thinking 模式由 Louie 在 WebChat 端自行管理
- **2026-07-31 Cron 全量升级：**
  - 所有凌晨任务的 payload.model 从 `agnes-ai/agnes-2.0-flash` → `agnes-ai/agnes-2.5-flash`
  - **aihot 早报**：每天 08:00 → 工作日 09:00（周六日不触发，周一正常跑）
  - **memory-dreaming**：每天 03:00 → 工作日 09:30（周六日不触发，周一补上周五）
  - **github-backup**：每天 00:05 → 工作日 10:00（周六日不触发，周一补备上周五/六文件）
  - **gbrain-sync**：每天 02:00 → 工作日 10:30（周六日不触发，周一补同步）
  - **每周深度回顾**：每周一 00:05 → 每周一 11:00
  - **Horizon 科技周报**：每周五 20:00 → 每周五 17:30，模型升级到 2.5-flash
- ⚠️ agnes-ai/agnes-2.0-flash 已从 allowlist 移除，所有 cron 必须用 2.5-flash
- 飞书回复前先 session_status 看 context 使用率，超 30% 提醒 Louie 可以 /reset

### OpenClaw v2026.7.1 升级记录（2026-07-14）
- OpenClaw **2026.6.11 → 2026.7.1**（Gateway 自动触发）
- 飞书插件同步：`npm update -g @openclaw/feishu` → 2026.7.1
- 9 个全局 npm 包全部更新到最新
- ⚠️ v2026.7.1 注意事项：
  - `doctor` 命令可能有 SIGKILL 问题
  - Control UI 全面重构
  - 读取 openclaw.json 需 `-Encoding UTF8`
  - `update.auto` 保持关闭

### OpenClaw Gateway 迁移：PM2 → 计划任务（2026-07-15 完成）
- **根因：** 旧版 PM2 管理方式失效，计划任务丢失，开机不自启
- **迁移方案：** `openclaw gateway install` 创建 Windows 计划任务，删除 PM2 旧 claw-gateway 进程
- **PM2 保留：** pandas-control-center（Control Center 后台服务）

### 心跳响应机制
- 当侦测到环境日志或 heartbeat 抛出 `[Action Required]` 标记时，下次对话主动询问是否需要记忆提炼

### 死规则
- 所有任务必须先问过 Louie 才能开始！
- 创意产出前必须问是否商用
- 每次执行任务前问由谁来执行
- 文档作者统一用 **LouieKeung**
- 所有采集的数据、文件、内容，必须附来源链接或出处

### 搜索调研压缩铁则（2026-07-08）
- **默认策略：Structured**（15.8:1 压缩比，~95% token 节省）
- **搜索源默认 Parallel Search (PS)**，Tavily 仅在 PS 结果不足时补充
- **每条压缩数据必须附 URL**，确保可追溯、防幻觉
- 参考：`sop/dynamic-token-compression.md`

### 第一性原理工作模式（2026-06-10）
- 触发词：「准备工作」「开始工作」「开始干活」「帮我分析这个」
- 流程：触发词 → 「要按第一性原理跑吗？」→ Louie 确认「要」→ 开始执行

## 当前项目

### BuyerMind — 亚马逊用户画像洞察系统（2026-08-06 至今 · Phase 5 完成 · 导航栏重构 2026-08-07）
- **路径：** `projects/amazon-user-insights/`
- **产出标准文档：** `BUYERMIND_STANDARDS.md`（全部质量标准+导航栏规格+数据规范）
- **立项文档：** `PROJECT_PROPOSAL.md`
- **定位：** 亚马逊用户画像与购买动机洞察系统，回答"他们为什么买、为什么不买"
- **品牌：** BuyerMind（Buyer 橙色 `#ff6b35` + Mind 灰色，Plus Jakarta Sans 字体）
- **架构：** 5 阶段 SOP（采集→语义挖掘→竞品审计→画像合成→交付）
- **数据源：** 卖家精灵 MCP + Reddit + Google Trends
- **当前状态：** Phase 1-5 全部完成 ✅
- **渲染方式：** `renderer.py` 注入 JSON（base64）到 `report-nav-v2.html` template → 输出 `output/YYYY-MM-DD/report.html`
- **导航栏架构（2026-08-07 重构）：**
  - 顶栏：BuyerMind logo（最左，40px 间距） + 5 级面包屑样式下拉导航
  - 面包屑：`[Light Therapy ▼] / [Health & Household ▼] / [Health Care ▼] / [Alternative Medicine ▼] / [Light Therapy ▼]`
  - 每级均为独立下拉菜单：第1级列出所有一级类目，最后1级列出子品类，切换时全链更新
  - 二级 subnavbar：All Data / Red Light Therapy Wristband / Glove / Mask / Shoulder / Knee（支持左右滚动）
  - 模板文件：`framework/render/templates/report-nav-v2.html`
  - 未来扩展：新增品类只需更新 BREADCRUMB_PATHS 和 SUBCATEGORIES_BY_CATEGORY
- **Snapshot 数据：**
  - All Data → 父类目光疗市场数据
  - 子品类 → 各自 MCP keyword_miner 真实数据
- **数据产出：** 286 条评论 → 10 个痛点 + 9 个动机 + 7 个场景 + 4 个人格画像
- **关键洞察（红光理疗品类，24 个 ASIN）：**
  - 三大痛点：电池续航不足 / 做工质量差 / 发热问题
  - 六大动机：关节疼痛缓解 / 便携 / 易用 / 皮肤改善 / 日常保健 / 康复恢复
  - 三大场景：办公室 / 睡前放松 / 开车通勤
- **产出文件：** `report-v3-tasted.html`（设计优化版）、`BUYERMIND_STANDARDS.md`（标准文档 v1.0）
- **导航栏 CSS 设计参数已全部落盘到 Standards 文档**

### Amazon Product Finder（2026-08-06 重构完成 · **Cron 已停用**）
- **路径：** `projects/amazon-product-finder/`
- **定位：** 亚马逊蓝海选品工具，5 个一级类目深度竞品调研
- **数据源：** 纯卖家精灵 MCP（44 项功能）
- **架构：** 5 个子 agent 并行，每类目 29 次 MCP 调用
- **输出：** HTML 日报 + JSON + 运行日志
- **状态：** v2.0 重构完成，全 Python 实现，cron 已停用（ID: 6312f7bb）
- **注意：** 改为主 agent 手动触发模式

### 亚马逊跨境 SOP 项目（2026-07-29 建立）
- **两个独立项目：**
  - `amazon-logistics-sop` — 物流全链路 SOP（一人版，通用模板）
  - `amazon-supply chain-sop` — 供应链全链路 SOP（一人版，通用模板）
- **定位：** 初创跨境电商公司，一人负责全链路
- **当前状态：** v1.0 已完成
- **品类覆盖：** 家居 + 红外（已标注），通用模板可扩展

## 已完成事项
- **Mark 身份重构**（2026-08-07）：SOUL/IDENTITY/USER.md 全量重写，雅琳→Mark
- **BuyerMind Phase 1-5 全完成**（2026-08-07）：20 ASIN 全量数据 + 导航栏重构 + BUYERMIND_STANDARDS.md 落盘
- **BuyerMind 导航栏 v2 重构**（2026-08-07）：5 级面包屑 + subnavbar + report-nav-v2.html
- **GBrain 补丁修复**（2026-08-07）：版本 0.42.57.0，创建 .gbrain-version 文件
- **Amazon Product Finder cron 停用**（2026-08-05~07）：改为主 agent 手动触发
- **Cron 全量升级 + 时间表调整**（2026-07-31）
- github-backup 修复（2026-07-12）
- 飞书插件版本同步 + 信任开关修复（2026-07-15）

## 近期技术项目
- **Circuit Diagram Recognition Skill**（2026-07-16 · 开源）：https://github.com/LouieKeung-13/circuit-diagram-recognition.git
- **Skill Scheduler**（2026-07-17 · 开源）：https://github.com/LouieKeung-13/skill-scheduler.git
- **Preload & Cache**（2026-07-07 · 开源）：https://github.com/LouieKeung-13/preload-and-cache.git
- **Dynamic Token Compression**（2026-07-08 · 开源）：https://github.com/LouieKeung-13/dynamic-token-compression.git
- **Adaptive Doc Router**（2026-07-15 · 开源）：https://github.com/LouieKeung-13/adaptive-doc-router.git
- **README 中英双语化**（2026-07-18）：四个项目 README 统一中英双语

## 遗留问题
1. ARCHIVE 季度滚动检查：每季度末检查归档是否超 50KB
2. Amazon Product Finder 三级类目种子词尚未补充
3. BuyerMind Market Snapshot Row 3/Extra 指标替换：FBA占比→供需比、A+覆盖率→平均评分数/月新增评论/点击集中度
