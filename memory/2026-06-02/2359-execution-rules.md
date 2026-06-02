# 2026-06-02 晚间 · execution-rules.md 创建

## 背景
姜姜给了 multica-ai/andrej-karpathy-skills 仓库链接，让分析。

## 完成事项
1. **分析原版仓库** — 基于 Karpathy 四条 LLM 编码原则的 CLAUDE.md
2. **创建 code-standards.md** → 后改名 **execution-rules.md**（姜姜指出 "code" 会让我误判适用范围）
3. **核心演变**：
   - 初版：四条原则 + 标签标注"通用"/"代码专项"
   - 姜姜指出第 2+3 条也适用于非代码场景（雅琳写文本、编辑记忆 = 对应行为）
   - 去掉"代码专项"标签，改为统一的**场景翻译**（每个 agent 的翻译）
   - 恢复 bold 核心句（原版每条原则的英文 punchline，第一次翻译时误删了）
   - 补上自检清单（原版 "These guidelines are working if:" 的翻译）
   - 补上触发机制（收到任务时的判断流程）
   - 补第 3 条检验句 + 第 4 条 why（Strong vs Weak criteria）

4. **与原版对比分析**：
   - 我们的 = 原版军规 + 多 agent 场景翻译 + 体系衔接 + 冲突优先级 + 触发机制
   - 符合原版精神，4 条 bold 核心句完整保留
   - 丢掉的 5 项中有 2 项（第 3 条检验句、第 4 条 why）已补回

5. **适用决策**：
   - 所有 7 个 agent 全部适用，每条原则各有场景翻译
   - 决定先让雅琳跑一周再决定是否写入其他 agent bootstrap
   - 飞书不需要单独同步（同一个 main agent）

## 关键决策
- ❌ 不拆成两个文件（agent-standards.md + code-standards.md），当前单文件先跑
- ❌ 不立即同步到其他 agent bootstrap
- ❌ 不产出干净的通用中文版给外部使用
- ✅ 1. [Step] → verify 代码块不补（受众不同，等价内容已有）

## 文件状态
- 旧文件 `code-standards.md` 已删除
- 新文件 `execution-rules.md` 在 workspace 根目录，已完成所有补全
