# Round 19 Test Data — Parallel Search

> **Round ID:** R019
> **Keyword:** best air fryer brand rated by Amazon customers 2026 top rated
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~19% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,016 ms |
| Results count | 5 |
| Top sources | BBC Good Food, TODAY Shop, YouTube (Smart Home), YouTube (Unbox Daily), Serious Eats |

### Key Products

| Product | Brand | Price | Capacity | Key Feature |
|---|---|---|---|---|
| Cosori TurboBlaze Air Fryer | Cosori | $85–$120 | 6 qt | Best overall, 12K+ 5-star reviews |
| Ninja Double Stack XL SL400UK | Ninja | £226 (~$285) | 9.5L | Best overall UK |
| Philips 2000 Series Air Fryer | Philips | $100 | 4.4 qt | Best baking/dehydrating |
| Instant Pot Vortex Plus ClearCook | Instant Pot | $90–$150 | 6 qt | See-through window |
| Breville Smart Oven Air Fryer Pro | Breville | $400 | Oven-style | Best toaster oven hybrid |
| Ninja AF101 4-Quart | Ninja | $120 | 4 qt | Runner-up, dishwasher-safe |
| Dash Tasti Crisp Pro Max | Dash | $72 | — | Budget pick |
| Cuisinart Air Fryer | Cuisinart | $90–$120 | — | Amazon bestseller |
| CASO Design AirFry Duo Chef | CASO | £199.99 | 5.5L baskets | Dual/single oven hybrid |
| ProCook Air Fryer Health Grill | ProCook | £179 | 4.5L | Air fryer grill |

### Coverage Gap (vs Tavily)

- ❌ Missed: Cosori TurboBlaze ($85 Amazon price, 12K+ 5-star reviews) — Tavily had this prominently
- ❌ Missed: Ninja Double Stack XL detailed specs (presets, cost-to-run per 10 min)
- ❌ Missed: CNET/PCMag/Android Authority review article summaries
- ❌ Missed: Detailed wattage/power consumption comparisons
- ✅ Unique: BBC Good Food UK pricing (Ninja SL400UK, CASO, ProCook), Good Food star ratings, TODAY Shop editor rankings with function-by-function scores

### Consensus from PS Sources

- **BBC Good Food:** Cosori TurboBlaze 5/5 (single-drawer), Ninja Double Stack XL 5/5 (overall), Bosch Series 6 4.5/5 (ease of use)
- **TODAY:** Cosori TurboBlaze = best overall; Philips 2000 = runner-up; Instant Pot Vortex Plus = best tasting chicken & cookies
- **Serious Eats:** Instant Vortex Plus 6-Quart = #1 pick; Ninja AF101 = runner-up; Breville Smart Oven = best toaster oven
- **YouTube (Smart Home):** Cosori, Ninja, Instant Pot, Breville, Dash, Ninja DoubleStack, Typhur Dome — top 7
- **YouTube (Unbox Daily):** Instant Pot Vortex Plus, Ninja DZ550 Foodi, Breville BOV900BSS, Cuisinart, Philips Essential — top 5 Amazon bestsellers

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~14,000 chars (~3,500 tokens) | — | 1:1 |
| Summarization | — | ~1,000 chars (~250 tokens) | ~14:1 |
| Structured | — | ~1,200 chars (~300 tokens) | ~11.7:1 |
| Truncation (30%) | — | ~4,200 chars (~1,050 tokens) | ~3.3:1 |
| Hybrid | — | ~1,500 chars (~375 tokens) | ~9.3:1 |

### Key Observations

1. **Fewer results than Tavily (5 vs 10)** — Tavily returned more granular product-level data with prices
2. **Strong YouTube presence** — PS surface two YouTube channels (Smart Home, Unbox Daily) with ranked lists; Tavily favored written reviews
3. **Brand consensus converges on 3 leaders** — Cosori (TODAY/GF), Instant Pot (Serious Eats), Ninja (multiple) across both MCPs
4. **Price range wider in PS** — from Dash $72 to Breville $400; Tavily showed tighter mid-range focus ($90–$150)
5. **Structured compression preserves ranking lists well** — product tables are highly compressible without losing utility
6. **UK-specific brands only in PS** — ProCook, CASO Design, Bosch UK pricing — unique geographic coverage vs Tavily's US-centric results
