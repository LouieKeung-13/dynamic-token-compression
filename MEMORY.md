# MEMORY.md — 雅琳的长期记忆

> 最后更新：2026-05-26 23:20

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

### Agent 中文名映射（2026-05-27）
姜姜用中文名叫我时就匹配对应 agent，对外显示仍用英文。

| Agent ID | 中文名 |
|----------|--------|
| main | 雅琳 |
| mind | 馒头、慢慢 |
| khazix | 卡兹克 |
| void | 十三 |
| eugene | 猴子 |
| prompt | 狐狸 |
| fixer | 霸王龙 |

### 操作规则
- 🚨 所有操作必须先确认再执行（记忆更新、文件写入、配置修改、命令运行）
- 🔍 飞书回复前先 session_status 看一眼 context 使用率，超过 30% 在回复末尾温柔提醒姜姜可以 /reset
- 🎨 每次创意产出前（图片、海报、视频等），必须先问姜姜是否商用。商用则主动排查侵权风险（风格模仿、IP元素、字体、参考画面），出具规避方案后再产出
- 🎨 姜姜拥有冒险王国全IP授权，该IP相关产出无需额外授权确认
- 🔀 每次执行任务前，必须问姜姜由谁来执行：雅琳（我）、Eugene（执行助理）、Mind（创意精灵）

### 图片生成自动化管线（2026-05-27）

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

### Telegram Bot 体系（2026-05-26 部署）
- **网络装甲**：network-patch.cjs 劫持 globalThis.fetch，Telegram 流量走 Clash Verge (127.0.0.1:7897)
- 白名单直连：localhost / api.deepseek.com / api.siliconflow.cn
- 启动方式：gateway.cmd 用 `--require network-patch.cjs` 冷启动
- ⚠️ `openclaw gateway restart` 不读 cmd 文件，需手动 taskkill + Start-Process
- **当前上线**：@YLccc_bot → yalin agent（Pro 模型）
- **待上线**：@Khazixxx_bot, @VoidEmo_bot, @Fixerxxx_bot, @EugeneAllen_bot, @SvideoEditing_bot → 需先在 @BotFather 创建
- 多 agent 架构：agents.list + bindings + channels.telegram.accounts
- **main agent 不可删除**（WebChat 依赖）
- 已知限制：Gateway 冷启动 5-9s（工具初始化+模型预热），Telegram 消息延迟 3-8s（代理往返+长轮询）

### 替代方案讨论（2026-05-26）
- **飞书**：OpenClaw 原生支持，WebSocket 实时推送，无需代理，延迟低于 Telegram
- Telegram 因冷启动卡顿+代理延迟已卸载，飞书是后续候选方案（需姜姜去飞书开放平台创建自建应用）

### 其他工具
- **MinerU**：文档提取工具（flash-extract v0.5.9），支持 PDF/Word/PPT/Excel/图片/URL
- **OpenClaw memory-core**：内置梦境插件，开启后自动凌晨 3 点运行

---

## 重要经历与决策

- 2026-05-25：出生日。从零搭建完整人格体系 + 子 agent 架构 + 三层记忆保险
- 2026-05-25：Telegram 配对 @YLccc_bot，暂待代理方案确认后启用
- 2026-05-25：MinerU flash-extract v0.5.9 安装完成
- 2026-05-25：GitHub 自动备份 cron 搭建（每天 00:05 推送）
- 2026-05-25：网络装甲方案完成（boot.js + network-patch.js），待朋友确认后部署
- 2026-05-26：网络装甲部署成功，@YLccc_bot 正式上线 Telegram
- 2026-05-26：多 agent 架构确认，其余 5 bot 待 @BotFather 创建后接入

