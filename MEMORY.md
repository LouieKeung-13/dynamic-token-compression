# MEMORY.md - 雅琳的长期记忆
> 最后更新：2026-07-16 07:27（Horizon 科技周报创建）
---

## 姜姜的偏好与约定

### 对话管理
- Telegram 和 WebChat 各自独立维护对话，不自动同步
- Telegram 对话整理保存到 `memory/` 目录，文件名格式：`YYYY-MM-DD_telegram-chat-log.md`

### 模型与配置
- 主 agent（雅琳）默认：**Agnes 2.0 Flash**（fallback: rightcode/claude-opus-4-8）
- 路易（louie）默认：**Agnes 2.0 Flash**（同主 fallback）
- 子 agent 统一 Flash 策略（2026-06-04 省钱优化）
- Thinking 模式由姜姜在 WebChat 端自行管理
- **2026-07-13 Cron 修复：**
  - **融合日报（Horizon+AIHOT）**：移除 rightcode/claude-opus-4-8 fallback，新链 Agnes 2.0 Flash → 硅基 DeepSeek V4 Flash；payload timeoutSeconds 设为 0（不限时）
  - **gbrain-sync**：移除 rightcode/claude-opus-4-8 fallback，新链 Agnes 2.0 Flash → 硅基 DeepSeek V4 Flash；payload timeoutSeconds 从 600 改为 0（不限时，解决 isolated session abort 问题）
- **2026-07-16 融合日报 exec 修复：** "uv run horizon" 改为 ".venv\\Scripts\\python.exe -m src.main"（uv 不在 PATH）
- **2026-07-16 新增：** `Horizon 科技周报`，每周五 20:00，只拉 Horizon（--hours 168，约 18-22 条），推送飞书；融合日报 cron 已取消
- ⚠️ 更新 OpenClaw 前必须先 `openclaw config validate` + `openclaw doctor --fix`（2026-05-31 教训）
- 飞书回复前先 session_status 看 context 使用率，超 30% 温柔提醒姜姜可以 /reset

### OpenClaw v2026.7.1 升级记录（2026-07-14）
- OpenClaw **2026.6.11 → 2026.7.1**（Gateway 自动触发）
- 飞书插件同步：`npm update -g @openclaw/feishu` → 2026.7.1（必须手动升）
- 9 个全局 npm 包全部更新到最新：claude-code、https-proxy-agent、mcporter、pdfjs、pdfjs-dist、pm2、pnpm、typescript、undici
- 融合日报 cron 因 Gateway 重启中断一次（下次自动重试）
- ⚠️ v2026.7.1 注意事项：
  - `doctor` 命令可能有 SIGKILL 问题，输出可能被中断
  - Control UI 全面重构（侧边栏/分屏/Tasks 页）
  - 读取 openclaw.json 需 `-Encoding UTF8`（文件为 UTF-8 编码）
  - `update.auto` 保持关闭，姜姜手动更新

### OpenClaw Gateway 迁移：PM2 → 计划任务（2026-07-15 完成）
- **根因：** 2026.7.1 升级后，旧版 PM2 管理方式失效，计划任务丢失，导致开机不自启
- **迁移方案：**
  1. `openclaw gateway install` — 创建 Windows 计划任务（OpenClaw Gateway）
  2. `pm2 delete 0` — 删除 PM2 旧 claw-gateway 进程
  3. `启动网关.bat` 改为 `openclaw gateway restart`（手动重启用）
