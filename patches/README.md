# GBrain Patches

GBrain 升级后自动补丁机制。心跳检�?`.gbrain-version` 变化后运�?`bun run patches/apply.ts`�?
## 当前版本: 0.42.57.0
## 最后补�? 2026-05-30 02:38

---

## 补丁 1: litellm-proxy.ts �?default_dims 0 �?4096

**文件**: `src/core/ai/recipes/litellm-proxy.ts`

**原因**: Qwen3-Embedding-8B 输出 4096 维向量，`default_dims=0` 导致 init 死锁�?
**改动**: `default_dims: 0,` �?`default_dims: 4096,`

**适用版本**: 所有版本（持续需要）

---

## 补丁 2-3: migrate.ts HNSW guards �?已废�?
**状�?*: �?GBrain 0.42.57.0 起不再需要�?
GBrain 0.42.57.0 重构了迁移系统，不再�?migrate.ts 中嵌�?HNSW 索引创建代码。高维嵌入现在由引擎原生处理�?
---

## 升级后操�?
1. 升级 GBrain 后，heartbeat 会自动检测版本变�?2. 自动运行 `bun run patches/apply.ts`
3. 更新 `.gbrain-version`

## 手动运行

```bash
cd C:\Users\73991\.openclaw\workspace
C:\Users\73991\.bun\bin\bun.exe run patches/apply.ts
```

## 历史

- 2026-05-30: 升级�?0.42.57.0，废�?migrate.ts 补丁，简�?apply.ts
- 2026-05-25: 初始搭建�? 个补丁（litellm + v45 + v55�?