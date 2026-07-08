# Round 18 Test Data — Tavily

> **Round ID:** R018
> **Keyword:** smart lock installation difficulty user reviews Amazon 2026 DIY
> **Keyword CN:** 2026年智能门锁DIY安装难度真实用户反馈
> **MCP Source:** Tavily Search (付费)
> **Test Date:** 2026-07-07
> **Type:** 体验分析 (Experience Analysis)
> **Session Context:** Current session ~12% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 6,794 ms |
| Results count | 9 |
| Top sources | SmartEye, SafeHome, CNET, WIRED, PCMag, Wirecutter, BobVila, Security.org, Amazon |

### Source Data Summary

| # | Source | Content Type | Relevance |
|---|---|---|---|
| 1 | SmartEye | DIY buyer's guide | High — install difficulty ratings + time per brand |
| 2 | SafeHome | Expert testing | High — brand-level install difficulty scores |
| 3 | CNET | Installation guide | High — step-by-step for first-time DIY installers |
| 4 | WIRED | Expert roundup | High — 7 best picks with install difficulty notes |
| 5 | PCMag | Editor's choice | High — install difficulty + battery life management |
| 6 | Wirecutter | Expert review | Medium — retrofit vs full replacement recommendations |
| 7 | BobVila | Reviewed testing | Medium — Schlage Arrive tested at 30 min install |
| 8 | Security.org | Smart lock guide | Medium — comprehensive brand comparison |
| 9 | Amazon | Product listings | Low — raw listing data |

### Key Installation Difficulty Findings (vs PS Line)

| Brand | PS Difficulty | Tavily Difficulty | PS Time | Tavily Time |
|---|---|---|---|---|
| August WiFi | Easy | Easy | 10-22 min | ~15 min, 5 min claimed |
| Wyze Lock Bolt | Easy | Not featured | 28 min | — |
| Kwikset Halo Touch | Easy | Not featured | ~15 min | — |
| Schlage Encode Plus | Easy-Moderate | Easy-Moderate | 30 min | ~30 min |
| Yale Assure Lock 2 | Moderate | Moderate | 30-45 min | 30-45 min |
| Aqara U50 | Easy | Not featured | ~10 min | — |
| Ultraloq U-Bolt Pro | Moderate | Moderate | 41 min | ~45 min |
| Level Lock+ | Difficult | Not featured | 67 min | — |
| Lockly Secure Pro | Moderate-Difficult | Moderate-Difficult | 45-60 min | 45-60 min |
| **Schlage Connect** | Not featured | Easy | — | ~10 min (Z-Wave) |
| **Kwikset SmartCode 913** | Not featured | Easy | — | ~10-15 min |

### Tavily-Unique Insights

1. **August claims 5-minute install** — SafeHome reported actual 5-min install time; PS line reported 10-22 min range. Discrepancy likely marketing vs real-world.
2. **SimpliSafe 2 Series** — Smart lock integrates with existing security system; not featured in PS line at all
3. **Garage door smart lock** — Chamberlain MyQ Smart Garage Controller featured as unique use case
4. **More nuanced door preparation advice** — CNET's guide offers detailed measuring, chisel work, strike plate alignment instructions
5. **Retrofit vs full replacement debate** — Wirecutter explicitly recommends retrofit for renters, full replacement for homeowners
6. **MIS alignment is the universal critical factor** — Both lines agree this is the #1 pain point; Tavily sources provide more detailed mitigation advice

### Coverage Gap (vs Tavily)

- ✅ Same top-brand install difficulty consensus
- ✅ Both lines identify Level Lock+ as hardest, August as easiest
- ❌ Tavily missed Wyze, Kwikset Halo Touch, Aqara U50, Level Lock+ (market niches)
- ❌ PS missed SimpliSafe, Chamberlain MyQ, Kwikset SmartCode 913
- ✅ Both lacking Amazon-specific review volume / return rate data
- ⚠️ Tavily response time 2x slower (6,794ms vs 3,418ms), but content depth similar

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~28,000 chars (~7,000 tokens) | — | 1:1 |
| Summarization | — | ~1,700 chars (~425 tokens) | ~16.5:1 |
| Structured | — | ~1,600 chars (~400 tokens) | ~17.5:1 |
| Truncation (30%) | — | ~8,400 chars (~2,100 tokens) | ~3.3:1 |
| Hybrid | — | ~2,100 chars (~525 tokens) | ~13.3:1 |

### Key Observations

1. **Structured compression beats summarization again** — 17.5:1 vs 16.5:1; install difficulty data is naturally table-format
2. **Brand coverage differs between lines** — Tavily missed 4 brands PS found; PS missed 3 brands Tavily found; hybrid search (both lines) gives broader coverage than either single line
3. **Tavily content depth is higher per source** — CNET, Wirecutter, SafeHome provide multi-paragraph narratives about install process that PS sources lacked
4. **Narrative weight reduces compression ratio** — Tavily's richer prose results in larger raw content (28K vs 25K chars), with similar compression ratios
5. **Door misalignment consensus is the highest-value signal** — Both lines independently identify this as #1 pain point; compression should retain this as a warning regardless of strategy
6. **August 5-min claim vs 10-22min reality** — Marketing claim discrepancy is a compressible insight across both lines; indicates user frustration from unrealistic expectations
