# Round 23 Test Data — Tavily

> **Round ID:** R023
> **Keyword:** air purifier real test results vs Amazon reviews 2026 honest comparison
> **Keyword CN:** 2026年空气净化器真实测试数据与亚马逊评论对比
> **MCP Source:** Tavily Search (付费)
> **Test Date:** 2026-07-07
> **Type:** 效果验证 (Effectiveness Verification)
> **Session Context:** Current session ~12% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 5,520 ms |
| Results count | 9 |
| Top sources | YouTube (CleanAirStars), NYT Wirecutter, Tom's Guide, PCMag, Good Housekeeping, Amazon Best Sellers, Amazon (product pages), RTINGS, Forbes Vetted |

### Key Findings

| Purifier | Tested CADR | Amazon Rating | Notes |
|---|---|---|---|
| **Coway Airmega AP-1512HH** | 246 CFM | 4.5★ (8K+) | "Great value", matches test claims |
| **Levoit Core 400S** | 236 CFM | 4.5★ (7K+) | "Quiet, smart", good for medium rooms |
| **Winix 5500-2** | 243 CFM | 4.5★ (5K+) | Washable filter, best value for 280 sq ft |
| **Blueair Blue Pure 211+** | 250 CFM | 4.5★ (1K+) | Design favorite, expensive filters |
| **Honeywell HPA300** | 300 CFM | 4.5★ (2K+) | Largest coverage, loudest |
| **IQAir HealthPro Plus** | 300+ CFM | 4.5★ (1K+) | Best overall ($900), but premium price |

### Unique Tavily Sources vs PS

- **PCMag** — expert testing data with CADR/DB comparison
- **Good Housekeeping** — 71 air fryers tested, air purifier comparison
- **Amazon Best Sellers** — real-time live ranking
- **RTINGS** — air purifier lab test data

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~18,000 chars (~4,500 tokens) | — | 1:1 |
| Summarization | — | ~1,100 chars (~275 tokens) | ~16.4:1 |
| Structured | — | ~900 chars (~225 tokens) | ~20.0:1 |
| Truncation (30%) | — | ~5,400 chars (~1,350 tokens) | ~3.3:1 |
| Hybrid | — | ~1,400 chars (~350 tokens) | ~12.9:1 |

## Key Observations

1. **Structured 20.0:1 is a new record** — CADR/rating/price data is perfectly tabular
2. **Amazon reviews mostly accurate** — top purifiers 4.5★ across the board
3. **Honeywell is the only exception** — loudest but still 4.5★; suggests noise is a secondary concern
4. **Coway dominates the mid-range** — 8K+ reviews, $230, best value
5. **CADR performance matches claims** — no significant discrepancy found