# Round 2 Test Data — Parallel Search

> **Round ID:** R002
> **Keyword:** smart plug with energy monitoring Alexa compatible best rated
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 2,254 ms |
| Results count | 6 (vs 10 from Tavily) |
| Top sources | CNET, Wirecutter, YouTube, Amazon, PCMag, Reddit |

### Key Products

| Product | Price | Key Features | Rating |
|---|---|---|---|
| **Kasa Smart Plug Mini EP25** | ~$10/plug | Multi-platform, energy monitoring | Top pick (Wirecutter) |
| **Emporia Smart Plug** | — | Alexa+Google, energy monitoring | — |
| **Amazon Smart Plug** | ~$25 | Alexa-only, no energy monitoring | Certified for Humans |
| **Govee Smart Plug** | — | WiFi+BT, energy monitoring, no hub | — |

### Coverage Gap (vs Tavily)

- ❌ **Missed entirely:** Linkind Matter Plug, NOUS A1Z, Thirdreality E2, TP-Link Kasa HS110 (old model)
- ❌ **Missed detail:** Govee specific pricing, Emporia review count
- ✅ **Unique finds:** YouTube "You don't want these smart plugs" (FTC, consumer protection angle)

### Spec Summary

- **Protocols:** WiFi (2.4GHz) only — no Zigbee or Matter plugs found
- **Max load:** 15A / 1800W
- **Certifications:** ETL, FCC
- **Compatibility:** Alexa, Google Home, Apple HomeKit (Kasa)
- **Key features:** Energy monitoring (kWh), scheduling, Away Mode
- **Price range:** $10-25 per plug

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~15,000 chars (~3,750 tokens) | — | 1:1 |
| Summarization | — | ~1,200 chars (~300 tokens) | ~12.5:1 |
| Structured | — | ~1,500 chars (~375 tokens) | ~10:1 |
| Truncation (30%) | — | ~4,500 chars (~1,125 tokens) | ~3.3:1 |
| Hybrid | — | ~1,800 chars (~450 tokens) | ~8.3:1 |

### Key Observations

1. **PS returned only 6 results vs Tavily's 10** — This is the largest gap so far
2. **PS missed the entire Zigbee/Matter plug segment** — No Linkind, NOUS, or Thirdreality
3. **YouTube result about FTC scam plugs is unique content** — PS found a consumer protection angle Tavily didn't
4. **PS compression ratio (12.5:1) is lower** — Less raw content means less to compress, but also means missing data

---

## Round 2 Summary

| Metric | Tavily | PS |
|---|---|---|---|
| Results | 10 | 6 |
| Speed | 4,534 ms | 2,254 ms |
| Summarization ratio | ~20:1 | ~12.5:1 |
| Coverage breadth | Matter + Zigbee + WiFi | WiFi only |
