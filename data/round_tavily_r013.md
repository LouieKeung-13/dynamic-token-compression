# Round 13 Test Data — Tavily

> **Round ID:** R013
> **Keyword:** wireless earbuds with most 5 star reviews Amazon 2026 under $50
> **Keyword CN:** 2026年亚马逊50美元内五星好评最多的无线耳机
> **MCP Source:** Tavily Search (付费)
> **Test Date:** 2026-07-07
> **Type:** 评论挖掘 (Review Mining)
> **Session Context:** Current session ~12% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 6,540 ms |
| Results count | 10 |
| Top sources | YouTube (Picky Audio, multiple reviewers), Scarbir, SoundGuys, PCMag, RTINGS, TechGearLab, Forbes Vetted, Amazon |
| Key products identified | CMF Buds Pro 2, Soundcore P31i, Realme Buds Air 7, Sony WF-C510, QCY MeloBuds N70, Tozo NC20, SoundPEATS Air5 Pro, Huawei Freebuds SE 3, Baseus Bass BC1, Edifier TWS1 Pro 2 |

### Source Data Summary

| # | Source | URL | Content Type | Relevance |
|---|---|---|---|---|
| 1 | YouTube (Picky Audio) | youtube.com/watch?v=Vo8mmwH7Ir8 | Ranked review video (Mar 2026) | High — direct under-$50 ranking with custom scoring spreadsheet |
| 2 | YouTube (generic) | youtube.com/watch?v=2W98qgfhw1M | ANC under-$50 comparison | High — lists CMF Buds Pro 2, Tozo NC20, Soundpeats Air5 Pro, Soundcore P31i, QCY MeloBuds N70 |
| 3 | Scarbir | scarbir.com/guide/best-sounding-wireless-earphones-50-dollar | Curated guide (Jul 2026) | High — detailed single-author testing methodology, 6 ranked picks + honorable mentions |
| 4 | SoundGuys | soundguys.com/the-best-wireless-earbuds-under-50-156056 | Expert editorial (Apr 2026) | High — 5 picks with price history, technical testing data, notable mentions |
| 5 | PCMag | pcmag.com/picks/the-best-cheap-wireless-earbuds | Editor's choice roundup | High — budget category with pricing links, waterproof/ANC subcategories |
| 6 | RTINGS | rtings.com/headphones/reviews/best/wireless-bluetooth-earbuds-under-50 | Lab-tested rankings | Medium — mentions CMF Buds Pro 2 in popular list but no detailed under-$50 breakdown |
| 7 | TechGearLab | techgearlab.com/topics/audio/best-wireless-earbuds | Expert lab review | Low — broader price range, CMF Buds 2 Plus and EarFun Air Pro 4 in list |
| 8 | Forbes Vetted | forbes.com/sites/forbes-personal-shopper/article/the-best-wireless-earbuds | Expert editorial | Low — premium-focused picks ($100-300+ range), under-$50 not a category |
| 9 | Amazon | amazon.com/Best-Bluetooth-Earbuds-Under-50 | Product listings | Medium — raw product data, TAGRY, generic BT 5.4 brands visible |

### Key Products (Top 5 Detailed)

