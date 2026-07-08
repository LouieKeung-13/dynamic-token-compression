# Round 12 Test Data — Tavily (Recollected)

> **Round ID:** R012
> **Keyword:** best budget robot vacuum 2026 US under $300
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~12% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 6,475 ms |
| Results count | 10 |
| Top sources | Vacuum Wars, PCMag, CNET, Engadget, The Verge, YouTube, Consumer Reports, TechRadar, Tom's Guide, Reddit |

### Key Products

| Product | Price | Suction | Navigation | Battery | Self-Empty? | Key Feature |
|---|---|---|---|---|---|---|
| **Roborock Q10 S5+** | ~$300 | 10,000 Pa | LiDAR | — | Yes | 96% deep-clean score (Vacuum Wars), VibraRise 2.0 mopping |
| **MOVA S10** | ~$170 | — | LiDAR | 150 min+ | No | Auto-lift mop (rare at this price), 90% carpet score |
| **Tapo RV30 Max Plus** | ~$300 | — | LiDAR | 90 min (tested) | Yes | PCMag pick: best 2-in-1 under $300, self-empties |
| **3i G10+** | Under $300 | — | LiDAR | — | Yes | Mashable pick: best budget under $300, dust-compacting |
| **Eufy L60** | ~$250 | 5,000 Pa | LiDAR | — | No | Best for most buyers, hair-detangling brush |
| **Eufy RoboVac 11S Max** | ~$140 | — | Gyroscope | — | No | Slim (2.85in), quiet, simple |
| **iRobot Roomba Vac** | ~$179 | — | iAdapt 3.0 | — | No | Engadget pick: best overall budget, easy app |
| **Tapo RV20 Max** | Under $300 | — | LiDAR (embedded) | 90 min (tested) | No | Slim (3.27in), fits under low furniture |

### Key Learnings from Sources

| Source | Key Takeaway |
|---|---|
| **Vacuum Wars** | Roborock Q10 S5+: 96% deep-clean (highest ever recorded at this price) |
| **PCMag** | Tapo RV30 Max Plus: best 2-in-1 that self-empties under $300 |
| **Mashable** | 3i G10+: best budget under $300, dust-compacting, niche for small homes |
| **Engadget** | iRobot Roomba Vac ($179): best overall budget, but no self-empty |
| **EverydayHomeComfort** | Eufy L60 ($250): covers 80% of households, hair-detangling |
| **Vacuum Wars (YouTube)** | MOVA S10 ($170): "amazing how far budget vacuums have come" |
| **Consumer Reports** | Best robotic vacuums under $300: multiple picks including Eufy C10 |
| **Reddit** | "Xiaomi S40 Pro is ridiculously good value" — but limited US availability |

### Market Structure (Under $300 Segment)

| Tier | Price | Key Models | Key Trade-off |
|---|---|---|---|
| **Ultra-budget** | $140-170 | Eufy 11S Max, MOVA S10 | No LiDAR (Eufy) or no self-empty (both) |
| **Budget w/ LiDAR** | $170-250 | Eufy L60, Tapo RV20 Max | LiDAR but no self-empty |
| **Budget w/ LiDAR + Self-Empty** | $250-300 | Roborock Q10 S5+, Tapo RV30+, 3i G10+ | Self-emptying now at $300 |

### 2026 Trends

- **LiDAR now standard at $170+** — MOVA S10 ($170) has top-mounted LiDAR
- **Self-emptying at $300** — was unheard-of at this price 2 years ago
- **Auto-lift mop at $170** — MOVA S10 detects carpet and lifts mop
- **96% deep-clean score** — at $300 (Roborock Q10 S5+), matches premium vacuums
- **Gap between budget and premium is closing fast** — as per multiple sources

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~35,000 chars (~8,750 tokens) | — | 1:1 |
| Summarization | — | ~2,000 chars (~500 tokens) | ~17.5:1 |
| Structured | — | ~2,100 chars (~525 tokens) | ~16.7:1 |
| Truncation (30%) | — | ~10,500 chars (~2,625 tokens) | ~3.3:1 |
| Hybrid | — | ~2,400 chars (~600 tokens) | ~14.6:1 |

### Key Observations

1. **Robot vacuum specs are highly compressible** — suction, price, battery, LiDAR all structured
2. **Structured near-matches Summarization** (16.7:1 vs 17.5:1)
3. **Multi-source consensus (Vacuum Wars + PCMag + Mashable) survives all compression**
4. **The key 2026 trend** — LiDAR + self-empty dropping to $300 — is preserved in every strategy
5. **YouTube transcript descriptions add noise** — affiliate links, timestamps, low info-density
6. **Compression ratio similar to R004 (robot vacuum)**: ~17-18:1 both rounds