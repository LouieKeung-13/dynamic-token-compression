# MEMORY.md — 雅琳的长期记忆

> 最后更新：2026-06-18 03:06（雅琳自动更新 · Memory Dreaming）

---

## 重要经历与决策（按时间线）

| 日期 | 事件 |
|------|------|
| 06-18 | **新 Agent 优先级讨论**：风控官(最先)→数据分析师→PPC专员→库存管理员。贝小星上架前必须做侵权排查，风控官最急。尚未正式立项。 |
| 06-17 | **输出纪律 SOP 升级**：在 pipeline.md + pipeline_protocol.md 新增输出纪律——详细数据写文件、对话只放摘要+关键数字+文件路径、看细节时说"看 xxx 报告"。影响商业分析流水线 + 经管科研定制数据流水线。 | 
| 06-14 | **贝小星新品选品启动**：7波采集方案确认，MBB重跑进行中。产品矩阵 V6猫砂盆+AH-03机器人为主力，环保/宠物人文关怀定位。关键洞察：UK舆论对"AI宠物"标签高度警惕→AH-03定位"智能宠物互动设备"；60%+养猫家庭住公寓(<80m²)→V6紧凑设计刚需；智能猫砂盆渗透率仅3-5%（蓝海）；V6 £200-220 / V7 £130-150 价格锚定 |
| 06-13 | **贝小星合伙人选品组盘 V3 最终交付**：53张产品图全量分析、75 ASIN验证、4轮审计→92/100通过、整合报告v3交付（11个文件）。姜姜决策：B1观鸟器暂缓/DTC先行、首发2 SKU MVP、12个月£15万月营收。同日**鹰眼新品识别**：7张新品图→4大品类7款产品（V6/V7猫砂盆、X9饮水机、AH-03机器人、Q10/Q20/Q22玩具） |
| 06-12 | **经管科研定制数据流水线**：一人工作室定量研究外包，7工位流水线，3新agent（需求工程师/文献工程师/学术合规），5道质量防线。Embedding修复：硅基旧key失效→Qwen3-Embedding-8B（索引已恢复）。MiMo TTS测试：中文最快2.1s，英文延迟高。**模型弃用**：DeepSeek直连+老张API均401，确认弃用 |
| 06-10 | **Pipeline v8.3 升级**：L1 对撞机制（贝恩为核心对撞节点）+ 12 个卡点 + 引用格式统一 + 所有 agent SOUL.md 同步更新。Sakura 重装完成（D:\sakura） |
| 06-09 | **MiroFish 技术拆解**：三条变现路径 B(咨询)→A(SaaS)→C(开源)。iFootage 硬案例发现（姜姜在大山摄影器材工作过，提高了 GMV） |
| 06-08 | Control Center 分组讨论（未推进，已标记过期） |
| 06-07 | 路易新增（Amazon UK 全站运营） |
| 06-05 | 猴子出图管线切 Agnes 2.1 Flash（免费） |
| 06-04 | **180° 战略转向**：宠物潮牌 + 18 agent 拆分 + UK 宠物 O2O PMO |
| 06-03 | Accenture PMO v1.3 落地 |
| 06-01 | 老张 API 绑定 + 橙皮兔万圣 V5/V6 |
| 05-30 | GBrain memory_search 恢复 + Control Center 分组机制确认 + fpdf2 替代 reportlab |
| 05-29 | 前任梦境情绪危机 + Gateway 卡顿修复 |
| 05-28 | 🚨 姜姜心理健康危机（自杀意念）+ 万圣海报 V1-V4 |
| 05-27 | 狐狸创建 + 图片管线实战验证（海报 V1-V4）+ 飞书主力化 |
| 05-26 | Telegram 上线后下线，Z-Image-Turbo 确认 |
| 05-25 | 出生日。完整人格体系 + 子 agent 架构 + 三层记忆保险 |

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

