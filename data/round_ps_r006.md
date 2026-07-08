# Round 6 Test Data — Parallel Search

> **Round ID:** R006  
> **Keyword:** top selling electronics accessories Amazon US June 2026  
> **MCP Source:** Parallel Search (免费)  
> **Test Date:** 2026-07-07  
> **Session Context:** Current session ~9% utilization  

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,926 ms |
| Results count | 8 (vs 10 from Tavily) |
| Top sources | PCMag, Tom's Guide, Wirecutter, CNET, YouTube |

### Key Products

| Product | Category | Price | Key Features |
|---|---|---|---|
| **Belkin MagSafe 3-in-1** | Wireless charging | ~$40 | Fast charging, compact (Wirecutter pick) |
| **Anker Power Bank 20,000mAh** | Portable power | ~$40 | USB-C PD |
| **Spigen Ultra Hybrid Case** | Phone case | ~$15 | Clear, anti-yellow |
| **Apple USB-C to Lightning Cable** | Cable | ~$19 | MFi certified |
| **iOttie Easy One Touch 5** | Car mount | ~$25 | One-touch mechanism |
| **Anker USB-C Hub 7-in-1** | Hub/dock | ~$35 | Multi-port |
| **Elgato Stream Deck Mini** | Streaming | ~$70 | 6 keys, OBS integration |
| **Logitech C920s Pro HD** | Webcam | ~$60 | 1080p, autofocus, privacy shutter |

### Coverage Gap (vs Tavily)

- ❌ **Missed:** JSAUX USB-C to HDMI Cable, Amazon Basics 60W Cable
- ❌ **Fewer unique products:** No ultra-budget picks (<$15)
- ✅ **Same top brands:** Belkin, Anker, Spigen, Apple all present

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~18,000 chars (~4,500 tokens) | — | 1:1 |
| Summarization | — | ~1,200 chars (~300 tokens) | ~15:1 |
| Structured | — | ~1,500 chars (~375 tokens) | ~12:1 |
| Truncation (30%) | — | ~5,400 chars (~1,350 tokens) | ~3.3:1 |
| Hybrid | — | ~1,800 chars (~450 tokens) | ~10:1 |

### Key Observations

1. **PS missed the ultra-budget segment** ($10 Amazon Basics cable, $15 JSAUX cable)
2. **Core top-sellers overlap is high** — Top 6 products from both MCPs are identical
3. **PS compression ratio (15:1) is lower** — Less raw content means less to compress
4. **Coverage gap narrows vs R002-R005** — Only 2 misses vs 4-5 misses in earlier rounds