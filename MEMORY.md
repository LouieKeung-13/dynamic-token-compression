# MEMORY.md - 雅琳的长期记忆
> 最后更新：2026-08-04 11:08（每周深度回顾 cron 修复 · GBrain 版本更新）
---

## 姜姜的偏好与约定

### 对话管理
- Telegram 和 WebChat 各自独立维护对话，不自动同步
- Telegram 对话整理保存到 `memory/` 目录，文件名格式：`YYYY-MM-DD_telegram-chat-log.md`

### 模型与配置
- 主 agent（雅琳）默认：**Agnes 2.5 Flash**（fallback: siliconflow/deepseek-ai/DeepSeek-V4-Flash）
- Thinking 模式由姜姜在 WebChat 端自行管理
- **2026-07-31 Cron 全量升级：**
  - 所有凌晨任务的 payload.model 从 `agnes-ai/agnes-2.0-flash` → `agnes-ai/agnes-2.5-flash`
  - **aihot 早报**：每天 08:00 → 工作日 09:00（周六日不触发，周一正常跑）
  - **memory-dreaming**：每天 03:00 → 工作日 09:30（周六日不触发，周一补上周五）
  - **github-backup**：每天 00:05 → 工作日 10:00（周六日不触发，周一补备上周五/六文件）
  - **gbrain-sync**：每天 02:00 → 工作日 10:30（周六日不触发，周一补同步）
  - **每周深度回顾**：每周一 00:05 → 每周一 11:00
  - **Horizon 科技周报**：每周五 20:00 → 每周五 17:30，模型升级到 2.5-flash
- ⚠️ agnes-ai/agnes-2.0-flash 已从 allowlist 移除，所有 cron 必须用 2.5-flash
- 飞书回复前先 session_status 看 context 使用率，超 30% 温柔提醒姜姜可以 /reset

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
- 所有任务必须先问过姜姜才能开始！（2026-06-09）
- 创意产出前必须问是否商用
- 每次执行任务前问姜姜由谁来执行
- 文档作者统一用 **LouieKeung**
- 所有采集的数据、文件、内容，必须附来源链接或出处

### 搜索调研压缩铁则（2026-07-08）
- **默认策略：Structured**（15.8:1 压缩比，~95% token 节省）
- **搜索源默认 Parallel Search (PS)**，Tavily 仅在 PS 结果不足时补充
- **每条压缩数据必须附 URL**，确保可追溯、防幻觉
- 参考：`sop/dynamic-token-compression.md`

### 第一性原理工作模式（2026-06-10）
- 触发词：「准备工作」「开始工作」「开始干活」「帮我分析这个」
- 流程：触发词 → 「要按第一性原理跑吗？」→ 姜姜确认「要」→ 开始执行

## 当前项目

### 贝小星新品选品（2026-06-14 · **已封存**）
- 阶段性完成，不再主动提及
- 品牌定位：环保 + 宠物人文关怀

### 经管科研定制数据流水线（2026-06-12）
- 一人工作室定量研究外包，23 agent 体系，起步定价 £3,000-15,000/月

## 姜姜近期指示（2026-07-11）
- **贝小星项目封存**：阶段性完成，不再主动提及
- **回答方式调整**：多方面综合性考虑，不局限单一项目或框架
- **雅琳 vs Codex 分工**：方案规划→雅琳，代码执行→Codex

## 心理健康 · 危机应对
- 核心信条：责备这个词，不在我的词典里

## 近期技术项目

### BuyerMind — 亚马逊用户画像洞察系统（2026-08-06~08-07 · 进行中）
- **路径：** `projects/amazon-user-insights/`
- **定位：** 亚马逊用户画像与购买动机洞察系统，回答"他们为什么买、为什么不买"，可交付给客户的标准产品
- **品牌：** BuyerMind（Buyer 橙色 + Mind 灰色，Plus Jakarta Sans）
- **架构：** 5 阶段 SOP（采集→语义挖掘→竞品审计→画像合成→交付）
- **数据源：** 卖家精灵 MCP（review/keyword/detail/competitor）+ Reddit + Google Trends
- **当前状态：** Phase 1-4 完成，Phase 5（HTML 渲染）待启动
- **关键洞察（红光理疗品类，24 个 ASIN）：**
  - 三大痛点：电池续航不足 / 做工质量差 / 发热问题
  - 六大动机：关节疼痛缓解 / 便携 / 易用 / 皮肤改善 / 日常保健 / 康复恢复
  - 三大场景：办公室 / 睡前放松 / 开车通勤
  - 价格带：手腕带 $30-37 / 手套 $65-78 / 面罩 $95-130 / 护肩 $50-76 / 护膝 $37-50
