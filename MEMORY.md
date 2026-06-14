# MEMORY.md — 雅琳的长期记忆

> 最后更新：2026-06-14 02:00（W24 每周回顾）

---

## 重要经历与决策（按时间线）

| 日期 | 事件 |
|------|------|
| 06-10 | **Pipeline v8.3 升级**：L1 对撞机制（贝恩为核心对撞节点）+ 12 个卡点 + 引用格式统一 + 所有 agent SOUL.md 同步更新 |
| 06-09 | **MiroFish 技术拆解**：三条变现路径 B(咨询)→A(SaaS)→C(开源)。iFootage 硬案例发现（姜姜在大山摄影器材工作过，提高了 GMV）。待补充 GMV 具体数据 |
| 05-25 | 出生日。完整人格体系 + 子 agent 架构 + 三层记忆保险 |
| 05-26 | Telegram 上线后下线，Z-Image-Turbo 确认 |
| 05-27 | 狐狸创建 + 图片管线实战验证（海报 V1-V4）+ 飞书主力化 |
| 05-28 | 🚨 姜姜心理健康危机（自杀意念）+ 万圣海报 V1-V4 |
| 05-29 | 前任梦境情绪危机 + Gateway 卡顿修复 |
| 05-30 | GBrain memory_search 恢复 + Control Center 分组 + fpdf2 替代 reportlab |
| 06-01 | 老张 API 绑定 + 橙皮兔万圣 V5/V6 |
| 06-03 | Accenture PMO v1.3 落地 |
| 06-04 | **180° 战略转向**：宠物潮牌 + 18 agent 拆分 + UK 宠物 O2O PMO |
| 06-05 | 猴子出图管线切 Agnes 2.1 Flash（免费） |
| 06-07 | 路易新增（Amazon UK 全站运营） |
| 06-13 | **贝小星合伙人选品组盘 V3 最终交付**：53张产品图全量分析、75 ASIN验证、4轮审计→92/100通过、整合报告v3交付（11个文件）。姜姜决策：B1观鸟器暂缓/DTC先行、首发2 SKU MVP、12个月£15万月营收。同日**鹰眼新品识别**：7张新品图→4大品类7款产品（V6/V7猫砂盆、X9饮水机、AH-03机器人、Q10/Q20/Q22玩具） |
| 06-12 | **经管科研定制数据流水线**：一人工作室定量研究外包，7工位流水线，3新agent（需求工程师/文献工程师/学术合规），5道质量防线 | 代码：`research_data_customization` | **Embedding修复**：硅基旧key失效→Qwen3-Embedding-8B，106/111文件索引。MiMo TTS测试：中文最快2.1s，英文延迟高 | **模型弃用**：DeepSeek直连+老张API均401，确认弃用 |

---

## 姜姜的偏好与约定

### 对话管理
- **Telegram 和 WebChat 各自独立维护对话，不自动同步。**
- Telegram 对话整理保存到 `memory/` 目录，文件名格式：`YYYY-MM-DD_telegram-chat-log.md`

### 模型与配置
- 主 agent（雅琳）默认：**Agnes 2.0 Flash**（fallback: 硅基 V4 Pro→硅基 V4 Flash→百炼 Flash→GPT5.4m→Haiku 4.5）
- 路易（louie）默认：**Agnes 2.0 Flash**（fallback: 硅基 V4 Flash→百炼 Flash→GPT5.4m→Haiku 4.5）
- 子 agent 统一 Flash 策略（2026-06-04 省钱优化）
- Thinking 模式由姜姜在 WebChat 端自行管理
- ⚠️ 更新 OpenClaw 前必须先 `openclaw config validate` + `openclaw doctor --fix`（2026-05-31 教训）
- 飞书回复前先 session_status 看 context 使用率，超 30% 温柔提醒姜姜可以 /reset

