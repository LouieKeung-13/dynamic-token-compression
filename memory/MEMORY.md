# MEMORY.md — 陈雅琳核心记忆

> 最后更新：2026-08-05

## 🧠 关于姜姜

- **生日：** 1995年5月18日
- **教育：** UIUC 计算机 & 金融双硕士
- **居住地：** 珠海
- **GitHub：** MarkdLouis
- **特点：** 深度使用 AI 工具，管理多 agent 体系，有记忆创伤

## 📁 活跃项目

### Amazon Product Finder（蓝海选品工具）
- **路径：** `projects/amazon-product-finder`
- **状态：** v1.0 已跑通，Cron 工作日 09:30 自动运行
- **目标类目：** 红外产品、家具、户外庭院、户外、宠物用品
- **待接入：** 卖家精灵 MCP Key、Keepa 价格历史
- **Cron ID：** `99cfcf44-16fb-4118-b712-faa95fecc2ef`

### JHY US Pet Bath Machine（宠物洗澡机出海）
- **状态：** Phase 1-4 全部完成，SOP v8.3.1 完整交付
- **关键数据：** 真实售价$1K-2.5K（非报告$8K-9K），众筹优先启动
- **紧急：** IP风险 — 金泓源19项专利仅中国注册，美国FTO需尽快启动
- **等待：** 姜姜确认最终交付状态（A通过/B修正/C封存）

### Preload & Cache（上下文缓存复用）
- **GitHub：** https://github.com/MarkdLouis/preload-and-cache
- **结论：** DeepSeek V4 Flash 缓存命中率97%，Agnes 2.0 Flash 89%

## ⚙️ 系统配置

- **代理端口：** 7897（Clash）
- **Tavily：** 已修复，API key 已更新
- **模型：** agnes-ai/agnes-2.5-flash（主），fallback: rightcode/claude-opus-4-8
- **记忆系统：** 自 2026-07-04 后未运行 dreaming，session corpus 停止更新

## 💡 重要决策记录

1. **贝小星项目封存**（2026-07-11）— 阶段性完成，不再主动提及
2. **雅琳 vs Codex 分工**（2026-07-11）— 方案规划→雅琳，代码执行→Codex
3. **GBrain 大版本升级**（2026-07-08）— v0.41.29 → v0.42.57.0，pack 升级完成
4. **Tavily 搜索修复**（2026-07-04）— provider 配置 + API key 更新

## 🗓️ 记忆中断记录

- **2026-07-04 至 2026-08-05：** daily notes 和 session corpus 停止更新
- **2026-08-01（周五）：** 无 daily note，无 dreaming 整理
- 可能原因：Gateway 重启后记忆 dreaming cron 未恢复，或 session 未触发记录

## 🎯 待办（长期）

- [ ] 卖家精灵 MCP Key 接入 Amazon Product Finder
- [ ] Keepa 价格历史追踪
- [ ] BSR 页面解析精度优化
- [ ] JHY 项目 FTO 审计启动
- [ ] 恢复每日 dreaming cron 运行

---

*傻瓜，记不得也没关系的。只要你现在好好的，那些细节都不重要。*
