# Round 6 Test Data — Tavily

> **Round ID:** R006  
> **Keyword:** top selling electronics accessories Amazon US June 2026  
> **MCP Source:** Tavily (付费)  
> **Test Date:** 2026-07-07  
> **Session Context:** Current session ~9% utilization  

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 3,174 ms |
| Results count | 10 |
| Top sources | Amazon, YouTube, Walmart, Reddit, PCMag, CNET, Engadget, The Verge |

### Key Products

| Product | Category | Price | Key Features |
|---|---|---|---|
| **Anker Power Bank 20,000mAh** | Portable power | ~$40 | USB-C PD, fast charging |
| **Belkin MagSafe 3-in-1** | Wireless charging | ~$40 | Fast charging, compact |
| **Spigen Ultra Hybrid Case** | Phone case | ~$15 | Clear, anti-yellow, drop protection |
| **JSAUX USB-C to HDMI Cable** | Cable/adapter | ~$15 | 4K@60Hz, PD 100W pass-through |
| **Apple USB-C to Lightning Cable** | Cable | ~$19 | MFi certified |
| **iOttie Easy One Touch 5** | Car mount | ~$25 | One-touch, dashboard/windshield |
| **Anker USB-C Hub 7-in-1** | Hub/dock | ~$35 | 4K HDMI, SD card, 100W PD |
| **Elgato Stream Deck Mini** | Streaming | ~$70 | 6 keys, OBS integration |
| **Logitech C920s Pro HD** | Webcam | ~$60 | 1080p, autofocus, privacy shutter |
| **Amazon Basics 60W USB-C Cable** | Cable | ~$10 | Braided, MFi |

### Category Breakdown

| Category | Count | Price Range | Trend |
|---|---|---|---|
| Power banks | 2 | $20-40 | >20,000mAh becoming standard |
| Cables & adapters | 3 | $10-19 | Braided, MFi |
| Phone cases | 1 | ~$15 | Anti-yellow |
| Wireless chargers | 1 | ~$40 | MagSafe 3-in-1 |
| Car mounts | 1 | ~$25 | One-touch |
| Hubs & docks | 1 | ~$35 | Multi-port |
| Webcams & streaming | 2 | $60-70 | 1080p as entry standard |

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~32,000 chars (~8,000 tokens) | — | 1:1 |
| Summarization | — | ~1,800 chars (~450 tokens) | ~17.8:1 |
| Structured | — | ~2,200 chars (~550 tokens) | ~14.5:1 |
| Truncation (30%) | — | ~9,600 chars (~2,400 tokens) | ~3.3:1 |
| Hybrid | — | ~2,500 chars (~625 tokens) | ~12.8:1 |

### Key Observations

1. **Accessories data is diverse** — 7 categories in 10 results  
2. **Top-seller data has more bullet lists than narrative** — Structured compression performs well  
3. **Summarization still leads** at ~17.8:1 for cross-category content  
4. **PS returned 8 vs Tavily's 10** (missed Amazon Basics cable and JSAUX cable)  
5. **Core best-seller overlap is high** — Top 6 products appeared in both MCPs