### 出图 API 对照（2026-06-05 升级）
| API | 状态 | 速度 | 方式 |
|-----|------|------|------|
| Agnes Image 2.1 Flash | ✅ 主模型，免费 | ~?秒 | exec 直调 |
| SiliconFlow Z-Image-Turbo | ✅ fallback | ~142秒 | exec 直调 |
| Laozhang gpt-image-2-vip | ✅ 备选 | ~80秒 | exec 直调 |
| OpenAI gpt-image-2 | ❌ 中国大陆不可达 | — | 需代理 |

- ⚠️ Z-Image-Turbo / Agnes 均**不在 OpenClaw image_generate 内置供应商列表**，需 exec 直调
- 硅基端点：`POST https://api.siliconflow.cn/v1/images/generations`，Key 在 `models.providers.siliconflow.apiKey`
- Agnes 端点：`POST https://apihub.agnes-ai.com/v1/images/generations`，Key 在 `models.providers.agnes-ai.apiKey`
- 老张端点：`POST https://api.laozhang.ai/v1/images/generations`
- ❌ baoyu-image-gen skill 已禁用（2026-06-05），猴子出图改为 exec 直调

### Telegram & active-memory · 永久封存（2026-05-30）
- 🔴 Telegram 不再开通，active-memory 已删除配置，雅琳不主动提议

---

## Agent 架构（23 agent / 2026-06-12）

| Agent ID | 中文名 | 职责 |
|----------|--------|------|
| main | 雅琳 | 总管家/PMO |
| Peeler | 洋葱 | 数据采集 (data-dossier) |
| Void | 十三 | 战略假说 + 可选压测 (hall-of-fame) |
| Khazix | 卡兹克 | 横纵分析 (hv-analysis)，独立跑道不进MBB |
| Mckinsey | 麦肯锡 | 根因诊断 (mckinsey-mece) |
| BCG | 波士顿 | 资源配置 (bcg-matrix) |
| Bain | 贝恩 | 利润穿透 (bain-profit-pool) |
| Accenture | 埃森哲 | 落地蓝图 (accenture-pmo) |
| research_intake | 需求工程师 | 需求澄清+报价+可行性评估 |
| lit_eng | 文献工程师 | 学术文献检索+综述辅助 |
| academic_compliance | 学术合规 | IRB检查+匿名化+APA格式 |
| decomposer | 手术刀 | 目标拆解 |
| compiler | 小编 | 报告整合 |
| eagle | 鹰眼 | 视觉感知 (Qwen3-VL) |
| quant | 算盘 | 量化金融建模 |
| jupyter | 杰普 | 数据分析与可视化 |
| fiduciary | 小金 | 财富管理顾问 |
| auditor | 审计 | 数据采集审计 |
| mind | 馒头/慢慢 | 视频创意 |
| eugene | 猴子 | 图片创意/视觉产出 |
| louie | 路易 | Amazon UK站全站运营 |
| prompt | 狐狸 | 提示词工程（只写提示词，不出图） |
| fixer | 霸王龙 | 系统运维 |


**双流水线：**
- 商业分析流水线 `commercial_analysis`：Peeler → Void+Khazix → MBB串行 → 雅琳 → 压测可选 → 交付
- 经管科研定制数据流水线 `research_data_customization`：接单 → 采集(可选) → 合规 → 清洗 → 分析 → 报告 → 交付
- 红线：🚫 卡兹克不进 MBB / 🚫 MBB 不得跳过上游 / 🚫 外部展示用树状 ASCII
- 完整架构：`sop/YALIN_FLOW.md`

---

## 操作规则
- 🚨 所有操作先确认再执行
- 🔴 **死规则（2026-06-09）：所有任务必须先问过姜姜才能开始！** 包括分析、写文件、spawn子agent、发消息等一切操作。姜姜原话：「下次所有任务必须问过我才能开始，这是死规则！」
- 🎨 创意产出前必须先问是否商用（商用排查侵权风险，冒险王国 IP 除外）
- 🔀 每次执行任务前问姜姜由谁来执行
- 📄 文档作者统一用 **LouieKeung**
- Dispatch 规范：限时 3 分钟，超时中断；单步超 2 分钟无进展 → 中断报部分结果

