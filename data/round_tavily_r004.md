# Round 4 Test Data — Tavily

> **Round ID:** R004
> **Keyword:** robot vacuum self emptying lidar mapping budget 2026
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 5,227 ms |
| Results count | 10 |
| Top sources | Vacuum Wars, PCMag, CNET, The Verge, Dreame, Mashable |

### Key Products

| Product | Price | Suction | Key Features |
|---|---|---|---|
| **Roborock Q10 S5+** | ~$300 | 10,000 Pa | LiDAR, auto-empty, VibraRise 2.0, 7 weeks bin |
| **Tapo RV30 Max Plus** | ~$300 | — | LiDAR, self-emptying, best budget (PCMag) |
| **Yeedi M14+** | ~$500 | 18,000 Pa | Omni-Station, hot-water mop, 241 min runtime |
| **Dreame L60 Pro Ultra** | ~$500 | 13,000 Pa | ProLeap legs (3.47in), hot-water mop |
| **Dreame D20 Pro Plus** | $365.99 | 13,000 Pa | 150 days hands-off, pet hair detangling |
| **Eufy C28** | ~$400 | — | Self-emptying, 60-day bin, slim 2.85in |
| **SwitchBot K11 Plus** | ~$400 | 6,000 Pa | Smallest on market, LiDAR, no obstacle avoid |
| **Ecovacs X12 OmniCyclone** | ~$1,099 | — | FocusJet mopping, bagless, CES 2026 |
| **Dreame X60 Max Ultra** | $1,499 | — | Premium slim 3.13in, flagship pick |
| **Roborock Saros Z70** | ~$2,600 | — | Ultra-premium, robotic arm |

### Market Structure

| Tier | Price Range | Key Models |
|---|---|---|
| Budget | $200-300 | Roborock Q10 S5+, Tapo RV30 Max Plus |
| Mid-range | $300-600 | Yeedi M14+, Dreame D20 Pro Plus, Eufy C28 |
| Premium | $600-1,000 | Ecovacs X12 OmniCyclone |
| Flagship | $1,000-2,600 | Dreame X60 Ultra, Roborock Saros Z70 |

### Key Trends

- LiDAR + self-emptying now at $300 (down from $1,000+ in 2024)
- Hot-water mop washing standard in mid-range
- Pet hair detangling (ZeroTangle, HyperStream) key differentiator
- Bagless self-emptying emerging (Ecovacs X12)
- Robotic legs for threshold crossing (ProLeap) new in 2026

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~45,000 chars (~11,250 tokens) | — | 1:1 |
| Summarization | — | ~2,000 chars (~500 tokens) | ~22.5:1 |
| Structured | — | ~2,500 chars (~625 tokens) | ~18:1 |
| Truncation (30%) | — | ~13,500 chars (~3,375 tokens) | ~3.3:1 |
| Hybrid | — | ~2,800 chars (~700 tokens) | ~16:1 |

### Key Observations

1. **Highest compression ratio so far (22.5:1)** — Robot vacuum specs (suction, battery, dock features) are perfectly structured
2. **VacuumWars is the dominant source** — Both MCPs returned it, but Tavily pulled much deeper (subpages)
3. **Comprehensive market coverage** — Budget to flagship, $200-$2,600