| Rank | Product | Brand | Price | Rating | Key Features | Source |
|---|---|---|---|---|---|---|
| 1 | **CMF Buds Pro 2** | CMF (Nothing) | ~$40-50 | Not specified | Hybrid adaptive ANC up to 56dB, dual drivers, Bluetooth 6.0, LDAC, 6 AI mics, IPX5, wireless charging, companion app with EQ | YouTube (Picky Audio #1), YouTube (general #1) |
| 2 | **Soundcore P31i / R60i NC** | Anker/Soundcore | Under $50 | Not specified | 8hr battery, good ANC, AI live translation, 62 sound effects, IP55, customizable touch controls | Scarbir (#1), SoundGuys (honorable) |
| 3 | **Realme Buds Air 7** | Realme | Under $50 | Not specified | 8hr battery w/ANC on, metallic case, IP55, multipoint, dual-device, solid call quality | Scarbir (#2 runner-up) |
| 4 | **Sony WF-C510** | Sony | Under $50 | Not specified | 11hr single-charge battery, physical buttons, multipoint, custom EQ via Sony Connect app, no ANC | Scarbir (#3 best sound), SoundGuys (honorable) |
| 5 | **QCY MeloBuds N70** | QCY | ~$35-60 | Not specified | 56dB hybrid ANC, 6 sensors, dual drivers, BT 6.0, LDAC, wireless charging, 6 AI mics, IPX5 | YouTube (Picky Audio #5), Scarbir (calls pick) |

**Additional notable products from Tavily results:**
- Tozo NC20 — ANC, 7+ hr battery, ~$40 (SoundGuys notable mention)
- SoundPEATS Air5 Pro — featured in YouTube comparison
- Huawei Freebuds SE 3 — half-in-ear design, 9hr battery, excellent call quality (Scarbir #4)
- Baseus Bass BC1 — clip-on open-ear, $20-40, IP55, multipoint (Scarbir #5)
- Edifier TWS1 Pro 2 — 75% noise reduction, IP54, $49.99 (SoundGuys ANC pick)
- JLab JBuds Mini — $39.99, keychain case, 3.3g each, IP55, no ANC (SoundGuys small ears pick)
- EarFun Air Pro 4+ — ~$40-50, PCMag Editors' Choice (PCMag)
- Moondrop Space Travel — $24.99, MDAQS score 4.9/5 (SoundGuys sound quality pick)
- TAGRY — 60H playback, LED display, IPX5 (Amazon Best Sellers)
- TOZO A1 — Bluetooth 5.3, IPX5, 2-mic AI calls (Amazon Best Sellers)

### Coverage Gap (vs PS line)

- ⚠️ **Tavily provides richer product detail than PS** — Scarbir/SoundGuys extracted from Tavily results include specific specs (battery hours, ANC dB, IP rating, Bluetooth version)
- ❌ **Still no Amazon review counts/star ratings** — same fundamental gap as PS line; Tavily web search cannot surface Amazon review volume data
- ⚠️ **Better brand diversity** — Tavily surfaced QCY, Realme, Huawei, Baseus, EarFun, Moondrop which PS missed
- ✅ **CMF (Nothing) dominates Tavily rankings** — appears as #1 in 2 YouTube comparisons; PS line did not emphasize this brand
- ❌ **Price precision mixed** — Scarbir gives approximate ranges ("$35 to $60" for QCY N70) but no exact Amazon prices; SoundGuys lists MSRP for some products
- ✅ **More technical specs available** — Tavily results include ANC dB ratings, Bluetooth versions, codec support (LDAC), driver types, sensor counts
- ❌ **No temporal trend data** — cannot determine which products gained/lost 5-star review volume in 2026

### Tavily Coverage Summary

| Source Type | Count | Quality |
|---|---|---|
| Curated guides | 2 (Scarbir, SoundGuys) | Excellent — detailed specs, testing methodology, price history |
| Video reviews | 2 (YouTube Picky Audio, YouTube ANC) | High — direct ranking with custom scoring spreadsheet |
| Editor's choice | 2 (PCMag, TechGearLab) | Good — structured picks with pricing |
| Lab-tested | 1 (RTINGS) | Medium — brand mentions without under-$50 breakdown |
| Editorial | 1 (Forbes Vetted) | Low — premium-focused, irrelevant to budget constraint |
| Amazon live | 1 (Product listings) | Medium — raw product data, no review metrics |

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~35,000 chars (~8,750 tokens) | — | 1:1 |
| Summarization | — | ~2,000 chars (~500 tokens) | ~17.5:1 |
| Structured | — | ~2,200 chars (~550 tokens) | ~15.9:1 |
| Truncation (30%) | — | ~10,500 chars (~2,625 tokens) | ~3.3:1 |
| Hybrid | — | ~2,500 chars (~625 tokens) | ~14.0:1 |

### Key Observations

1. **Tavily yields more structured product data than PS** — Scarbir and SoundGuys articles contain detailed specs (battery hours, ANC dB, IP ratings, Bluetooth versions) that PS line lacked entirely
2. **CMF (Nothing) is the Tavily standout brand** — CMF Buds Pro 2 ranks #1 in 2 YouTube comparisons and appears in RTINGS popular list; this brand dominance is a compressible signal
3. **Forbes Vetted is completely off-topic** — premium picks ($250+) should be pruned in any compression strategy; contributes zero signal to under-$50 query
4. **RTINGS has minimal under-$50 content** — mentions CMF Buds Pro 2 in a "popular" list but no dedicated under-$50 breakdown; lower priority for retention
5. **Review mining remains impossible via Tavily** — keyword specifically asks for "most 5 star reviews" but zero results contain Amazon review counts or star rating distributions; same fundamental limitation as PS line
6. **Video reviews (YouTube) are high-value sources** — Picky Audio's custom scoring spreadsheet approach provides quantitative rankings that written reviews lack
7. **Hybrid compression should prioritize** — Scarbir's July 2026 guide + SoundGuys Apr 2026 guide + YouTube rankings, while dropping Forbes Vetted and RTINGS generic mentions
8. **Brand concentration is higher than PS line** — Anker/Soundcore, CMF/Nothing, and Sony dominate the under-$50 conversation; fewer long-tail brands than PS results
9. **Response time was slower (6,540ms vs ~3,500ms PS)** — Tavily advanced search took nearly 2x longer than parallel search, impacting latency budget
