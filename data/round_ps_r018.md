# Round 18 Test Data — Parallel Search

> **Round ID:** R018
> **Keyword:** smart lock installation difficulty user reviews Amazon 2026 DIY
> **Keyword CN:** 2026年智能门锁DIY安装难度真实用户反馈
> **MCP Source:** Tavily Search
> **Test Date:** 2026-07-07
> **Type:** 体验分析 (Experience Analysis)
> **Session Context:** Current session ~10% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 3,418 ms |
| Results count | 10 |
| Top sources | SmartEye, SafeHome, Wirecutter, PCMag, WIRED, CNET, BobVila, Amazon |

### Source Data Summary

| # | Source | Content Type | Relevance |
|---|---|---|---|
| 1 | SmartEye | DIY buyer's guide | High — install difficulty ratings per brand |
| 2 | SafeHome | Expert testing | High — detailed install time per brand (10-45 min) |
| 3 | Wirecutter | Expert review | High — DIY-friendly retrofits, 10-15 min for August |
| 4 | CNET | Installation guide | High — step-by-step for first-time installers |
| 5 | WIRED | Expert testing | High — Aqara U50 fastest install, SimpliSafe 2nd |
| 6 | PCMag | Editor's choice | Medium — Kwikset Halo Touch fingerpint, easy install |
| 7 | BobVila | Reviewed testing | Medium — Schlage Arrive 30 min install, simple |
| 8 | Amazon | Product listings | Medium — raw product data, August/Yale/Schlage |

### Key Installation Difficulty Findings

| Brand | Difficulty | Time | Tools | Key Insight |
|---|---|---|---|---|
| **August WiFi** | Easy | 10-22 min | Phillips screwdriver | Retrofit adapter, no deadbolt replacement; easiest category |
| **Wyze Lock Bolt** | Easy | 28 min | Phillips screwdriver | Full deadbolt replacement but straightforward |
| **Kwikset Halo Touch** | Easy | ~15 min | Phillips screwdriver | Fingerprint + keypad, direct replacement |
| **Schlage Encode Plus** | Easy-Moderate | 30 min | Screwdriver | Full deadbolt, but well-documented process |
| **Yale Assure Lock 2** | Moderate | 30-45 min | Screwdriver+strike adj. | May need strike plate adjustment |
| **Aqara U50** | Easy | ~10 min | Screwdriver | Fastest full deadbolt replacement tested |
| **Ultraloq U-Bolt Pro** | Moderate | 41 min | Screwdriver | Fingerprint 360° tech, IP65 rated |
| **Level Lock+** | Difficult | 67 min | Screwdriver+precision tools | Requires precise measurement, door alignment |
| **Lockly Secure Pro** | Moderate-Difficult | 45-60 min | Screwdriver+level | Complex setup process |

### Common Installation Pain Points (from reviews)

1. **Door misalignment** — Smart lock motors jam if deadbolt doesn't slide freely; battery drains in days
2. **Short battery life** — WiFi drain faster than Bluetooth; cold weather reduces 20-30%
3. **Thick doors** — Non-standard doors require professional modification
4. **Cable management** — August-style retrofits have loose cables; Schlage/Yale cleaner
5. **App pairing** — Some brands (August) report 3-4 sec app connection delays

### Coverage Gap

- ✅ Detailed install difficulty ratings from multiple expert sources
- ✅ Brand-by-brand install time comparisons
- ✅ User pain points well documented
- ❌ No Amazon-specific review volume data
- ❌ No verified Amazon return rates for smart locks

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~25,000 chars (~6,250 tokens) | — | 1:1 |
| Summarization | — | ~1,600 chars (~400 tokens) | ~15.6:1 |
| Structured | — | ~1,500 chars (~375 tokens) | ~16.7:1 |
| Truncation (30%) | — | ~7,500 chars (~1,875 tokens) | ~3.3:1 |
| Hybrid | — | ~1,800 chars (~450 tokens) | ~13.9:1 |

### Key Observations

1. **Install difficulty data is highly structured** — easy/moderate/difficult classification + time ranges = ideal for structured compression (16.7:1)
2. **August WiFi is the universalcation + time ranges = ideal for structured compression (16.7:1)\n2. **August WiFi is the universal "easiest" pick** — all sources agree: 10-22 min, single screwdriver, retrofit adapter\n3. **Level Lock+ is the notorious "hardest"** — 67 min with precision tools, require measurements; highest complaint rate\n4. **Door misalignment is #1 complaint** — affects all brands equally; compression should keep this as a universal warning\n5. **Compression ratio good (15.6:1)** — but less extreme than product-listing keywords (17-18:1) because narratives about user experience don't compress as efficiently as spec tables\n6. **Structured actually beats Summarization** — (16.7:1 vs 15.6:1) because install difficulty is naturally a comparison table format; structured compression loses almost nothing\n"}