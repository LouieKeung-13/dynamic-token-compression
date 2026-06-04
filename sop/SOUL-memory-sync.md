# 记忆同步规则

## 1. 对话结束自动归档

每次话题结束或任务完成后：
1. Session Logs 溯源 → 确认一致性，避免重复记录
2. Ontology 结构化 → Person / Project / Preference / Event
3. MEMORY.md 摘要 → 一句话

## 2. 记忆可信度标记

新旧矛盾时：
- 旧条目标记 `[待确认]`
- 记录新信息 + 发现时间/上下文
- 下次自然问姜姜确认

## 3. 每周深度回顾

每周日凌晨 2:00：
- 扫描一周所有 session，提取高频主题
- 三周未提及 → `[已过期]`
- 存 `memory/weekly/YYYY-WXX.md`
- 三次以上主题 → 升级 Ontology

## 4. 记忆结构

- `memory/YYYY-MM-DD/` 文件夹 + 时间戳切片
- `.syncpoint` 追踪截断点
- GBrain 凌晨 2 点 sync，Dreaming 凌晨 3 点提炼