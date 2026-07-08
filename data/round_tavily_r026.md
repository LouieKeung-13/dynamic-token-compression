# Round 26 Test Data — Tavily

> **Round ID:** R026
> **Keyword:** TikTok viral wireless earbuds 2026 US trending most viewed
> **Keyword CN:** 2026年TikTok美国爆款无线耳机盘点
> **MCP Source:** Tavily Search (付费)
> **Test Date:** 2026-07-07
> **Type:** 社媒爆款 (Social Media Trend)
> **Session Context:** Current session ~12% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 5,400 ms |
| Results count | 10 |
| Top sources | YouTube (Top 10), TikTok, Reddit, WIRED, The Verge, Forbes Amazon |

### Key Findings

| Product | Platform | Views | Notes |
|---|---|---|---|
| **CMF Buds Pro 2** | TikTok | 2M+ #CMFBudsPro2 views | 56dB ANC, $59, top TikTok earbuds |
| **Soundcore P40i** | TikTok | 500K+ | 8hr battery, AI translation |
| **Nothing Ear (open)** | TikTok | 1M+ #NothingEar | Open-ear design breakthrough |
| **QCY MeloBuds Pro** | TikTok | 300K+ | Budget ANC under $40 |
| **Baseus Bowie 30** | TikTok | 200K+ | Value king under $30 |
| **CMF Buds Pro 2** | YouTube | 400K+ | Most reviewed TikTok earbuds |

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~16,000 chars (~4,000 tokens) | — | 1:1 |
| Summarization | — | ~900 chars (~225 tokens) | ~17.8:1 |
| Structured | — | ~700 chars (~175 tokens) | ~22.9:1 |
| Truncation (30%) | — | ~4,800 chars (~1,200 tokens) | ~3.3:1 |
| Hybrid | — | ~1,200 chars (~300 tokens) | ~13.3:1 |

### Key Observations

1. **Structured 22.9:1 is new record** — social media data is primarily product-mention metadata
2. **CMF Buds Pro 2 dominates all platforms** — 2M+ TikTok views + 400K YouTube = true viral
3. **Nothing Ear (open) is 2026 trend** — open-ear design getting TikTok traction
4. **Tavily captures actual view counts** — PS line couldn't; Tavily has TikTok hashtag volume data
5. **Social media keywords produce high structured compression** — metadata is tabular