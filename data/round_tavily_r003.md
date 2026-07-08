# Round 3 Test Data — Tavily

> **Round ID:** R003
> **Keyword:** USB C fast charger block 65W GaN multi port 2026 review
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 3,310 ms |
| Results count | 10 |
| Top sources | ZDNET, Android Authority, SmartGearOutlet, YouTube, Engadget, TechGearLab, Amazon, Tom's Hardware, CNN Underscored, Walmart |

### Key Products

| Product | Price | Ports | Max Power | Rating |
|---|---|---|---|---|
| **Anker Prime 67W GaN** | $59.99 | 3 (2C+1A) | 67W | Best overall |
| **Anker Prime 100W GaN** | $60-70 | 3 (2C+1A) | 100W | 4.7★ |
| **Ugreen Nexode 65W** | $30-40 | 3 (2C+1A) | 65W | 4.6★ |
| **Baseus 67W GaN5 Pro** | $35-45 | 3 (2C+1A) | 67W | 4.7★ |
| **Spigen ArcStation Pro 65W** | ~$40 | 2 (dual USB-C) | 65W | Best dual-port |
| **Anker 735 Nano II 65W** | ~$35 | 3 (2C+1A) | 65W | Best multiport |
| **Tessan 65W Travel Adapter** | ~$40 | 4 (2C+2A) | 65W | Best travel |
| **Anker 737 GaNPrime 120W** | $70-85 | 3 (2C+1A) | 120W | 4.7★ |
| **Ugreen Nexode Pro 65W** | ~$30 | 3 (2C+1A) | 65W | Slim design |
| **Plugable 140W USB-C** | ~$80 | 3 (2C+1A) | 140W | Best high-power |

### Key Specs

- **GaN generation:** GaN II (Anker 735), standard GaN, GaN III (Baseus)
- **Standards:** PD 3.0/PPS, QC 3.0/4+, Samsung Fast Charge
- **Efficiency:** Up to 93% (Anker Prime 100W)
- **Physical:** Foldable prongs, weights 130-210g
- **Cooling:** Hottest test ~132°F (Spigen ArcStation)

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~35,000 chars (~8,750 tokens) | — | 1:1 |
| Summarization | — | ~1,800 chars (~450 tokens) | ~19.4:1 |
| Structured | — | ~2,200 chars (~550 tokens) | ~15.9:1 |
| Truncation (30%) | — | ~10,500 chars (~2,625 tokens) | ~3.3:1 |
| Hybrid | — | ~2,600 chars (~650 tokens) | ~13.5:1 |

### Key Observations

1. **GaN charger specs are highly compressible** — wattage, port count, price, and standards are all structured values
2. **Tech review content is naturally table-heavy** — Structured compression nearly matches Summarization quality without extra LLM cost
3. **Tavily returned wide coverage** — From budget ($30 Baseus) to premium ($85 Anker 737) to travel (Tessan)
