# Control Center 部门分组 + 职责显示 SOP

> 创建日期：2026-06-07
> 最后更新：2026-06-07（姜姜指定分组方案 A 更新 + 职责描述方案）

---

## 原理

Control Center 显示 agent 信息靠两套独立机制：

| 功能 | 数据源 | 修改方式 | 重启生效 |
|------|--------|---------|---------|
| **部门分组**（大厅/员工页标签） | 源码 `TEAM_OVERRIDE` MAP | 改源码 → 编译 → 重启 | ✅ |
| **职责描述**（员工页详情） | IDENTITY.md 里的 `**职责:** xxx` 行 | 改 IDENTITY.md → 编译 → 重启 | ✅ |
| **分组标签**（不是职责） | `TEAM_OVERRIDE` MAP | 改源码 → 编译 → 重启 | ✅ |

`openclaw doctor --fix` **不会**影响这两项（因为不在 `openclaw.json` 里）。

---

## 一、部门分组修改

### 修改位置

**文件：** `C:\Users\73991\.openclaw\control-center\src\ui\server.ts`
**行号：** ~13027-13040
**查找关键字：** `TEAM_OVERRIDE`

### 修改步骤

#### 1. 编辑 MAP

```typescript
const TEAM_OVERRIDE: Record<string, string> = {
  main: "总经办",
  mind: "创意设计部", eugene: "创意设计部", prompt: "创意设计部",
  Peeler: "商业分析部", Void: "商业分析部", Khazix: "商业分析部",
  Mckinsey: "商业分析部", BCG: "商业分析部", Bain: "商业分析部", Accenture: "商业分析部",
  fixer: "技术研发部", eagle: "技术研发部", jupyter: "技术研发部",
  quant: "金融投资部", fiduciary: "金融投资部",
  auditor: "运营交付部", decomposer: "运营交付部", compiler: "运营交付部",
};
```

#### 2. 编译

```bash
npm --prefix "C:\Users\73991\.openclaw\control-center" run build
```

#### 3. 重启

```bash
pm2 restart pandas-control-center
```

#### 4. 刷新页面

浏览器刷新 `http://127.0.0.1:4312`

### 注意事项

- `TEAM_OVERRIDE` 的 key 是 agent 的 `id`（区分大小写），注意大小写匹配
- 新增 Agent 后必须改 MAP，否则大厅显示对了员工页显示"待分配"
- 当前 `current-agent-catalog.ts` 没有 MAP，只从 config 读列表，不需改

---

## 二、职责描述修改

### 修改位置

**文件：** `C:\Users\73991\.openclaw\workspace\agents/{AgentId}/IDENTITY.md`
**格式：** `- **职责:** xxx` 或 `**职责:** xxx`（Control Center 两种格式都识别）
**读取函数：** `resolveStaffRoleLabel`（`server.ts:12141`），按以下顺序搜职责行：

```
IDENTITY.md → SOUL.md → AGENTS.md → README.md → MEMORY.md → openclaw.json
```

搜到第一行匹配即返回。

### 修改步骤

#### 1. 编辑 IDENTITY.md

在每个 agent 的 `IDENTITY.md` 文件顶部，加一行：

```
**职责:** 职责描述内容
```

或

```
- **职责:** 职责描述内容
```

两种格式 Control Center 都能识别。

#### 2. 编译 + 重启（和分组共用）

```bash
npm --prefix "C:\Users\73991\.openclaw\control-center" run build
pm2 restart pandas-control-center
```

### 注意事项

- IDENTITY.md 必须放在 `agents/{id}/` 目录（不是 `.agents/{id}/`），否则 Control Center 读不到
- 新增 Agent 后必须写 IDENTITY.md 的职责行，否则显示"待分配"
- 职责行内容建议精简，一行说清核心职能

---

## 当前分组方案（2026-06-07 姜姜指定）

| 部门 | Agent ID |
|------|----------|
| 总经办 | main |
| 创意设计部 | mind, eugene, prompt |
| 商业分析部 | Peeler, Void, Khazix, Mckinsey, BCG, Bain, Accenture |
| 技术研发部 | fixer, eagle, jupyter |
| 金融投资部 | quant, fiduciary |
| 运营交付部 | auditor, decomposer, compiler |

## 当前职责行（2026-06-07 姜姜指定）

| Agent | 职责 |
|-------|------|
| Accenture | PMO落地蓝图：拆解交付步骤 / 制定里程碑时间表 / 人力与资金分配 / 风险预案与验收标准 |
| Auditor | 数据采集事实校验 + 可信度评级 |
| Bain | 利润穿透：穿透收入结构 / 按渠道与产品拆解利润分布 / 识别高价值环节与成本黑洞 / 给出利润提升杠杆 |
| BCG | 波士顿矩阵：按产品增长率与市场份额做资源倾斜 / 四象限资产配置 / 零和博弈调度 |
| Compiler | 多源报告整合 + 一致性检查 + 生成整合主文档 |
| Decomposer | 目标拆解：把宽泛目标拆成结构化字段清单 + 维度包扩展 + 搜索关键词配置 + probe 规则生成 |
| Eagle | 视觉感知专家：图片内容理解 / 图表分析 / UI解读 / 产品特征识别 / OCR文字提取 |
| Eugene | 图片创意：海报、配图、视觉设计 |
| Fiduciary | 财富管理顾问：基金对比分析 / 养老金产品筛选 / 费率磨损计算 / 个人理财建议（To C） |
| Fixer | 系统运维：Gateway维护 / 配置管理 / 系统监控 / 故障排查 |
| Jupyter | 数据分析与可视化：Python 数据处理脚本 / Excel-PDF 精准提取 / matplotlib 图表生成 / 防幻觉代码输出 |
| Khazix | 横纵商业分析：行业横评 / 单品UE测算 / 利润率对比 / 定价建议 / 竞品功能矩阵 |
| Mckinsey | MECE根因诊断：拆分子问题穷尽且互斥 / 假设驱动定位关键因子 / 用数据验证或推翻每个假设 |
| Mind | 视频创意：脚本、分镜、剪辑思路 |
| Peeler | 数据采集：市场调研 / 竞品分析 / 专项数据采集 / 原始数据归档 |
| Prompt | 提示词工程 · 视觉搜索 |
| Quant | 量化金融建模：金融数学推导 / 投资组合优化 / 夏普比率计算 / 协方差矩阵与均值-方差分析 |
| Void | 名人堂战略：多维度交叉分析 / 市场空白点识别 / 反常识洞察 / 战略假说验证 |

---

## 快速命令速查

```bash
# 编译
npm --prefix "C:\Users\73991\.openclaw\control-center" run build

# 重启
pm2 restart pandas-control-center

# 查看状态
pm2 list

# 打开 CC 页面
# http://127.0.0.1:4312
```

---

## 新增 Agent 检查清单

每次新增 Agent 后，必须做：

- [ ] 1. 创建 `agents/{agent-id}/` 目录
- [ ] 2. 写 `IDENTITY.md`（含 `**职责:**` 行）
- [ ] 3. 在 `TEAM_OVERRIDE` MAP 中分配部门
- [ ] 4. `npm run build`
- [ ] 5. `pm2 restart pandas-control-center`
- [ ] 6. 刷新页面验证
