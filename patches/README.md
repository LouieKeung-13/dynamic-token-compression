# GBrain 4096-dim 兼容 Patch

升级 GBrain 后需要重新应用以下 3 处修改。每次升级跑一遍。

## 改动 1: src/core/ai/recipes/litellm-proxy.ts

**位置**: 约第 29 行，`default_dims` 字段

**改前**:
```
      default_dims: 0, // user must declare --embedding-dimensions explicitly
```

**改后**:
```
      default_dims: 4096,
```

## 改动 2: src/core/migrate.ts — v45 facts_hot_memory 

**位置**: 搜索 `facts_hot_memory_v0_31`，找到 `factsDDL` 字符串结尾

**改前** (DDL 字符串末尾包含 HNSW 索引):
```
        CREATE INDEX IF NOT EXISTS idx_facts_embedding_hnsw
          ON facts USING hnsw (embedding ${opclass})
          WHERE embedding IS NOT NULL AND expired_at IS NULL;
      `;

      await engine.runMigration(40, factsDDL);
```

**改后** (索引从 DDL 中移除，单独条件创建):
```
      `;

      await engine.runMigration(40, factsDDL);

      if (embeddingDim <= 4000) {
        await engine.runMigration(40, `
          CREATE INDEX IF NOT EXISTS idx_facts_embedding_hnsw
            ON facts USING hnsw (embedding ${opclass})
            WHERE embedding IS NOT NULL AND expired_at IS NULL;
        `);
      } else {
        console.warn(
          `[v40 facts] embedding dim ${embeddingDim} exceeds pgvector HNSW cap (4000); ` +
          `skipping HNSW index on facts.embedding. Exact vector scans remain available.`,
        );
      }
```

## 改动 3: src/core/migrate.ts — v55 query_cache_search_lite

**位置**: 搜索 `query_cache_search_lite`，找到 DDL 字符串结尾

**改前**:
```
        CREATE INDEX IF NOT EXISTS idx_query_cache_embedding_hnsw
          ON query_cache USING hnsw (embedding ${opclass})
          WHERE embedding IS NOT NULL;
      `;

      await engine.runMigration(55, ddl);
```

**改后**:
```
      `;

      await engine.runMigration(55, ddl);

      if (embeddingDim <= 4000) {
        await engine.runMigration(55, `
          CREATE INDEX IF NOT EXISTS idx_query_cache_embedding_hnsw
            ON query_cache USING hnsw (embedding ${opclass})
            WHERE embedding IS NOT NULL;
        `);
      } else {
        console.warn(
          `[v55 query_cache] embedding dim ${embeddingDim} exceeds pgvector HNSW cap (4000); ` +
          `skipping HNSW index on query_cache.embedding. Exact vector scans remain available.`,
        );
      }
```

---

## 升级后操作

1. 应用以上 3 处修改
2. 已经有 brain.pglite 不需要重新 init（migration 已跑过）
3. `gbrain-sync` cron 确认 `--source memory` 和 `LITELLM_API_KEY` 都在

## 为什么需要这些 Patch

- Qwen3-Embedding-8B 输出 4096 维向量
- GBrain 默认不支持 >4000 维（pgvector HNSW 上限 4000）
- litellm recipe 的 `default_dims=0` 导致 init 时死锁
- 两个表 (facts, query_cache) 的 HNSW 索引在 4096 维下会创建失败
