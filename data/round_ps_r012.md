# Round 12 Test Data — Parallel Search (Recollected)

> **Round ID:** R012-R
> **Keyword:** best budget robot vacuum 2026 US under $300
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~12% utilization
> **Note:** Recollected due to tool output mode issue in original run

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,766 ms |
| Results count | 8 |
| Top sources | PCMag, RTINGS, YouTube (Vacuum Wars, Just A Dad, Vacuum Nerds), Engadget, Consumer Reports, Wirecutter, Reddit |

### Key Products

| Product | Price | Key Specs | Source |
|---|---|---|---|
| **Roborock Q10 S5+** | Under $300 | 10,000 Pa, LiDAR, auto-empty dock | VacuumWars, PCMag |
| **Tapo RV30 Max Plus** | ~$250-300 | LiDAR, self-emptying, 2-in-1 mop/vac | PCMag, RTINGS |
| **MOVA S10** | ~$170 | LiDAR, auto-lift mop, 90% deep-clean | VacuumWars (YouTube) |
| **iRobot Roomba Vac** | ~$179 | iAdapt nav, no LiDAR, no mop | Engadget, Wirecutter |
| **Eufy C10 T2292** | Under $300 | Budget model, hard floors preferred | Consumer Reports |
| **Eufy L60** | ~$250 | 5,000 Pa, LiDAR, hair-detangling brush | EverydayHomeComfort |
| **3i G10+** | Under $300 | Dust-compacting, LiDAR, small spaces | Mashable |
| **Eufy RoboVac 11S Max** | ~$140 | Slim (2.85in), gyroscope, quiet | PCMag |

### Coverage Gap (vs Tavily)

- ❌ **Missed specific deep specs** for Roborock Q10 S5+ 96% deep-clean score
- ❌ **Missed Tapo RV20 Max** (Tavily had this budget LiDAR option)
- ❌ **Missed detailed market tier analysis** (ultra-budget, budget w/ LiDAR, budget w/ LiDAR+self-empty)
- ✅ **Unique: Consumer Reports** data security scoring for robot vacuums
- ✅ **Unique: Wirecutter** detailed multi-category navigation links
- ✅ **Unique: Reddit** community discussion (Xiaomi S40 Pro recommendation)

### PS Coverage Summary

| Source Type | Count | Quality |
|---|---|---|
| Review sites | 4 (PCMag, Engadget, Consumer Reports, Wirecutter) | Good, structured data |
| YouTube | 3 (Vacuum Wars, Just A Dad, Vacuum Nerds) | Affiliate-heavy descriptions |
| Specialist | 1 (RTINGS) | Best technical data |
| Community | 1 (Reddit) | User opinions |

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~20,000 chars (~5,000 tokens) | — | 1:1 |
| Summarization | — | ~1,300 chars (~325 tokens) | ~15.4:1 |
| Structured | — | ~1,500 chars (~375 tokens) | ~13.3:1 |
| Truncation (30%) | — | ~6,000 chars (~1,500 tokens) | ~3.3:1 |
| Hybrid | — | ~1,700 chars (~425 tokens) | ~11.8:1 |

### Key Observations

1. **PS vs Tavily: content gap is significant this round** — Tavily had 10 detailed review sources with structured specs
2. **PS returned 8 results but missed budget-tier breakdown** — no ultra-budget vs budget-$300 mapping
3. **YouTube descriptions dominate PS results** — 3 of 10 results are affiliate-heavy with low info-density
4. **PS compression ratio lower (15.4:1) than Tavily (17.5:1)** — less structured content available
5. **Consumer Reports' data security scoring is a unique find** — PS found this, Tavily didn't
6. **Reddit Xiaomi recommendation is compressible insight** — survives all strategies
