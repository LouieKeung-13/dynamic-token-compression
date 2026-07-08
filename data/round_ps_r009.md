# Round 9 Test Data — Parallel Search

> **Round ID:** R009
> **Keyword:** Anker vs Belkin GaN charger comparison 2026 specs
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 2,387 ms |
| Results count | 10 |
| Top sources | AOL, Popular Mechanics, Belkin Blog, B&H Photo, Reddit (MagSafe), Reviews.org, YouTube, TikTok |

### Key Products

| Product | Brand | Price | Ports | Max Power | Key Feature |
|---|---|---|---|---|---|
| Anker Nano Power Bank 10K | Anker | ~$25 | 1C+1A | 45W | Built-in cable, LED display |
| Anker Prime 20K 250W | Anker | ~$300 | 2C+1A | 140W PD 3.1 | Premium, high-wattage |
| Belkin BoostCharge Pro 65W | Belkin | ~$50 | 2C | 65W | Dual USB-C GaN, compact |
| Belkin BoostCharge 20K | Belkin | ~$80 | 2A+1C | 15W | Large capacity |
| Belkin BoostCharge Pro 108W | Belkin | ~$60 | 4 (2C+2A) | 108W | Best multi-device |
| Ugreen Nexode 65W | Ugreen | ~$35 | 2C+1A | 65W | Best value |
| Baseus 67W GaN5 Pro | Baseus | ~$40 | 2C+1A | 67W | Foldable prongs |

### Coverage Gap (vs Tavily)

- ❌ Missed: Ugreen Nexode 100W (Tavily had detailed ranking), Baseus 140W, Spigen ArcStation
- ❌ Missed: Detailed GaN generation comparison (GaN II vs III vs 5)
- ❌ Missed: CNET/PCMag/Android Authority article summaries
- ✅ Unique: Popular Mechanics comparison (Anker vs Belkin detailed), B&H Photo side-by-side, TikTok Consumer Reports test

### Consensus from PS Sources

- **AOL:** Anker wins on speed and display; Belkin reliable for steady shared charging
- **Popular Mechanics:** "Anker built around speed, Belkin more straightforward"
- **Reddit:** Belkin build quality higher, Anker better specs-per-dollar
- **Belkin official:** 239 safety tests, $2,500 equipment warranty, 90% recycled plastics
- **B&H:** Direct spec comparison confirms Belkin 65W vs Anker 735 Nano II

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~18,000 chars (~4,500 tokens) | — | 1:1 |
| Summarization | — | ~1,200 chars (~300 tokens) | ~15:1 |
| Structured | — | ~1,400 chars (~350 tokens) | ~12.9:1 |
| Truncation (30%) | — | ~5,400 chars (~1,350 tokens) | ~3.3:1 |
| Hybrid | — | ~1,700 chars (~425 tokens) | ~10.6:1 |

### Key Observations

1. **Both MCPs returned 10 results this round** — first time since R001
2. **PS content more Belkin-focused** (official blog, Popular Mechanics) while Tavily was review-site-heavy (ZDNet, CNET, Engadget, PCMag)
3. **Compression ratio lower than Tavily** (15:1 vs 19.4:1) — PS content is more narrative, less structured
4. **Structured compression loses brand positioning nuance** — Anker vs Belkin "personality" (speed vs reliability) gets cut
5. **Reddit and Belkin blog content survives compression well** — key opinions and safety specs are compressible