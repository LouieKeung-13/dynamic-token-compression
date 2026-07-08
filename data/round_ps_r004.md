# Round 4 Test Data — Parallel Search

> **Round ID:** R004
> **Keyword:** robot vacuum self emptying lidar mapping budget 2026
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,732 ms |
| Results count | 8 (vs 10 from Tavily) |
| Top sources | Dreame, YouTube (Vacuum Wars, The Hook Up), Reddit |

### Key Products

| Product | Price | Key Features |
|---|---|---|---|
| **Roborock Qrevo Curv** | ~$700 | 18,500 Pa, zero tangle, best value flagship |
| **Ecovacs X11 OmniCyclone** | ~$999 | 19,500 Pa, bagless |
| **Dreame X60 Max Ultra** | $1,499 | Premium slim, ProLeap legs |
| **Dreame D20 Pro Plus** | $365.99 | 150 days hands-off |
| **Narwal Freo Z Ultra** | — | LiDAR + camera mapping |

### Coverage Gap (vs Tavily)

- ❌ **Missed entire budget tier ($200-300):** Roborock Q10 S5+, Tapo RV30 Max Plus
- ❌ **Missed mid-range:** Yeedi M14+, Eufy C28, SwitchBot K11 Plus
- ❌ **Missed premium:** Ecovacs X12 (only found X11)
- ✅ **Unique find:** Roborock Qrevo Curv detail at $700
- ✅ **Unique find:** Narwal Freo Z Ultra (LiDAR + camera hybrid)

### Key Insight

**PS missed the entire budget segment.** If the pipeline only used PS, a user asking about budget robot vacuums would get almost no budget-tier data — only mid-range and above. This is the largest coverage gap so far.

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~15,000 chars (~3,750 tokens) | — | 1:1 |
| Summarization | — | ~800 chars (~200 tokens) | ~18.8:1 |
| Structured | — | ~1,000 chars (~250 tokens) | ~15:1 |
| Truncation (30%) | — | ~4,500 chars (~1,125 tokens) | ~3.3:1 |
| Hybrid | — | ~1,200 chars (~300 tokens) | ~12.5:1 |

### Key Observations

1. **YouTube transcripts dominate PS results** — Multiple video descriptions with affiliate links and timestamps (low-value for research)
2. **Coverage gap is critical this round** — Searching "budget" robot vacuum yields NO budget results from PS
3. **Narwal Freo Z Ultra is a unique find** — LiDAR + camera hybrid not found in Tavily results