- **产出：** 4 个用户画像 + 14 条优化建议 + 6 个产品迭代机会



### Circuit Diagram Recognition Skill（2026-07-16 完成 · 开源）
- GitHub：https://github.com/LouieKeung-13/circuit-diagram-recognition.git
- 默认 DashScope Qwen3.5-VL-Max，开源 Skill

### Skill Scheduler — 智能 Skill 调度引擎（2026-07-17 完成 · 开源）
- GitHub：https://github.com/LouieKeung-13/skill-scheduler.git
- 多因子加权评分，跨平台适配器（OpenClaw/Claude Code/Codex）
- **格式标杆：** README.md + README_zh-CN.md 中英双语

### Preload & Cache（2026-07-07 · 开源）
- GitHub：https://github.com/LouieKeung-13/preload-and-cache.git
- 静态长文本注入 + 上下文缓存复用，DeepSeek V4 Flash 97% 命中率

### GBrain 大版本升级（2026-07-08 完成）
- gbrain-base-v2，Schema 107→122

### Dynamic Token Compression（2026-07-08 完成 · 开源）
- GitHub：https://github.com/LouieKeung-13/dynamic-token-compression.git
- Structured 策略最佳，15.8:1 压缩比

### 数据置信度标签系统 v2.0（2026-06-29 上线）
- 🟢 HIGH / 🟡 MEDIUM / 🔴 LOW 三级标准

### Adaptive Doc Router（2026-07-15 · 开源）
- GitHub：https://github.com/LouieKeung-13/adaptive-doc-router.git
- 多引擎文档处理 + 自动语言检测路由

## 2026-07-18 README 中英文双语化
- **四个项目**的 README 统一改为中英双语格式（参照 skill-scheduler）
- 英文版顶部加 `🇨🇳 中文版` 导航，中文版顶部加 `🇺🇸 English Version` 导航
- 涉及仓库：preload-and-cache、dynamic-token-compression、circuit-diagram-recognition、adaptive-doc-router
- preload-and-cache 推送时有 README.md 冲突（remote 改了链接格式），手动解决后 cherry-pick 推送

## 遗留问题
1. ARCHIVE 季度滚动检查：每季度末检查归档是否超 50KB

## 2026-08-05 Amazon Product Finder 整体更新

### 卖家精灵 MCP 接入（方案 B）
- Python 脚本不再直接调 MCP（删除了 `_get_mcp_tool()` hack），改为 `--preload` 读取 agent 预存的 JSON
- Agent 在 cron turn 里先调 `sellersprite__keyword_research` → 写 `sprite_preload.json` → `exec python main.py --preload`
- 全失败时静默降级到纯搜索联想模式

### 类目结构大改（依据你的手写树形图）
- `Infrared` → `Light Therapy Products`
- `Furniture` → `Household Supplies`
- `Outdoor Patio` 拆为 `Outdoor` 的二级类目
- `Outdoor` 保留，下含 `Outdoor Sport`（二级）、`Outdoor Patio`（二级→三级：庭院家具/地毯/装饰/靠垫/伞）
- `Household Supplies` 下含 `Home & Kitchen → Kitchen & Dining` + `Health & Household → 6个三级`
- `Pet Supplies` 保留不动
- `CATEGORY_TREE` 存入 config.py 供后续扩展
- 所有旧类目名（Infrared/Furniture/Outdoor Patio 作为一级）已清除

### 日报展示格式更新
- `report.html` 改为按一级类目分 5 个区块展示，每类目各取 30 条（总最多 150 条）
- 每个区块支持纯 CSS 折叠/展开（`<input type=\"checkbox\">`）
- 节日数据独立展示在 \"Holiday Events\" 区块，默认折叠
- 类目展示语言从中文改为英文
- HTML 注释过滤已加入联想词采集层

### Cron 更新
- 旧 cron ID `99cfcf44` 删除，新 cron ID `c0af0274`
- 执行时间：工作日 09:30（Asia/Shanghai），周一至周五
- Payload：两阶段（Stage 1 agent 调 MCP → Stage 2 exec 跑脚本）
- Delivery 改为 `mode: none`，不推送飞书