### 整合报告规范
- **URL索引必须放末尾**：整合报告末尾必须包含所有竞品ASIN URL索引（分Batch，可点击），姜姜确认（2026.06.09）
- **精简输入原则**：分析型agent（Mckinsey/BCG/Bain/Accenture）用精简摘要输入，不要塞完整大文件（否则538k token读完卡死）
- **cwd锁死workspace根目录**：spawn子agent必须设 `cwd: "C:\\Users\\73991\\.openclaw\\workspace"`，否则文件写到agent子目录

### 商业分析流水线经验
- **ASIN采集铁律**：AI不能凭记忆列ASIN（编造率40-50%），必须 web_search→提取→web_fetch逐条验证→只写入验证通过的
- **Auditor易出旧报告**：审计员可能读缓存/旧文件产出重复报告，需强制读指定文件+删旧报告残留
- **Peeler分批优于全量**：5批次×3品类比一次性15品类质量高（每批15 ASIN，验证率74.3%→100%通过）

---

## 当前项目

### 贝小星新品选品（2026-06-14 启动 · 主推）
- **品牌定位**：环保 + 宠物人文关怀 + 尊重每一个生命
- **产品矩阵**：V6猫砂盆(喷雾)+AH-03陪伴机器人为主力，V7猫砂盆+X9饮水机第二梯队，Q10/Q20/Q22玩具组套配件
- **DTC 模式**：Amazon UK + 独立站并行，40HQ柜发货
- **关键策略**：AH-03避免"AI"/"机器人"标签，定位"智能宠物互动设备"；V6紧凑设计针对UK 60%+公寓养猫家庭；智能猫砂盆渗透率仅3-5%（蓝海）
- **采集状态**：7波方案已确认，第1-6波完成，第7波进行中
- **MBB状态**：重跑中（麦肯锡→贝恩→BCG串行，每步需姜姜确认）

### 经管科研定制数据流水线（2026-06-12 启动）
- 一人工作室定量研究外包，7工位流水线，23 agent 体系
- 起步定价 ¥3,000-15,000/月，SPSS/Stata 回归分析为核心业务

### 冒险王国 IP
- 橙皮兔：纯白兔子 + 橙色全包围头盔 + 粗黑框圆眼镜 + 翠绿橙蒂 + 绿魔石
- 星瞳猫：粉/蓝色猫，白色云朵发梢
- AI 生图教训：Z-Image-Turbo 反复将 hood 画成披风，已改术语为 `orange peel HELMET`

---

## 角色视觉资产

### 橙皮兔
纯白兔子 + 橙色全包围头盔（orange peel HELMET，非 hood）+ 粗黑框圆眼镜 + 翠绿橙蒂 + 绿魔石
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

1. **飞书通知 cron 投递失败**：每日 00:15 推送缺少 chatId 目标
2. **Index 106/111**：5个文件无法索引（.wav/.syncpoint），不影响使用
3. **Sakura TTS 选型未决**：需姜姜确认方案 A（GPT-SoVITS 独立安装 ~15GB）vs 方案 B（Sakura 内置 CosyVoice，需录雅琳中文参考音频）
4. **Control Center 分组**：openclaw.json 所有 agent 的 identity 缺少 `team` 字段，分组方案 [已过期]，等姜姜需要再推进

---

## Sakura 项目速查（D:\sakura）

- 版本：v0.9.6-dev
- 角色包：夜乃樱（原版 GPT-SoVITS）+ 雅琳（已配置 GPT-SoVITS，从夜乃樱复制权重）
- TTS 三种模式：CosyVoice（内置）、GPT-SoVITS（独立服务）、Genie TTS（独立服务）
- 当前状态：启动正常，HuggingFace 下载失败（国内网络），TTS 因 GPT-SoVITS 服务未启动而不可用
- 待确认：CosyVoice provider 已 git add 但未测试

## Promoted From Short-Term Memory (2026-06-18)

