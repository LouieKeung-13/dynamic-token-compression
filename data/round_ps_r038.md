# Round 38 Test Data — PS Test

> **Round ID:** R038
> **Keyword:** what is selling well on Amazon US electronics 2026 trending categories
> **Keyword CN:** 亚马逊美国电子产品2026年畅销品类与趋势
> **MCP Source:** Tavily Search (付费)
> **Test Date:** 2026-07-07
> **Type:** 社媒趋势 (Social Media Trend)

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | ~5,683 ms |
| Results count | 5 (search) + 2 (extract) |
| Top sources | Glimpse (meetglimpse.com), MEGAFICUS, Printify, CJ Dropshipping, YouTube (AskJimmySmith) |

### Key Findings

| Topic/Source | Details |
|---|---|
| **Glimpse — 100 Most Searched Products on Amazon (Feb 2026)** | Based on 12B+ Amazon search keywords; weekly refreshed dataset; most top searched products are consumer electronics |
| **Top searched electronics by volume (30-day)** | Laptop (#1 overall); Fire Stick (#4); Fire TV Stick (#15, 417K searches/mo); iPhone 16 (#14, 445K); Xbox (#16, 391K); Nintendo Switch (#22, 269K); Headphones (#23, 265K); AirPods (#26, 239K); Gaming PC (#35, 129K); MacBook Air (#38, 123K); Kindle Paperwhite (#40, 115K) |
| **Electronics category breakdown** | 24% of top searched products are consumer electronics; ~13% kitchen & food; 11% personal care; 10% home essentials; 6.5% vitamins/supplements |
| **MEGAFICUS — Electronics Best Sellers** | Security Camera Subscription Plan, Apple AirTag, Apple AirPods Wireless Earbuds, Amazon Fire TV Stick, Streaming Stick, Wired On-Ear Headphones, Apple EarPods Headphones, Charging Station |
| **CJ Dropshipping — Global E-commerce 2026** | Electronics is #1 global e-commerce category by online sales; online retail projected >22% of all retail worldwide by 2026 |

### Trending Patterns

| Pattern | Details |
|---|---|
| **Streaming devices remain king** | Fire Stick/Fire TV Stick appear in both search volume (#4/#15) and best seller lists; consistent across multiple sources |
| **Apple ecosystem dominance** | AirPods (#26), iPhone 16 (#14), iPhone 15 (#21), iPhone 13 (#24), MacBook Air (#38) all rank in top 40; AirPods Pro 2 (#79) and AirPods 4 (#85) also present |
| **Gaming hardware strong** | Xbox (#16), Nintendo Switch (#22), Nintendo Switch 2 (#37), Gaming PC (#35), PlayStation 5 (#66), Xbox Controller (#73), Xbox Series X (#74) |
| **Wireless audio boom** | Headphones (#23), AirPods (#26), JBL (#29), Bluetooth Speaker (#64) — audio products cluster in top 65 |
| **Smart home integration** | Ring Doorbell (#90), Ring Camera (#92), AirTag (#84), Security Camera Subscription (#1 best seller per MEGAFICUS) |
| **USB-C as universal connector** | USB-C to USB-C cable (#72, 46K searches/mo) reflects industry-wide Lightning-to-USB-C transition |
| **Electric mobility rising** | Electric Bike (#54, 65K), Electric Scooter (#65, 51K) — emerging category gaining traction |

### Product Categories Emerging

| Category | Description |
|---|---|
| **Consumer electronics (24% of searches)** | Laptops, phones, tablets, wearables — highest volume category |
| **Streaming & media devices** | Fire Stick, Fire TV Stick, Roku (#31) — Amazon-owned devices dominate |
| **Wireless audio** | AirPods, JBL, Bluetooth speakers — personal audio remains hot |
| **Gaming** | Consoles (PS5, Xbox, Switch), controllers, gaming PCs — sustained demand |
| **Smart home security** | Ring cameras/doorbells, AirTags, subscription security plans |
| **Portable power & charging** | Charging stations, batteries (#33), SD cards (#45) |
| **Electric personal transport** | E-bikes, e-scooters — emerging category with 50K+ monthly searches |

### Sourcing Signal

- **Glimpse** aggregates 12B+ Amazon search keywords with weekly updates; search volume data from past 30 days
- **MEGAFICUS** provides Amazon FBA best-seller rankings by category with competitive analysis
- **CJ Dropshipping** offers global e-commerce category rankings with regional insights (US, EU, SE Asia, Australia)
- **Printify** identifies top-selling categories with POD (Print on Demand) opportunities
- **YouTube (AskJimmySmith)** provides seller-level perspective on 7-figure categories and Keepa-based product research
- **Selection approach**: cross-reference search volume data with best-seller rankings and third-party seller insights for triangulation

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~9,200 chars (~2,300 tokens) | — | 1:1 |
| Summarization | — | ~620 chars (~155 tokens) | ~14.8:1 |
| Structured | — | ~530 chars (~133 tokens) | ~17.3:1 |
| Truncation (30%) | — | ~2,760 chars (~690 tokens) | ~3.3:1 |
| Hybrid | — | ~850 chars (~213 tokens) | ~10.8:1 |

### Key Observations

1. **Structured 17.3:1 — best compression for search-volume-rich data**
2. **Consumer electronics = 24% of Amazon searches** — nearly 1 in 4 top searches is electronics-related, confirming category dominance
3. **Fire Stick ecosystem** — Fire Stick (#4) and Fire TV Stick (#15) together account for 458K monthly searches; Amazon owns 4 of top 8 streaming spots
4. **Apple multi-product presence** — 6+ Apple products in top 100 searches (iPhone 16/15/13, AirPods 4/Pro 2, MacBook Air, AirTag)
5. **Gaming cluster** — 7 gaming-related products in top 100 (Xbox, Switch, PS5, Gaming PC, controllers), showing sustained demand
6. **USB-C transition quantified** — USB-C to USB-C cable at #72 (46K searches/mo) proves industry shift is measurable
7. **Emerging mobility category** — E-bikes (#54) and e-scooters (#65) with 50-65K monthly searches represent new growth vector
8. **Response time** — 5,683ms total (4,572ms search + 1,111ms extract); moderate-high latency due to dual-source extraction
9. **Data richness advantage** — Glimpse's 12B+ keyword database provides granular search volume not available in competitor sources
