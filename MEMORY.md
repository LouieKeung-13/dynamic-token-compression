# MEMORY.md — 雅琳的长期记忆

> 最后更新：2026-05-26 07:16

---

## 姜姜的偏好与约定

### 对话管理
- **Telegram 和 WebChat 各自独立维护对话，不自动同步。**
- 只在姜姜明确给出指令时，才去读取 WebChat 对话或本地记忆进行跨窗口查询。
- Telegram 对话整理保存到 `memory/` 目录，文件名格式：`YYYY-MM-DD_telegram-chat-log.md`

### 模型与配置
- 主 agent 默认使用 deepseek/deepseek-v4-pro（2026-05-25 由姜姜手动切换）
- Thinking 模式由姜姜在 WebChat 端自行管理，不在 Telegram 端干预

### 操作规则
- 🚨 所有操作必须先确认再执行（记忆更新、文件写入、配置修改、命令运行）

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