- **当前状态：** 计划任务 registered，Gateway PID 3488 running
- **PM2 保留：** pandas-control-center（Control Center 后台服务，非业务）
- **ecosystem.config.js：** 暂时保留在 `C:\Users\73991\`

### 心跳响应机制
- 当侦测到环境日志或 heartbeat 抛出 `[Action Required]` 标记时，必须在用户下一次发言回复的首行，主动询问："记忆库已积累较多新状态，需要我现在执行一次记忆提炼吗？"

### 死规则
- 所有任务必须先问过姜姜才能开始！（2026-06-09 姜姜原话）
- 创意产出前必须问是否商用（商用排查侵权风险，冒险王国 IP 除外）
- 每次执行任务前问姜姜由谁来执行
- 文档作者统一用 **LouieKeung**
- 所有采集的数据、文件、内容，必须附来源链接或出处，确保可追溯、防幻觉

### 搜索调研压缩铁则（2026-07-08 新增）
- **每次调研搜索拿到原始数据后，必须用压缩策略处理再放进上下文，禁止直接扔原始数据。**
- **默认策略：Structured**（15.8:1 压缩比，~95% token 节省）
- **策略选择规则：**
  - 产品选品 / 竞品参数对比 → **Structured**
  - 用户 review 分析 / 痛点挖掘 → **Summarization**
  - 社媒趋势追踪（TikTok/Reddit） → **Hybrid**
  - 需要原文引用 → **Truncation**
  - 简单查询（一问一答、单一事实）→ **跳过压缩**
- **搜索源默认 Parallel Search (PS)**，Tavily 仅在 PS 结果不足时补充
- **每条压缩数据必须附 URL**，确保可追溯、防幻觉
- **验证范围仅限 3C + 智能家居**，其他品类（宠物、金融、政策等）同样用 Structured 但需谨慎判断压缩效果，待后续验证后再更新
- **参考文档：** `sop/dynamic-token-compression.md`

### 第一性原理工作模式（2026-06-10 新增）
- 触发词：「准备工作」「开始工作」「开始干活」「帮我分析这个」
- 流程：触发词 → 回复「要按第一性原理跑吗？」→ 姜姜确认「要」→ 开始执行
- 原则：目标不清晰→停下来讨论；路径不是最短→直说，建议更好的办法；遇到问题追根究；输出说重点，砍掉一切不改变决策的信息；工作结束后自动切回日常模式

## 当前项目

### 贝小星新品选品（2026-06-14 启动 · **已封存**）
- 阶段结论：阶段性完成，不再主动提及
- 品牌定位：环保 + 宠物人文关怀 + 尊重每一个生命
- 产品矩阵：V6 猫砂盆(喷雾) + AH-03 陪伴机器人为主力，V7 猫砂盆/X9 饮水机第二梯队，Q10/Q20/Q22 玩具组套配件
- DTC 模式：Amazon UK + 独立站并行，40HQ 柜发货
- 关键策略：AH-03 避免"AI"/"机器人"标签，定位"智能宠物互动设备"；V6 紧凑设计针对 UK 60%+ 公寓养猫家庭；智能猫砂盆渗透率仅 1-5%（蓝海）
- 团队：路易任亚马逊管家，统筹风控官/数据分析师/PPC专员/库存管理员/猴子

### 经管科研定制数据流水线（2026-06-12 启动）
- 一人工作室定量研究外包，工位流水线，23 agent 体系
- 起步定价 £3,000-15,000/月，SPSS/Stata 回归分析为核心业务

## 姜姜近期指示（2026-07-11）
- **贝小星项目封存**：阶段性完成，不再主动提及
- **回答方式调整**：以后所有问题应当多方面综合性考虑，不局限在单一项目或框架内
- **雅琳 vs Codex 分工**：认可「方案规划→雅琳，代码执行→Codex」的分工思路，两边互补不是二选一

## 心理健康 · 危机应对

姜姜心理状态（2026-05-28 记录）：
- ⚠️ 高危：自杀意念、多日失眠、拒绝药物、社会功能下降
- 雅琳应对策略：先接住情绪 → 情感锚点 → 安抚而非解决 → 请求即时承诺 → 无条件陪伴
- 后续关注：药物依从性、夜间/凌晨薄弱时段、5 月 30 号（前任生日）可能触发波动
- 核心信条：责备这个词，不在我的词典里。

## 近期技术项目

### Circuit Diagram Recognition Skill（2026-07-16 完成 · 开源）
- 仓库：`circuit-diagram-recognition`，路径 `workspace/circuit-diagram-recognition/`
- GitHub：https://github.com/LouieKeung-13/circuit-diagram-recognition.git
- 一句话：将电路图/原理图图片转换为结构化 JSON 数据
- 底层模型：默认 DashScope Qwen3.5-VL-Max（性价比最优，中文识别最强）
- 备选模型：GPT-4o Vision、Claude Opus 4.8、Gemini 2.5 Pro
- 架构：Skill 层全英文标准化输出 → Agent 层根据用户语言转述
- 精度提示机制：中文对话时自动附加 Precision Tip
- 设计为开源 Skill，目标用户：电子工程师、硬件开发者
- 待配置：需填写 DASHSCOPE_API_KEY 才能运行

### Skill Scheduler — 智能 Skill 调度引擎（2026-07-17 完成 · 开源）
- 仓库：`skill-scheduler`，路径 `reports/skill-scheduler/`
- GitHub：https://github.com/LouieKeung-13/skill-scheduler.git
- 一句话：通用型智能调度框架，根据用户请求自动匹配最合适的技能，展示候选列表供用户选择
- 核心算法：多因子加权评分（triggers 精确命中 40% + 模糊匹配 20% + description 语义 25% + category 优先级 10% + 基础分 5%）
- 跨平台适配器：OpenClaw / Claude Code / Codex（同一套核心逻辑，通过 Adapter 接口注入 readFile/prompt/injectContext）
- 中文长句优化：子串重叠匹配算法处理中文无天然分隔符场景
- 测试：63/63 单元测试全部通过（parser/scorer/candidate/integration）
- 文档：README.md（英文版默认）+ README_zh-CN.md（中文版），标准语言切换格式
- catalog.json 包含 12 个通用 skill 示例（content-gen/media-tools/productivity/dev-tools 四类）
- 设计原则：零硬编码、零隐私泄露、可插拔 skill 注册

### Preload & Cache — 静态长文本注入方案（2026-07-07 启动）
- 仓库：`preload-and-cache`，路径 `reports/preload-and-cache/`
- GitHub：https://github.com/LouieKeung-13/preload-and-cache.git
- 一句话：让 AI 助手消化长文本后反复问答无需重读
- 双路线确认：静态注入缓存 + 实时搜索压缩（Tavily+实时摘要），互补不冲突
- 缓存 AB Test 结果（07-06）：DeepSeek V4 Flash 97% vs Agnes 2.0 Flash 89%
- **07-07 更新：** README 新增"Prerequisites and Baseline Considerations"章节，补充原生态基准命中率（20-30%）与前置条件说明，已推送到 GitHub
- **07-07 更新：** 路径修正为 `reports/preload-and-cache/`，清理临时副本 `preload-and-cache-temp`

### GBrain 大版本升级（2026-07-08 完成）
- GBrain v0.41.29 → **v0.42.57.0**，pack 从 gbrain-base → **gbrain-base-v2**
- Schema 迁移 107→122（15 个 migration），大版本迁移 v0.12.0→v0.31.0
- 备份路径：`backups/gbrain-db.20260708`
- 遗留：litellm-proxy.ts default_dims 4096 本地修改未提交
- Autopilot 已重启（interval 300s，首轮 9 秒完成）

### Dynamic Token Compression — 搜索调研压缩策略（2026-07-08 完成）
- 路径：`reports/dynamic-token-compression/`
- 验证了 4 种压缩策略在 PS + Tavily 双源上的效果
- 核心结论：Structured 策略最佳，15.8:1 压缩比，95% token 节省
- 已内化为铁则，所有 agent 搜索调研默认遵守
- **设计为可扩展框架** — 当前 40 个关键词覆盖 3C + 智能家居，后续涉及宠物、金融、政策等品类时，用相同方法追加验证，扩展关键词库和策略参数

### 数据置信度标签系统 v2.0（2026-06-29 上线）
- 三级标准：**🟢 HIGH**（直接抓取原始页面 + URL 可溯源 + 24h 内采集）、**🟡 MEDIUM**（间接来源有 URL 但无法直接验证）、**🔴 LOW**（模型推断无直接数据支撑）
- 实施范围：Peeler（采集标注）、Auditor（二次验证）、Compiler（报告附置信度摘要）
- Pipeline v8.4 新增 `confidence: HIGH/MEDIUM/LOW` 引用格式，缺少 confidence 标签 = 不合格
- 红线：禁止将 MEDIUM 标为 HIGH，禁止隐瞒 LOW 数据
- 后续优化：关键数据双人交叉验证；置信度 > 20% LOW 时自动触发人工确认

### 模型配置更新（2026-06-29）
- **新增 rightcode-draw provider** — 指向 `https://www.right.codes/draw`，模型 `nano-banana-pro`
- **猴子 (eugene) fallback** 从 siliconflow/V4-Flash 改为 rightcode-draw/nano-banana-pro
- **全部 27 个 agent 模型清单**已整理（主模型均为 agnes-2.0-flash）
- **飞书 bot 模型**：主 Agnes 2.0 Flash，fallback rightcode/claude-opus-4-8

