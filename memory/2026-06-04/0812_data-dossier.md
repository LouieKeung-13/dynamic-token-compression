# 2026-06-04 雅琳日记

## data-dossier v1.0 — 反幻觉数据采集层

### 背景
姜姜发现英国宠物用品跨境报告中的数据来源不可验证——十三的 hall-of-fame 推演是纯思维实验，卡兹克的横纵分析无法确认是否实时搜索。五个 MBB skill 都没有做 web_search，数据来自模型训练记忆，幻觉风险中高。

### 创建过程
- 08:00 前后，姜姜决定建一个数据采集 skill
- 雅琳评估：GitHub awesome-openclaw-skills 上有 353 个 Search & Research skill，但三个最相关的（academic-deep-research / agent-deep-research / autonomous-research）都不匹配需求——它们做的是深度研究，不是"结构化可溯源数据卷宗"
- 决策：自己写，~100行通用 SKILL.md
- 命名：候选 data-dossier / source-trace / truth-anchor，姜姜选 `data-dossier`

### skill 设计
- **通用参数化**：接收任意 research_topic + data_dimensions + geo_focus + time_range
- **四步流程**：搜索策略生成 → web_search → web_fetch 逐条验证 → 组装数据卷宗
- **五个置信度标签**：🟢 Primary / 🟡 Industry / 🔴 Estimate / 🚫 Unavailable / ⚠️ Conflict
- **七条铁律**：每条数据必须带URL+时间戳；严禁从训练数据编造；搜索无果标🚫不编造；多源冲突⚠️并列不私裁

### 安装
- 写入：`.agents/skills/data-dossier/SKILL.md`
- 注册：skills.entries['data-dossier']={enabled:true}
- 挂载：void.skills.unshift('data-dossier')
- Gateway 重启生效

### 十三当前 skill 列表
`data-dossier → hall-of-fame → mckinsey-mece → bcg-matrix → bain-profit-pool → accenture-pmo`

完整链路：`数据采集(反幻觉) → 战略假说 → 根因诊断 → 资源配置 → 利润穿透 → 落地执行`

## 飞书文档权限修复
- 姜姜发现飞书文档无法编辑+外部无法访问+权限申请不通
- 原因：feishu_doc create 没传 owner_open_id，文档归属 bot 应用
- 修复：API 加姜姜为 full_access + 安全设置改为 anyone_can_view
- 配置开启 channels.feishu.tools.perm=true（写 openclaw.json + restart）
- 后续：新建文档时传入 owner_open_id 即可

## MEMORY.md 更新
- 四部曲 → 六步链闭环
- data-dossier v1.0 完整记录