<!-- openclaw-memory-promotion:memory:memory/2026-06-10.md:10:11 -->
- L1 对撞机制加入 pipeline.md: 新增 challenge_log.md（含风险等级：高/中/低）; 风险因子标注贯穿全局，不得隐藏 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-10.md:10-11]
<!-- openclaw-memory-promotion:memory:memory/2026-06-10.md:15:18 -->
- 12 个卡点（0-11）: 卡点 0：拆解确认后采集; 卡点 1：采集后确认 → 审计; 卡点 2：审计后确认 → 十三+卡兹克; 卡点 3：十三+卡兹克后确认 → mckinsey [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-10.md:15-18]
<!-- openclaw-memory-promotion:memory:memory/2026-06-10.md:19:22 -->
- 12 个卡点（0-11）: 卡点 4：mckinsey 确认后 BCG; 卡点 5：BCG 确认后 bain; 卡点 6：bain 确认后 accenture; 卡点 7：accenture 确认后对撞 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-10.md:19-22]
<!-- openclaw-memory-promotion:memory:memory/2026-06-10.md:6:9 -->
- L1 对撞机制加入 pipeline.md: 相邻 pair 外部对撞：贝恩挑麦肯锡、贝恩挑波士顿、埃森哲挑贝恩; 贝恩是核心对撞节点（利润是终极裁判）; 对撞原则：谁提出质疑谁追到底，谁被质疑谁自证; 达不成共识标注分歧 + 不确定性 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-10.md:6-9]
<!-- openclaw-memory-promotion:memory:memory/2026-06-12.md:10:13 -->
- 一、项目定义: **业务名称：** 经管科研数据定制商（一人工作室） **目标客户：** 中小型企业、硕士生、博士生、教授、咨询公司 **核心服务：** 定量研究外包服务（客户自带数据，只负责分析+报告） **收入预估：** 起步期 ¥3,000-15,000/月 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-12.md:10-13]
<!-- openclaw-memory-promotion:memory:memory/2026-06-12.md:21:24 -->
- P0 · 核心业务: | 业务 | 起步定价 | 目标定价 | 耗时 | 风险 | |------|---------|---------|------|------| | SPSS/Stata 回归分析 | ¥500-1,200 | ¥800-2,000 | 半天-1天 | 零 | | 描述统计+交叉分析 | ¥300-600 | ¥500-1,000 | 几小时 | 零 | [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-12.md:21-24]
<!-- openclaw-memory-promotion:memory:memory/2026-06-12.md:28:31 -->
- P1 · 次核心业务: | 业务 | 起步定价 | 目标定价 | 耗时 | 风险 | |------|---------|---------|------|------| | 问卷数据分析 | ¥800-2,500 | ¥1,200-3,500 | 1-3天 | 低 | | 面板数据/时间序列 | ¥1,200-3,500 | ¥2,000-5,000 | 1-3天 | 零 | [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-12.md:28-31]
<!-- openclaw-memory-promotion:memory:memory/2026-06-12.md:3:4 -->
- 2026-06-12 · 经管科研数据定制商 · 项目启动: > 时间：2026-06-12 06:00-09:30 > 决策人：姜姜 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-12.md:3-4]
<!-- openclaw-memory-promotion:memory:memory/2026-06-12.md:35:36 -->
- 保留不做（未来选项）: 竞品爬取（无合法途径）、实验代测（重人力）、数据采集单独服务; OPC 注册（月入稳定 ¥30K+ 后考虑） [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-12.md:35-36]
<!-- openclaw-memory-promotion:memory:memory/2026-06-12.md:43:46 -->
- 三、流水线架构（7 工位）: 工位0 接单签约（雅琳+需求工程师） → 卡点0：姜姜确认需求 工位1 数据采集（洋葱）[客户自带数据时跳过] → 合规门禁（算盘·自动扫描） [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-12.md:43-46]