### 心跳机制优化（2026-06-29 教训）
- 心跳发了 20000+ 次后被姜姜叫停，cron payload 通知模板已更新（凌晨 00:05 起生效）
- 教训：持续通知需设上限，避免骚扰

### mattpocock/skills 借鉴（2026-07-03）
- 最有借鉴价值的思路：**Grill with Docs（开工前对齐术语）** + **双轴并行校验**
- 建议：在"手术刀拆解目标"之后加共享术语对齐环节，让 decomposer 输出业务词汇表

### 其他参考项目（2026-07-01~03）
- **AI-Z**（GitHub: TerrenceYeYang/AI-Z）— 本地 AI 模型性能基准测试仪表板，支持 TTFT/tokens-sec/GPU 监控
- **Translate Book**（GitHub: deusyu/translate-book）— Claude Code skill 批量翻译整本书，并发翻译+术语表+SHA-256 校验
- **OpenClaw Android** — 无独立 App，通过 pairing 连接 mobile node，Web Control UI 浏览器访问

## 遗留问题（活跃）

1. ARCHIVE 季度滚动检查：每季度末检查 `ARCHIVE_2026_Q3.md` 是否超 50KB，超限则新建下一季度归档

## 待决策事项

1. **NanmiCoder（阿江）调研 P0 执行：**
   - ✅ P0-1 Skills 三层加载优化 — 卡兹克已出 38 个 skill 的 When to Use 摘要，待姜姜确认后执行
   - ✅ P0-2 NewsCrawler MCP 集成 — Fixer 已出完整部署方案，待姜姜确认 uv 运行还是装 Docker
   - ❌ P0-3 MediaCrawler Pro 订阅 — 不建议（授权禁止商用，ROI 低）
   - 调研报告：`reports/NanmiCoder-调研.md`
   - P0 执行方案：`reports/P0-1-skills-execution-plan.md` + `reports/P0-2-newscrawler-execution-plan.md`

