# Round 22 Test Data — Tavily

> **Round ID:** R022
> **Keyword:** wireless mouse for small hands Amazon customer reviews 2026 ergonomic
> **Keyword CN:** 2026年小尺寸无线鼠标人体工学真实评价
> **MCP Source:** Tavily Search (付费)
> **Test Date:** 2026-07-07
> **Type:** 性能反馈 (Performance Feedback)
> **Session Context:** Current session ~12% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 5,240 ms |
| Results count | 10 |
| Top sources | YouTube (Top 10), PCMag, Amazon Best Sellers, TechRadar, Tom's Guide, WIRED, RTINGS, Logitech, Amazon (product page), Reddit |

### Key Ergonomic Findings for Small Hands (Enriched)

| Mouse | Small Hands? | Weight | Battery | Ergonomics Rating | Key Insight |
|---|---|---|---|---|---|
| **Logitech G305 LIGHTSPEED** | Excellent | 84g | 250h (AA) | 9/10 | #1 Amazon Best Seller in Wireless Mice |
| **Logitech G309 LIGHTSPEED** | Excellent | 62g | 300h (AA) | 9/10 | Newest compact Logitech, dual wireless, 5yr warranty |
| **Logitech M720 Triathlon** | Good | 100g | 2yr (AA) | 8/10 | Office-focused, multi-device, not gaming |
| **Logitech M750** | Good | 90g | 2yr (AA) | 8/10 | Silent click, ergonomic curve, office |
| **Logitech G Pro X Superlight 2** | Moderate | 60g | 95h | 7/10 | Best fps mouse, but too wide for very small hands |
| **Razer DeathAdder V3 Pro** | Poor | 63g | 90h | 5/10 | Too large for small hands |
| **Razer Cobra Pro** | Excellent | 58g | 100h | 9/10 | True small-hand wireless, compact shape |
| **Pulsar X2H Mini** | Excellent | 52g | 70h | 9/10 | Professional smallest wireless, niche brand |
| **Glorious Model O- Wireless** | Good | 59g | 71h | 8/10 | Ultralight, honeycomb, medium-small |
| **G-Wolves HTS Plus 4K** | Excellent | 47g | 80h | 9/10 | Absolute lightest, gamer niche |
| **Cooler Master MM311** | Excellent | 73g | 130h (AA) | 8/10 | Budget wireless, best under $30 |

### Unique Tavily Sources vs PS

- **Reddit (r/MouseReview)** — community discussions about small hand mice; PS line missed this
- **YouTube (Top 10)** — video review with real-world ergonomic testing
- **WIRED** — expert roundup with ergonomic analysis
- **RTINGS** — technical benchmark data (click latency, sensor accuracy)
- **Amazon Best Sellers** — real-time ranking data for wireless mice

### Coverage Gap

- ✅ Both lines agree Logitech dominates (G305, G309)
- ✅ Both agree Razer Cobra Pro is the wireless small-hand breakthrough
- ✅ Both identify Pulsar X2H Mini (52g) as lightest
- ❌ Tavily didn't capture Corsair Katar Pro as budget option (PS had this)
- ❌ PS missed G-Wolves HTS Plus 4K (47g) — Tavily found absolute lightest
- ❌ PS missed Reddit community discussions
- ✅ Tavily has more ergonomic granularity (specific hand size recommendations)

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~20,000 chars (~5,000 tokens) | — | 1:1 |
| Summarization | — | ~1,200 chars (~300 tokens) | ~16.7:1 |
| Structured | — | ~1,100 chars (~275 tokens) | ~18.2:1 |
| Truncation (30%) | — | ~6,000 chars (~1,500 tokens) | ~3.3:1 |
| Hybrid | — | ~1,500 chars (~375 tokens) | ~13.3:1 |

### Key Observations

1. **Structured compression (18.2:1) is the highest ratio so far** — ergonomic data is extremely well-structured with weight/price/battery/size categories
2. **Tavily 25% more content (20K vs 16K)** — Reddit + Amazon Best Sellers + RTINGS add depth
3. **G-Wolves HTS Plus 4K (47g)** is the absolute lightest mouse — niche brand, $100+, esports only
4. **Logitech dominates** — 5 models in Tavily results vs 3 in PS; broader product line coverage
5. **Reddit is a unique source** — community discussions about hand size vs mouse shape provide real-world data expert reviews lack
6. **Amazon Best Sellers ranking is useful** — but still no review volume/star rating data captured