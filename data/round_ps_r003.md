# Round 3 Test Data — Parallel Search

> **Round ID:** R003
> **Keyword:** USB C fast charger block 65W GaN multi port 2026 review
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,650 ms |
| Results count | 9 (vs 10 from Tavily) |
| Top sources | ZDNET, Newegg, YouTube, Amazon, Walmart, Reddit (onebag) |

### Key Products

| Product | Price | Ports | Max Power | Rating |
|---|---|---|---|---|
| **Anker PowerPort III Nano** | ~$20 | 1 (USB-C) | 20W | Best single-port |
| **Belkin 45W BoostCharge Pro** | ~$30 | 2 (dual USB-C) | 45W | Best phone charger |
| **Mophie Speedport 67W** | ~$45 | 3 (built-in cord) | 67W | Best with cord |
| **Ugreen Nexode 300W** | ~$150 | 5 (desktop station) | 300W | Best high-power |
| **Anker 30W Nano** | ~$18 | 1 (USB-C) | 30W | Best value |
| **Baseus Enercore 65W** | $29.99 | 3 (2C+1A, retractable) | 65W | Best mid-range (Tom's Hardware) |

### Coverage Gap (vs Tavily)

- ❌ **Missed entirely:** Spigen ArcStation Pro, Anker 735 Nano II, Tessan Travel Adapter, SmartGearOutlet, Android Authority
- ❌ **Missed premium segment:** Anker Prime 67W/100W/120W, Plugable 140W
- ✅ **Unique finds:** Mophie Speedport 67W (built-in cord), Baseus Enercore (retractable cable — Tom's Hardware pick)

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~22,000 chars (~5,500 tokens) | — | 1:1 |
| Summarization | — | ~1,400 chars (~350 tokens) | ~15.7:1 |
| Structured | — | ~1,600 chars (~400 tokens) | ~13.8:1 |
| Truncation (30%) | — | ~6,600 chars (~1,650 tokens) | ~3.3:1 |
| Hybrid | — | ~2,000 chars (~500 tokens) | ~11.0:1 |

### Key Observations

1. **PS found niche content Tavily didn't** — Reddit onebag community discussion, Mophie with built-in cord
2. **PS missed premium brands entirely** — No Anker Prime series, no Spigen, no Plugable
3. **Gap narrows this round** — 9 vs 10 results, closer than R002 (6 vs 10)
4. **Retractable cable product (Baseus Enercore) is notable** — unique feature not found in Tavily results