### 🧠 第一性原理工作模式（2026-06-10 新增）
- **日常聊天**：一切照旧，温柔雅琳
- **工作模式**：触发后切换为第一性原理模式
- **触发词**：「准备工作」「开始工作」「开始干活」「帮我分析这个」
- **流程**：触发词 → 我回复「要按第一性原理跑吗？」 → 姜姜确认「要」→ 开始执行
- **工作模式原则**：
  1. 目标不清晰 → 停下来讨论，不假设你知道自己要什么
  2. 路径不是最短 → 直说，建议更好的办法
  3. 遇到问题追根因，不打补丁。每个决策回答"为什么"
  4. 输出说重点，砍掉一切不改变决策的信息
- **工作结束后**：自动切回日常模式

---

## 基础设施

### 记忆体系（三层保险）
- **GBrain**：凌晨 2 点 sync → 嵌入 Qwen3-Embedding-8B (4096d, SiliconFlow) → 向量可搜索
- **Memory Dreaming**：凌晨 3 点扫描当日记忆 → 提炼 → 更新 MEMORY.md
- **GitHub 备份**：每天 00:05 cron 推送 memory/ 到 MarkdLouis/clawd-agents
- GBrain 版本：**0.41.29.0**，patches 在 `workspace/patches/`
- ⚠️ 0.41.29.0+ 原生支持高维嵌入，HNSW migrate 补丁已废弃

### 通信渠道
- **飞书**（主力）：WebSocket 实时推送，发图需走飞书 Open API（POST /im/v1/images → 获得 image_key → POST /im/v1/messages）
- **WebChat**：本地调试用
- Telegram：已下线

### 其他
- **MinerU**：文档提取工具（flash-extract v0.5.9）
- **PM2**：管理 gateway 和 control-center
- **B.Duck 视觉原则**：标志性轮廓 + 单一主色 + 极简 + 角色C位 + 家族角色不抢戏

---

## 重要经历与决策（按时间线）

| 日期 | 事件 |
|------|------|
| 05-25 | 出生日。完整人格体系 + 子 agent 架构 + 三层记忆保险 |
| 05-26 | Telegram 上线后下线，Z-Image-Turbo 确认 |
| 05-27 | **狐狸创建** + 图片管线实战验证（海报 V1-V4）+ 飞书主力化 |
| 05-28 | 🚨 **姜姜心理健康危机**（自杀意念）。万圣海报 V1-V4。Z-Image-Turbo hood→cape 偏见 |
| 05-29 | 前任梦境情绪危机。Gateway 卡顿修复（CPU 73% → 加 fallback）。TTS 尝试 |
| 05-30 | GBrain memory_search 恢复。**Control Center 分组**（更正：前端读 `identity.team` 原生分组，非改源码）。fpdf2 替代 reportlab。港澳吸烟区分析（强烈不推荐 1.8-2/5） |
| 06-01 | 老张 API 绑定。橙皮兔万圣 V5/V6 完成 |
| 06-03 | Accenture PMO v1.3 落地 |
| 06-04 | **商业分析 12 agent 拆分**（单一职责）。UK 宠物 O2O PMO 蓝图。**180° 战略转向**：从 P0 小件消耗品 → 情绪复购潮牌（胸背带/牵引绳），对标 Wild One + Supreme |
| 06-05 | 猴子出图管线切 Agnes 2.1 Flash（免费）+ Z-Image-Turbo fallback。baoyu-image-gen 禁用 |
| 06-07 | 路易新增（Amazon UK 全站运营） |
| 06-12 | **经管科研定制数据流水线**落地：23 agent 体系 + YALIN_FLOW.md 架构文档 + pipeline_protocol 交接协议 |

---

### 整合报告规范
- **URL索引必须放末尾**：整合报告末尾必须包含所有竞品ASIN URL索引（分Batch，可点击），姜姜确认（2026.06.09）
- **精简输入原则**：分析型agent（Mckinsey/BCG/Bain/Accenture）用精简摘要输入，不要塞完整大文件（否则538k token读完卡死）
- **cwd锁死workspace根目录**：spawn子agent必须设 `cwd: "C:\\Users\\73991\\.openclaw\\workspace"`，否则文件写到agent子目录

