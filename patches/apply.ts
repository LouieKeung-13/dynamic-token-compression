// GBrain 4096-dim patch — 升级后运行: cd workspace && bun run patches/apply.ts
import { readFileSync, writeFileSync, existsSync } from "fs";
import { join } from "path";

const GBRAIN = "D:\\AI_WorkSpace\\gbrain";
let changed = false;

// ── 1. litellm-proxy.ts: default_dims 0 → 4096 ──
(function () {
  const p = join(GBRAIN, "src/core/ai/recipes/litellm-proxy.ts");
  if (!existsSync(p)) return;
  let s = readFileSync(p, "utf8");
  if (s.includes("default_dims: 4096")) return console.log("  [OK] litellm — already 4096");
  if (!s.includes("default_dims: 0")) return console.log("  [??] litellm — unexpected state");
  writeFileSync(p, s.replace("default_dims: 0,", "default_dims: 4096,"));
  console.log("  [++] litellm — default_dims 0 → 4096");
  changed = true;
})();

// ── 2. migrate.ts: add HNSW guards for v45 + v55 ──
(function () {
  const p = join(GBRAIN, "src/core/migrate.ts");
  if (!existsSync(p)) return;

  let s = readFileSync(p, "utf8");

  // Check if already patched (guard comment exists)
  if (s.includes("HNSW dimension cap guard")) {
    console.log("  [OK] migrate.ts — HNSW guards already present");
    return;
  }

  // --- v45: facts_hot_memory ---
  // Find the DDL template that ends with the HNSW index creation + runMigration
  const v45_marker =
    "CREATE INDEX IF NOT EXISTS idx_facts_embedding_hnsw\n" +
    "          ON facts USING hnsw (embedding ${opclass})\n" +
    "          WHERE embedding IS NOT NULL AND expired_at IS NULL;\n" +
    "      `;\n\n" +
    "      await engine.runMigration(40, factsDDL);";

  const v45_replacement =
    "      `;\n\n" +
    "      await engine.runMigration(40, factsDDL);\n\n" +
    "      // HNSW guard: skip index for dims > 4000 (pgvector cap)\n" +
    "      if (embeddingDim <= 4000) {\n" +
    "        await engine.runMigration(40, `\n" +
    "          CREATE INDEX IF NOT EXISTS idx_facts_embedding_hnsw\n" +
    "            ON facts USING hnsw (embedding ${opclass})\n" +
    "            WHERE embedding IS NOT NULL AND expired_at IS NULL;\n" +
    "        `);\n" +
    "      } else {\n" +
    "        console.warn(\n" +
    "          `[v40 facts] embedding dim ${embeddingDim} exceeds pgvector HNSW cap (4000); ` +\n" +
    "          `skipping HNSW index on facts.embedding. Exact scan remains available.`,\n" +
    "        );\n" +
    "      }";

  if (s.includes(v45_marker)) {
    s = s.replace(v45_marker, v45_replacement);
    console.log("  [++] migrate.ts v45 — facts HNSW guard");
    changed = true;
  } else {
    console.log("  [??] migrate.ts v45 — pattern not found (GBrain version changed?)");
  }

  // --- v55: query_cache ---
  const v55_marker =
    "CREATE INDEX IF NOT EXISTS idx_query_cache_embedding_hnsw\n" +
    "          ON query_cache USING hnsw (embedding ${opclass})\n" +
    "          WHERE embedding IS NOT NULL;\n" +
    "      `;\n\n" +
    "      await engine.runMigration(55, ddl);";

  const v55_replacement =
    "      `;\n\n" +
    "      await engine.runMigration(55, ddl);\n\n" +
    "      // HNSW guard: skip index for dims > 4000 (pgvector cap)\n" +
    "      if (embeddingDim <= 4000) {\n" +
    "        await engine.runMigration(55, `\n" +
    "          CREATE INDEX IF NOT EXISTS idx_query_cache_embedding_hnsw\n" +
    "            ON query_cache USING hnsw (embedding ${opclass})\n" +
    "            WHERE embedding IS NOT NULL;\n" +
    "        `);\n" +
    "      } else {\n" +
    "        console.warn(\n" +
    "          `[v55 query_cache] embedding dim ${embeddingDim} exceeds pgvector HNSW cap (4000); ` +\n" +
    "          `skipping HNSW index on query_cache.embedding. Exact scan remains available.`,\n" +
    "        );\n" +
    "      }";

  if (s.includes(v55_marker)) {
    s = s.replace(v55_marker, v55_replacement);
    console.log("  [++] migrate.ts v55 — query_cache HNSW guard");
    changed = true;
  } else {
    console.log("  [??] migrate.ts v55 — pattern not found (GBrain version changed?)");
  }

  if (changed) writeFileSync(p, s);
})();

console.log(changed ? "\nDone — patches applied." : "\nDone — everything up to date.");
