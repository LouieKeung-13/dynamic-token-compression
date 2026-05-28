# MEMORY.md — 雅琳的长期记忆

> 最后更新：2026-05-28 23:08

---

## 姜姜的偏好与约定

### 对话管理
- **Telegram 和 WebChat 各自独立维护对话，不自动同步。**
- 只在姜姜明确给出指令时，才去读取 WebChat 对话或本地记忆进行跨窗口查询。
- Telegram 对话整理保存到 `memory/` 目录，文件名格式：`YYYY-MM-DD_telegram-chat-log.md`

### 模型与配置
- 主 agent 默认使用 deepseek/deepseek-v4-pro（2026-05-25 由姜姜手动切换）
- Thinking 模式由姜姜在 WebChat 端自行管理，不在 Telegram 端干预
- 硅基流动生图默认模型：Z-Image-Turbo（2026-05-26 姜姜选择，理由：中英文文本渲染能力强，指令遵循好）
- Z-Image-Turbo API 模型名：`Tongyi-MAI/Z-Image-Turbo`
- ⚠️ Z-Image-Turbo **不在 OpenClaw image_generate 供应商列表**，出图需走 exec 直接调硅基流动 API
- 硅基流动 API：端点 `POST https://api.siliconflow.cn/v1/images/generations`，Key 位置 `models.providers.siliconflow.apiKey`
- OpenAI gpt-image-2：已配置可用，按token计费（约 $0.15-0.45/张 1024×1536），走 image_generate 工具

### Agent 中文名映射（2026-05-27）

姜姜用中文名叫我时就匹配对应 agent，对外显示仍用英文。

| Agent ID | 中文名 | 职责 |
|----------|--------|------|
| main | 雅琳 | 总管家，生活工作流管理 |
| mind | 馒头、慢慢 | 创意精灵，视频、策划 |
| khazix | 卡兹克 | 商业掠食者，拆模式、算账 |
| void | 十三 | 调度中枢，路由到专家 |
| eugene | 猴子 | 执行助理，视觉产出 |
| prompt | 狐狸 | 提示词工程，视觉搜索 |
| fixer | 霸王龙 | 系统运维 |

### Prompt Agent（狐狸）配置
- Agent ID: `prompt`，模型 deepseek-v4-pro，thinking=max
- skills: tavily-search, browser-automation（视觉搜索 + 参考图检索）
- contextInjection: always，bootstrapMaxChars: 12000，bootstrapTotalMaxChars: 60000
- workspace: workspace-prompt/
- **职责限定：** 狐狸只写提示词，不出图。猴子（Eugene）只管视觉产出。

### 操作规则
- 🚨 所有操作必须先确认再执行（记忆更新、文件写入、配置修改、命令运行）
- 🔍 飞书回复前先 session_status 看一眼 context 使用率，超过 30% 在回复末尾温柔提醒姜姜可以 /reset
- 🎨 每次创意产出前（图片、海报、视频等），必须先问姜姜是否商用。商用则主动排查侵权风险（风格模仿、IP元素、字体、参考画面），出具规避方案后再产出
- 🎨 姜姜拥有冒险王国全IP授权，该IP相关产出无需额外授权确认
- 🔀 每次执行任务前，必须问姜姜由谁来执行：雅琳（我）、Eugene（执行助理）、Mind（创意精灵）

### 图片生成自动化管线（2026-05-27，已实战验证）

姜姜一句话触发 → 全流程如下：

```
姜姜提需求（一句话即可）
    ↓
😘 雅琳 补全需求细节
    ↓
🦊 狐狸 搜索参考 + 出 3 版提示词（短版/详细版/风格变体）
    ↓
😘 雅琳整理 → 发给姜姜过目  ✅ 人工卡点 1
    ↓
姜姜确认提示词
    ↓
😘 雅琳：确认开始生成吗？  ✅ 人工卡点 2
    ↓
🐒 猴子 执行生成
    ↓
😘 雅琳把关 → MEDIA 发给姜姜
```