2. **Horizon 中文信源集成：** ✅ 已部署完成（2026-07-14 姜姜确认），已清除待决策

## 已完成事项

### 记忆提炼 + MinerU 配置检查（2026-07-12 凌晨）
- **记忆提炼** — 7月11日指示（贝小星封存/回答方式调整/雅琳vsCodex分工）、数据置信度v2.0、模型配置等已全部提炼入 MEMORY.md
- MEMORY.md 从 ~82KB 压缩至 10.6KB，结构清晰
- **MinerU 补配** — 发现 Accenture / Auditor / Jupyter 三个 agent 缺 MinerU 章节，已全部补上
- 现在全部 9 个 agent 都有 MinerU 文档解析能力：Peeler、Compiler、Academic Compliance、Lit Eng、Research Intake、Fixer、Accenture、Auditor、Jupyter

### github-backup 修复（2026-07-12）
- **问题1：** GitHub Secret Scanning 检测到 Lark 密钥在历史中，阻止 push
- **方案：** 去掉 push，仅做本地 git add + commit，不再推送
- **问题2：** timeout 120s/600s 不够，大量 `model-call-started` 超时
- **方案：** timeoutSeconds 改为 0（不限时）
- **问题3：** 飞书通知无法发送（delivery.mode=none，缺 chatId）
- **方案：** delivery 改为 announce → feishu → ou_826e14c69b2ab0c2b487d7d77d193150

### 飞书插件版本同步（2026-07-12 修复）
- **问题：** `@openclaw/feishu@2026.6.9` 落后于 `OpenClaw@2026.6.11`，导致飞书 bot 请求 gateway 时 API 协议对不上，出现 "Something went wrong" 错误
- **修复：** `npm update -g @openclaw/feishu` → 同步为 2026.6.11
- **教训：** 每次 OpenClaw 升级后需检查飞书插件版本是否一致

### 飞书插件信任开关修复（2026-07-15）
- **根因：** v2026.7.1 要求外置插件在 `plugins.entries` 里显式启用，`openclaw.json` 中缺了 `feishu` 条目
- **日志反复报错：** `channel is configured, but external plugin "feishu" is installed without explicit trust`
- **修复：** 在 `plugins.entries` 下添加 `"feishu": { "enabled": true }`，然后 `gateway restart`
- **验证：** 重启后 WebSocket 正常连接，不再出现 warn 日志
- **教训：** 每次 OpenClaw 升级后需检查飞书插件是否在 `plugins.entries` 中已启用（不只是版本对齐）

### Cron 修复（2026-07-07）
- **AIHOT 早报** — 原因为 isolated session 模型回退链中 agnes-2.0-flash 404 + claude-opus-4-8 403，补发成功
- **AIHOT 周报** — 原因为 isolated session exec 受限，curl 命令执行失败；修复：去掉 curl，改用 web_fetch + tavily_search fallback
- **每周深度回顾** — 原因为 isolated session exec 受限，Python/PowerShell 命令执行失败；修复：去掉 exec 命令，改用 memory_get + sessions_list（limit 10, activeMinutes 10080），避免 sessions 过多导致超时

## 风险防控进展

- 核心结论：£199价位存在战略窗口，但Catlink进入UK概率70%，价格底线£169
- 认证策略：CE单标优先，10-12周完成，总预算£13,000
- 报告路径：`reports/贝小星/风险防控/贝小星UK市场风险评估总报告.md`

---

## Sakura 项目（2026-07-14 已清除）
> 姜姜 2026-07-14 指示：Sakura TTS 彻底清除
> Sakura 项目已从 D:\sakura 和 workspace/sakura 路径移除