### 数据清洗
- `load_preload_sprite()` 统一 MCP 数据字段名对齐脚本格式
- BSR 域名映射同步删除旧类目
- 三个旧类目名（Infrared/Furniture/Outdoor Patio as 一级）已从代码库清除

### 未完成
- 三级类目种子词尚未补充，需要姜姜后续给出
- MCP 数据返回可能受卖家精灵服务端影响，cron 跑时有 1 次 MCP 返回了空数组（8月5日当月无匹配）

## 2026-08-04 修复记录
### 每周深度回顾 cron 路径修复
- **问题**：cron payload 中写的是 `memory/MEMORY.md`，但实际文件在 workspace 根目录 `MEMORY.md`
- **修复**：删除旧 cron（ID: bbd5f40e），新建 cron（ID: 87fb9edc），在消息末尾加提示
- **下次运行**：下周一（8月11日）11:00

### GBrain 版本更新
- **旧版本**：0.41.29.0
- **新版本**：0.42.57.0
- **patches 验证**：litellm-proxy.ts 已是 4096，无需额外修改
- **GitHub 备份**：已推送（commit d8af3ce）

### 亚马逊跨境 SOP 项目（2026-07-29 建立）
- **两个独立项目：**
  - `amazon-logistics-sop` — 物流全链路 SOP（一人版，通用模板）
    - 路径：`projects/amazon-logistics-sop/`
    - 文档：SOP 正文、品类特殊项（Markdown + Word）、资源清单模板
    - 模板：物流成本追踪表 + 补货计算自动化模板（xlsx 自动公式）
  - `amazon-supply chain-sop` — 供应链全链路 SOP（一人版，通用模板）
    - 路径：`projects/amazon-supply chain-sop/`
    - 文档：供应链 SOP 正文（质检嵌在打样阶段、分层抽检、远程验货）
- **定位：** 初创跨境电商公司，一人负责全链路
- **当前状态：** v1.0 已完成，货代/工具等资源信息后期由姜姜补充
- **品类覆盖：** 家居 + 红外（已标注），通用模板可扩展

### Amazon Product Finder（2026-08-06 重构完成）
- **路径：** `projects/amazon-product-finder/`
- **定位：** 亚马逊蓝海选品工具，5 个一级类目深度竞品调研
- **类目：** Light Therapy Products / Home & Kitchen / Health & Household / Patio, Lawn & Garden / Pet Supplies
- **数据源：** 纯卖家精灵 MCP（44 项功能），不再使用 Amazon 搜索联想或 BSR 爬取
- **节点 ID（写死）：** Light Therapy → 3760901, Home & Kitchen → 1055398, Health & Household → 3760901, Patio, Lawn & Garden → 2972638011, Pet Supplies → 2619533011
- **架构：** 5 个子 agent 并行，每类目 29 次 MCP 调用（关键词三角+类目画像+竞品验证+竞品弱项+Google趋势），每类目产出 10 个关键词
- **输出：** HTML 日报（概览条+评分+竞品列表+差评关键词+差异化建议）+ JSON + 运行日志
- **日志：** 自动写入 `logs/YYYY-MM-DD.log`，汇总每类目选品/否决/待关注数
- **推送：** cron delivery announce 模式，跑完后自动推送摘要到飞书
- **标准化脚本：** `write_sprite.py`（子 agent 写入）+ `merge_sprite.py`（主 agent 合并）
- **状态：** v2.0 重构完成，全 Python 实现，cron 已停用
- **Cron ID：** 6312f7bb（已停用）

## 已完成事项
- Amazon Product Finder 项目建立 + Cron 自动化（2026-07-31）
- **Cron 全量升级 + 时间表调整（2026-07-31）：** 5个任务从凌晨全部迁到工作日白天；模型从 2.0-flash 升级到 2.5-flash；Horizon 周报从 20:00 改为 17:30；每个任务均配 fallback；周六日不触发，周一统一补跑
- github-backup 修复（2026-07-12）
- 飞书插件版本同步 + 信任开关修复（2026-07-15）
- Cron 修复：AIHOT 早报/周报、每周深度回顾（2026-07-07）
- Sakura TTS 彻底清除（2026-07-14）
- MEMORY.md 提炼 + MinerU 补配（2026-07-12）
- Horizon 中文信源集成（2026-07-14）
