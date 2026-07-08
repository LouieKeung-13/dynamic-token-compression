# Round 2 Test Data — Tavily

> **Round ID:** R002
> **Keyword:** smart plug with energy monitoring Alexa compatible best rated
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 4,534 ms |
| Results count | 10 |
| Top sources | Amazon, Wirecutter, Emporia, Engadget, CNET, PCMag, SmartHomeScene, DeviceHaven, Reddit |

### Key Products

| Product | Price | Key Features | Rating |
|---|---|---|---|
| **Kasa Smart Plug Mini EP25** | $38/4-pack | Energy monitoring, Away Mode, Alexa/Google/HomeKit | Top pick (Wirecutter) |
| **Emporia Smart Plug** | ~$20/1-pack | Real-time energy monitoring, Alexa/Google | 4.2★ (645) |
| **Govee Smart Plug** | ~$25/4-pack | Energy monitoring, WiFi+BT, no hub, ETL/FCC | 4.6★ (1,111) |
| **TP-Link Kasa HS110** | ~$20/1-pack | Energy monitoring, scheduling, Alexa/Google/Cortana | 4.2★ (1,155) |
| **Amazon Smart Plug** | ~$25/1-pack | Simple, Alexa-only, no energy monitoring | Certified for Humans |
| **Linkind Matter Plug** | ~$30/4-pack | Matter protocol, local LAN, Apple Home/Alexa/Google | — |
| **NOUS A1Z** | — | Zigbee 3.0, energy meter, overload protection | — |
| **Thirdreality E2** | ~$25/2-pack | Zigbee 3.0, reliable alternative to Tuya TS011F | — |

### Spec Summary

- **Protocols:** WiFi (2.4GHz), Zigbee 3.0, Matter
- **Max load:** 15A / 1800W (standard)
- **Certifications:** ETL, FCC, UL
- **Compatibility:** Alexa (most common), Google Home, Apple HomeKit (Kasa), SmartThings, Cortana
- **Key features:** Real-time energy monitoring (kWh), scheduling, Away Mode, voice control
- **Price range:** $10-38 per plug (varies by pack size)

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~40,000 chars (~10,000 tokens) | — | 1:1 |
| Summarization | — | ~2,000 chars (~500 tokens) | ~20:1 |
| Structured | — | ~2,500 chars (~625 tokens) | ~16:1 |
| Truncation (30%) | — | ~12,000 chars (~3,000 tokens) | ~3.3:1 |
| Hybrid | — | ~3,000 chars (~750 tokens) | ~13:1 |

**Note:** This round included full Amazon product pages with detailed specs (certifications, ratings, warranty). Highest raw content density so far.
