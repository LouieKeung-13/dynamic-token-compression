# GBrain 4096-dim Patch Script
# Run after upgrading GBrain: `gbrain npm update` or `git pull`
# Usage: bun run C:\Users\73991\.openclaw\workspace\patches\apply-4096.ps1

$GBRAIN_DIR = "D:\AI_WorkSpace\gbrain"

Write-Host "Applying 4096-dim patches to GBrain..." -ForegroundColor Cyan

# 1. litellm-proxy.ts: change default_dims from 0 to 4096
$litellm = Join-Path $GBRAIN_DIR "src\core\ai\recipes\litellm-proxy.ts"
if (Test-Path $litellm) {
    $content = Get-Content $litellm -Raw
    if ($content -match "default_dims: 0,") {
        $content = $content -replace "default_dims: 0,", "default_dims: 4096,"
        Set-Content $litellm $content -NoNewline
        Write-Host "  [OK] litellm-proxy.ts: default_dims 0 -> 4096" -ForegroundColor Green
    } else {
        Write-Host "  [SKIP] litellm-proxy.ts: already patched or not found" -ForegroundColor Yellow
    }
}

# 2-3. migrate.ts: HNSW guards for v45 (facts) and v55 (query_cache)
$migrate = Join-Path $GBRAIN_DIR "src\core\migrate.ts"
if (Test-Path $migrate) {
    $content = Get-Content $migrate -Raw
    
    # Check if already patched
    if ($content -match "HNSW dimension cap guard") {
        Write-Host "  [SKIP] migrate.ts: HNSW guards already present" -ForegroundColor Yellow
    } else {
        # v45 facts: replace inline HNSW index with conditional
        $old45 = "        CREATE INDEX IF NOT EXISTS idx_facts_embedding_hnsw`n          ON facts USING hnsw (embedding `${opclass}`)`n          WHERE embedding IS NOT NULL AND expired_at IS NULL;`n      `;`n`n      await engine.runMigration(40, factsDDL);"
        $new45 = "      `;`n`n      await engine.runMigration(40, factsDDL);`n`n      // v0.37 HNSW dimension cap guard for high-dim embedding models (e.g. Qwen3-Embedding-8B @ 4096d).`n      // pgvector HNSW supports at most 4000 dimensions; above that, skip the HNSW index and rely on exact scan.`n      if (embeddingDim <= 4000) {`n        await engine.runMigration(40, ``n          CREATE INDEX IF NOT EXISTS idx_facts_embedding_hnsw`n            ON facts USING hnsw (embedding `${opclass}`)`n            WHERE embedding IS NOT NULL AND expired_at IS NULL;`n        ``);`n      } else {`n        console.warn(`n          ``[v40 facts] embedding dim `${embeddingDim} exceeds pgvector HNSW cap (4000); `` +`n          ``skipping HNSW index on facts.embedding. Exact vector scans remain available.``,`n        );`n      }"
        
        if ($content -match [regex]::Escape($old45)) {
            $content = $content -replace [regex]::Escape($old45), $new45
            Write-Host "  [OK] migrate.ts: v45 facts HNSW guard" -ForegroundColor Green
        } else {
            Write-Host "  [WARN] migrate.ts v45: pattern not found, manual fix needed" -ForegroundColor Red
        }
        
        # v55 query_cache: same pattern
        $old55 = "        CREATE INDEX IF NOT EXISTS idx_query_cache_embedding_hnsw`n          ON query_cache USING hnsw (embedding `${opclass}`)`n          WHERE embedding IS NOT NULL;`n      ``;`n`n      await engine.runMigration(55, ddl);"
        $new55 = "      ``;`n`n      await engine.runMigration(55, ddl);`n`n      if (embeddingDim <= 4000) {`n        await engine.runMigration(55, ``n          CREATE INDEX IF NOT EXISTS idx_query_cache_embedding_hnsw`n            ON query_cache USING hnsw (embedding `${opclass}`)`n            WHERE embedding IS NOT NULL;`n        ``);`n      } else {`n        console.warn(`n          ``[v55 query_cache] embedding dim `${embeddingDim} exceeds pgvector HNSW cap (4000); `` +`n          ``skipping HNSW index on query_cache.embedding. Exact vector scans remain available.``,`n        );`n      }"
        
        if ($content -match [regex]::Escape($old55)) {
            $content = $content -replace [regex]::Escape($old55), $new55
            Write-Host "  [OK] migrate.ts: v55 query_cache HNSW guard" -ForegroundColor Green
        } else {
            Write-Host "  [WARN] migrate.ts v55: pattern not found (may already be patched)" -ForegroundColor Yellow
        }
        
        Set-Content $migrate $content -NoNewline
    }
}

Write-Host "Done." -ForegroundColor Cyan
