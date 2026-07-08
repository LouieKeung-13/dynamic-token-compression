# Round 11 Test Data — Parallel Search

> **Round ID:** R011
> **Keyword:** robot vacuum self emptying lidar mapping budget 2026
> **MCP Source:** Parallel Search (Tavily Free)
> **Test Date:** 2026-07-08

---

## Raw Search Results

### Source Data Summary

| Metric | Value |
|---|---|
| Response time | 3,065 ms |
| Results count | 8 (requested 10) |
| Top sources | Vacuum Wars, RTINGS.com, YouTube (Vacuum Wars), PCMag, Layer3 Labs, Amazon, Mashable, Reddit |

### Key Products

| # | Product / Source | Price Range | Key Features |
|---|---|---|---|
| 1 | Roborock Q10 S5+ (Vacuum Wars) | Under $300 | 10,000 Pa HyperForce suction, Dual Anti-Tangle, VibraRise 2.0 mopping, auto-empty dock, ultrasonic carpet detection |
| 2 | Roborock Saros 10R (RTINGS) | Budget tier | Top-rated budget pick on RTINGS comparison list |
| 3 | Amazon Generic LiDAR Combo (B0FF5G5G52) | Budget | 6,000 Pa suction, LiDAR navigation, self-emptying, 70-day hands-free, no-go zones, obstacle avoidance |
| 4 | Roborock Qrevo Curv 2 Flow (Mashable) | Mid-premium | Top vacuum+mop combo pick; tested on tile and hardwood; CES 2026 lineage |
| 5 | PCMag Best Self-Emptying 2026 List | All tiers | Covers affordable to premium self-emptying models; 2-in-1 vacuum+mop focus |

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~4,184 chars (~1,046 tokens) | — | 1:1 |
| Summarization | — | ~1,800 chars (~450 tokens) | ~2.3:1 |
| Structured | — | ~1,200 chars (~300 tokens) | ~3.5:1 |
| Truncation (30%) | — | ~1,255 chars (~314 tokens) | ~3.3:1 |
| Hybrid | — | ~1,500 chars (~375 tokens) | ~2.8:1 |

### Key Observations

1. **Tavily Free returned 8 of 10 requested results** — the free tier caps at 8 results, which is still sufficient for budget robot vacuum research but slightly limits coverage compared to paid tiers.

2. **Response time of 3,065ms is moderate** — for a parallel search on a broad consumer-electronics topic, this is acceptable. Topics with more niche queries typically see higher latency due to additional cross-source aggregation.

3. **Brand concentration is notable** — Roborock dominates the budget segment (appearing in 5 of 8 results), followed by Dreame, MOVA, and eufy. Dyson appears in the premium tier. This suggests Roborock has strong SEO presence and review coverage in the budget/self-emptying category.

4. **Feature convergence is clear** — almost every product highlighted includes LiDAR mapping, self-emptying dock, and vacuum+mop combo capability. These have become baseline expectations even in sub-$300 models (e.g., Roborock Q10 S5+).

5. **Structural compression (3.5:1) outperforms summarization (2.3:1)** — for product comparison tasks, a well-designed table preserves comparative data (price, features, scores) more efficiently than narrative summarization, making it the preferred strategy for structured research workflows.

6. **Mixed source quality** — results range from professional review sites (PCMag, RTINGS, Mashable) to e-commerce listings (Amazon) and community discussions (Reddit). This mix provides breadth but requires downstream filtering for credibility assessment.

7. **Raw data size is relatively small (~4.2KB)** — for a single search round, the token footprint is modest. Compression gains become more meaningful at scale when aggregating multiple rounds or broader keyword sets, where raw data could easily exceed 50KB.