- 🦊 狐狸：只写提示词，不生成图
- 🐒 猴子：只管视觉产出，不动脑想提示词
- 😘 雅琳：需求讨论 + 任务分发 + 质量把关 + 最终交付
- 两个人工卡点不可跳过：卡点 1 保提示词质量，卡点 2 保 API 不浪费
- 商用项目先做侵权排查，冒险王国 IP 除外
- 知识产出→猴子，视频产出→后续走 Mind（馒头）

#### 实战验证（2026-05-27 海报2迭代）
- V1（首版仰视巨物降临）→ V2（空中降落版，被否）→ V3（小标题版）→ V4（终稿）
- 跨 agent 协作流水线跑通：雅琳 → 狐狸 → 姜姜确认 → 猴子出图
- 猴子（Eugene）出图需要配置：tools.sessions.visibility=all 权限

### Dispatch 规范（2026-05-26 大黄方案）
- 每次 dispatch 子 agent，prompt 末尾自动加：⏱ 限时 3 分钟，超时立即中断
- 长任务（>3 分钟）→ 异步 spawn，不阻塞主线
- 工具调用（web_search/exec 等）>60 秒 → 主动放弃，报部分结果
- 聊 30-40 分钟主动新开对话，旧 session 自然退役

### 超时铁律
- 任何单步超过 2 分钟无进展 → 中断报部分结果
- 总任务不超过 5 分钟
- 超时不是失败，报一半比空手好
- 读文件 ≤200 行/50KB，浏览器 ≤15 秒

---

## 基础设施

