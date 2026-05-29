# GBrain 4096-dim Patch (PowerShell)
# Simplified for 0.41.29.0+ — only litellm patch needed.
# Run: C:\Users\73991\.openclaw\workspace\patches\apply-4096.ps1

$GBRAIN_DIR = "C:\Users\73991\gbrain"

Write-Host "Applying 4096-dim patches to GBrain..." -ForegroundColor Cyan

# 1. litellm-proxy.ts: change default_dims from 0 to 4096
$litellm = Join-Path $GBRAIN_DIR "src\core\ai\recipes\litellm-proxy.ts"
if (Test-Path $litellm) {
    $content = Get-Content $litellm -Raw
    if ($content -match "default_dims: 0,") {
        $content = $content -replace "default_dims: 0,", "default_dims: 4096,"
        Set-Content $litellm $content -NoNewline
        Write-Host "  [OK] litellm-proxy.ts: default_dims 0 -> 4096" -ForegroundColor Green
    } elseif ($content -match "default_dims: 4096,") {
        Write-Host "  [OK] litellm-proxy.ts: already 4096" -ForegroundColor Green
    } else {
        Write-Host "  [WARN] litellm-proxy.ts: unexpected state" -ForegroundColor Yellow
    }
} else {
    Write-Host "  [??] litellm-proxy.ts: not found" -ForegroundColor Red
}

# 2. migrate.ts HNSW guards — no longer needed in 0.41.29.0+
Write-Host "  [OK] migrate.ts: HNSW guards not needed (0.41.29.0+ native)" -ForegroundColor Green

Write-Host "Done." -ForegroundColor Cyan
