// GBrain patches — run after upgrade: cd workspace && bun run patches/apply.ts
// Updated for GBrain 0.41.29.0 (2026-05-30)
import { readFileSync, writeFileSync, existsSync } from "fs";
import { join } from "path";

const GBRAIN = "C:\\Users\\73991\\gbrain";
let changed = false;

// ── 1. litellm-proxy.ts: default_dims 0 → 4096 ──
// Needed because Qwen3-Embedding-8B outputs 4096-dim vectors;
// default_dims=0 causes init deadlock.
(function () {
  const p = join(GBRAIN, "src/core/ai/recipes/litellm-proxy.ts");
  if (!existsSync(p)) return console.log("  [??] litellm — file not found");
  let s = readFileSync(p, "utf8");
  if (s.includes("default_dims: 4096")) return console.log("  [OK] litellm — already 4096");
  if (!s.includes("default_dims: 0")) return console.log("  [??] litellm — unexpected state (no default_dims)");
  writeFileSync(p, s.replace("default_dims: 0,", "default_dims: 4096,"));
  console.log("  [++] litellm — default_dims 0 → 4096");
  changed = true;
})();

// ── 2. migrate.ts HNSW guards — no longer needed in 0.41.29.0+ ──
// GBrain 0.41.29.0 removed embedded HNSW index creation from migrate.ts.
// High-dim embedding support is now handled natively by the engine.
console.log("  [OK] migrate.ts — HNSW guards not needed (0.41.29.0+ handles natively)");

console.log(changed ? "\nDone — patches applied." : "\nDone — everything up to date.");