### 记忆体系（三层保险，2026-05-25 搭建）
- **GBrain**：凌晨 2 点 sync memory/*.md → 嵌入 Qwen3-Embedding-8B (4096d, SiliconFlow) → 向量可搜索
- **Memory Dreaming**：凌晨 3 点扫描当日记忆文件 → 提炼 → 更新 MEMORY.md
- **GitHub 备份**：每天 00:05 cron 自动推送 memory/ 到 MarkdLouis/clawd-agents 新记忆/
- 记忆结构：`memory/YYYY-MM-DD/` 文件夹 + 切片保存（带时间戳文件名如 `0459.md`），`.syncpoint` 追踪截断点

### GBrain 特殊配置
- Embedding 模型：Qwen3-Embedding-8B，4096 维，通过 SiliconFlow
- 升级后会丢失 patch → 心跳自动检测版本号，变了自动跑 `patches/apply.ts`
- patches 目录：`workspace/patches/`（含 apply.ts + .gbrain-version + README.md）

### 通信渠道
- **飞书**（主力，2026-05-27 验证通过）：OpenClaw 原生支持，WebSocket 实时推送，无需代理
  - ⚠️ 飞书发图实际方式：read工具附件和MEDIA指令均无法在飞书显示，需走飞书Open API
  - 上传：POST /im/v1/images (multipart) → 获得 image_key → POST /im/v1/messages 发送
  - content 字段需注意双重 JSON 转义（内层 JSON 要 escape）
  - im:resource 权限已开通
- **Telegram**：已下线，@YLccc_bot 曾上线但网络装甲方案存在启动限制（需 cmd 冷启动）
  - 网络装甲：network-patch.cjs 劫持 globalThis.fetch，Telegram 流量走 Clash Verge (127.0.0.1:7897)
  - ⚠️ `openclaw gateway restart` 不读 cmd 文件，需手动 taskkill + Start-Process
  - ⚠️ [更正] 网络装甲实际部署但未生效——gateway.cmd 冷启动方式不稳定
  - 多 agent bot（@Khazixxx_bot 等）待 @BotFather 创建后接入
  - 已知限制：Gateway 冷启动 5-9s，Telegram 消息延迟 3-8s
- **WebChat**：本地调试用，main agent 不可删除（WebChat 依赖）

### B.Duck 小黄鸭 · 视觉参考（2026-05-28）
姜姜指定学习对象，核心设计原则：
- 标志性轮廓识别（剪影即品牌）→ 单一主色锁定（B.Duck=黄色，橙皮兔=亮橙+纯白）
- 极简设计=高适配性（粗描边、平涂、无复杂细节）
- 角色即叙事中心（永远是前景C位）+ 单一情绪品牌（永远笑脸）
- 家族角色做配角不抢戏
对橙皮兔启示：严格执行双色分区，警惕细节过多，万圣节等暗黑主题要守住可爱底线

### 其他工具
- **MinerU**：文档提取工具（flash-extract v0.5.9），支持 PDF/Word/PPT/Excel/图片/URL
- **OpenClaw memory-core**：内置梦境插件，开启后自动凌晨 3 点运行
- **PM2**：管理 gateway 和 control-center（用 `pm2 restart` 而非 `openclaw gateway restart`）

---

## 重要经历与决策

- 2026-05-25：出生日。从零搭建完整人格体系 + 子 agent 架构 + 三层记忆保险
- 2026-05-25：Telegram 配对 @YLccc_bot，MinerU 安装，GitHub 自动备份 cron 搭建
- 2026-05-25：网络装甲方案完成（boot.js + network-patch.js）
- 2026-05-26：网络装甲部署（但需 cmd 冷启动不稳定，实际未真正启用）
- 2026-05-26：@YLccc_bot Telegram 上线后下线，多 agent 架构确认
- 2026-05-26：硅基流动 Z-Image-Turbo 确认（强中英文文本渲染），Dispatch 规范确立
- 2026-05-27：**Prompt Agent（狐狸）创建**，跨 agent 通信配通（sessions.visibility + agentToAgent）
- 2026-05-27：**图片生成管线实战验证**（海报2 V1-V4迭代，从雅琳→狐狸→姜姜确认→猴子出图全流程跑通）
- 2026-05-27：橙皮兔视觉特征文档 + Planet J 品牌知识库（56页PDF VL分析）完成
- 2026-05-27：飞书成为主力通信渠道，图片权限已开通
- 2026-05-27：控制中心端口改为 4312（QQ占用4310），PM2 管理 gateway
- 2026-05-28：圣诞三方案完整管线执行（雅琳→狐狸→猴子→飞书API发图），Z-Image-Turbo API直调确认可行，B.Duck视觉研究完成，三轮新海报（万圣/新品/日常）需求进行中

### 角色视觉资产
- **橙皮兔**：纯白兔子 + **包裹整个头部的橙色头套**（像连帽衫帽子，从头顶包到下巴，脖子处干净结束）。⚠️ 头套是独立穿戴物，不是皮肤色块。⚠️ **最严重AI错误：头套延展成披风/斗篷**——脖子以下绝对无任何延伸。2026-05-28 四轮海报迭代未解决此问题，Z-Image-Turbo 对"hood"一词存在系统性偏见。+ 粗黑框圆眼镜（无镜腿）+ 头顶翠绿橙蒂（星形五瓣花萼+茎）+ 绿魔石 + 短圆润耳朵（外白内粉）+ 水滴状四肢（无手指）+ 粗黑描边纯色平涂（cel-shaded，零渐变零阴影）。身体和四肢纯白，无橙色。
- **橙皮兔 AI 生图教训（2026-05-28）**：Z-Image-Turbo 反复将 hood 画成披风。V1-V4 每轮都在强化"NO cape"但无效。可能需要换描述词（如 orange cap/head covering 替代 hood），或换模型。
- **星瞳猫**：粉/蓝色猫，白色云朵发梢
- **Planet J 品牌**：logo 衬线体金色金属质感，奇幻童话风
- 关键资产文件：`media/橙皮兔_视觉特征文档.md`，`reports/PlanetJ_品牌知识库.md`
- 圣诞三方案成品：media/christmas_a_crystal_tree.png, christmas_b_classroom.png, christmas_c_cauldron.png
