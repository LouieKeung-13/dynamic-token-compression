# 商业分析流水线 v8.0

> 架构生效日：2026-06-06（待姜姜确认）
> 替代：YALIN_FLOW v7.0
> 展示给合伙人/投资人时：默认使用树状 ASCII

---

## 架构图（树状 ASCII · 对外展示用）

```
🔪 Decomposer（拆解专家）· 目标拆解
       │  维度包解析 → 字段清单
       │
       ▼
😘 雅琳 → 发给姜姜确认 ✅ 人工卡点 1
       │
       ├──→ 不确认 → 返回重新定义目标
       │
       └──→ 确认
              │
              ▼
🧅 Peeler（洋葱）· 数据采集
       │  data-dossier → 数据卷宗（带 URL+时间戳+🟢🟡🔴）
       │
       ▼
⚖️ Auditor（审计员）· 事实校验
       │  anti-hallucination probe → 验证报告
       │  可信度评级：trusted / flagged / rejected
       │  clickable 溯源链接
       │
       ▼
   数据卷宗（已校验）就绪
       │
       ├──────────────────────────────────────┐
       ▼                                      ▼
🕳️ Void（十三）                          🦂 Khazix（卡兹克）
   hall-of-fame                           hv-analysis
   战略假说                                横纵报告
       │                                     │
       │                                     └──→ 独立交付（不进MBB）
       ▼
📊 Mckinsey（麦肯锡）
   mckinsey-mece
   强制读：校验后卷宗 + 十三假说
       │
       ▼
📐 BCG（波士顿）
   bcg-matrix
   强制读：麦肯锡根因诊断
       │
       ▼
💰 Bain（贝恩）
   bain-profit-pool
   强制读：波士顿 BCG 矩阵
       │
       ▼
🏗️ Accenture（埃森哲）
   accenture-pmo
   强制拉齐：麦肯锡 + 波士顿 + 贝恩 三份报告
       │
       ▼
😘 雅琳 → 问姜姜：要终审压测吗？ ✅ 人工卡点 2
       │
       ├── 要 → 🕳️ 十三（芒格+塔勒布）→ 压测报告
       └── 不要 → 不执行压测
              │
              ▼
📝 Compiler（整合专家）· 报告整合
       │  读：十三报告 + 卡兹克报告 + MBB报告 + 审计员报告 + 压测报告
       │  生成：整合报告（主文档）+ 4-5 个独立附录
       │  检查：引用一致性、数据冲突标注
       │
       ▼
📄 交付
       │
       ├── 📄 {project}_integration_report.md  ← 整合报告（主文档）
       │      ├─ 执行摘要
       │      ├─ 战略分析（十三）
       │      ├─ 数据验证（审计员）
       │      ├─ 横纵对比（卡兹克）
       │      ├─ 执行蓝图（MBB）
       │      ├─ 风险与应对
       │      └─ 附录索引
       │
       └── 📁 附录（独立文件）
              ├── appendix_a_strategic_hypothesis.md       ← 十三
              ├── appendix_b_hv_analysis_report.md         ← 卡兹克
              ├── appendix_c_mbb_chain_reports.md          ← MBB 四部曲
              └── appendix_d_audit_verification_report.json ← 审计员
                    └── （如有压测）appendix_e_pressure_test.md ← 十三压测
```

---

## 调度流程（卡片版）

**🔪 阶段 1：拆解**
`🔪 拆解专家 → 维度包解析 → 字段清单 → 姜姜确认 ✅`

**🧅 阶段 2：采集**
`🧅 洋葱 → data-dossier → 数据卷宗`

**⚖️ 阶段 3：校验**
`⚖️ 审计员 → anti-hallucination probe → 验证报告 + 可信度评级`

**⚡ 阶段 4：并行分析（卷宗就绪后两路同时下发）**
`🕳️ 十三 → hall-of-fame → 战略假说`
`🦂 卡兹克 → hv-analysis → 横纵报告（不进 MBB 链路，独立交付）`

**📐 阶段 5：MBB 串行**
`📊 麦肯锡 → 📐 波士顿 → 💰 贝恩 → 🏗️ 埃森哲 → 蓝图`
每个环节强制读上游报告后才启动。

**🎯 阶段 6：终审**
蓝图出炉后雅琳问姜姜：要压测吗？
- 要 → 十三压测报告
- 不要 → 不执行压测

**📝 阶段 7：整合**
`📝 整合专家 → 读所有附录 → 生成整合报告 + 独立附录文件`

---

## 交付结构

```
reports/
├── {project}_integration_report.md          ← 整合报告（主文档）
├── appendix_a_strategic_hypothesis.md        ← 十三原始报告
├── appendix_b_hv_analysis_report.md          ← 卡兹克原始报告
├── appendix_c_mbb_chain_reports.md           ← MBB 四部曲原始报告
├── appendix_d_audit_verification_report.json ← 审计员验证报告
└── appendix_e_pressure_test.md               ← 十三压测（如有）
```

---

## 红线

- 🚫 卡兹克横纵报告不进 MBB 链路——两条跑道，互不交叠
- 🚫 MBB 环节不得跳过上游文件读取——读不到上游报告就拒绝执行
- 🚫 终审压测非必选——由姜姜逐项目决定
- 🚫 数据卷宗未就绪时，十三和卡兹克不得启动
- 🚫 姜姜未确认字段清单前，洋葱不得启动采集
- 🚫 审计员校验通过后，方可进入 MBB 链路（数据质量门禁）

---

## 调度纪律（四条）

1. **文件闭环：** 每个 agent 产出后，雅琳 read 首尾 50+10 行确认落盘完整，再启动下一环
2. **单 agent 熔断 10 分钟：** 超时中断并报部分结果，不阻塞全链
3. **信源可溯：** 所有数据必须来自洋葱卷宗（带 URL+时间戳+🟢🟡🔴 标签），审计员二次校验
4. **人工卡点不可跳过：** 拆解专家产出字段清单后必须等姜姜确认，方可继续