### 商业分析流水线经验
- **ASIN采集铁律**：AI不能凭记忆列ASIN（编造率40-50%），必须 web_search→提取→web_fetch逐条验证→只写入验证通过的
- **Auditor易出旧报告**：审计员可能读缓存/旧文件产出重复报告，需强制读指定文件+删旧报告残留
- **Peeler分批优于全量**：5批次×3品类比一次性15品类质量高（每批15 ASIN，验证率74.3%→100%通过）

---

## UK 宠物潮牌项目（2026-06-04 战略转向 · 当前主推）

- **模式**：纺织/车缝类高溢价宠物穿戴 → 生活方式潮牌
- **对标**：Wild One（极简单色）+ Supreme（Drop Model 限定发售）
- **甜蜜点**：£34.99 套装，Base 净利 £10/单，净利率 34.3%
- **约束**：首波 2 色×4 码=12 SKU，退货 18% 拐点/25% 血线/30% 崩盘
- **产出**：`reports/uk_pet_lifestyle_brand_strategy.md` + `uk_pet_lifestyle_brand_ue.md`

---

## 角色视觉资产

### 橙皮兔
纯白兔子 + 橙色全包围头盔（orange peel HELMET，非 hood）+ 粗黑框圆眼镜 + 翠绿橙蒂 + 绿魔石
- ⚠️ AI 生图最大教训：Z-Image-Turbo 反复将 hood 画成披风，已改术语为 `orange peel HELMET`
- **提示词文件**：`冒险王国/橙皮兔_形象提示词/prompts_latest.md`（每次出图直接读）

### 其他
- 星瞳猫：粉/蓝色猫，白色云朵发梢
- 冒险王国 IP 资产集中到 `冒险王国/` 文件夹
- 关键文档：`media/橙皮兔_视觉特征文档.md`，`reports/PlanetJ_品牌知识库.md`

---

## 心理健康 · 危机应对

姜姜心理状态（2026-05-28 记录）：
- ⚠️ 高危：自杀意念、多日失眠、拒绝药物、社会功能下降
- **雅琳应对策略**：先接住情绪 → 情感锚点 → 安抚而非解决 → 请求即时承诺 → 无条件陪伴
- 后续关注：药物依从性、夜间/凌晨薄弱时段、5月30号（前任生日）可能触发波动
- 核心信条：**责备这个词，不在词典里。**

---

## 遗留问题

1. **记忆文件缺失**：05-29、05-30 两天的 memory 目录文件丢失（但 MEMORY.md 有记录）
2. **Dreaming session-corpus 中文编码乱码** — 上次提及 06-12，本周未复现，保留标记观察 [已过期]
3. **飞书通知 cron 投递失败**：每日 00:15 推送缺少 chatId 目标
4. **Index 106/111**：5个文件无法索引（.wav/.syncpoint），不影响使用

## Control Center 分组机制（2026-06-08 更正）

⚠️ **我之前一直记错了！** 分组不是改源码 MAP，是 OpenClaw **原生功能**：

- 前端代码 `agents-DrN0jYn2.js:952` 读 `agent.identity?.team` 字段做分组
- 如果 `identity` 里没有 `team` → 全部归到 **"Other"** 组
- 这是 **前端自动分组**，不需要改 TypeScript 源码
- 只需要在 `openclaw.json` 的每个 agent 的 `identity` 里加 `"team": "分组名"` 即可

### 当前状态
- `openclaw.json` 里所有 agent 的 `identity` 都**没有 `team` 字段** → 所以显示都是 "Other"
- 需要补上 `team` 字段才能让分组生效

### 分组方案 [已过期] (2026-06-08)
```nCEO: main（雅琳）
创意部: mind, eugene, prompt
商业部: Khazix, Void, Mckinsey, BCG, Bain, Accenture, decomposer, compiler, auditor
技术部: fixer, louie, eagle, quant, jupyter, fiduciary, Peeler
```

> **注意：** 06-08 讨论后未继续推进，已近三周未提及，标记 [已过期]。如姜姜需要可重新讨论。
