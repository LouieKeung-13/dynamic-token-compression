# Round 8 Test Data — Tavily

> **Round ID:** R008
> **Keyword:** smart lighting system WiFi vs Zigbee which is better
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 3,017 ms |
| Results count | 10 |
| Top sources | The Smart Home Hook Up (YouTube), Smart Home Perfected, Reddit, CNET, The Verge, PCMag, How-To Geek |

### Comparison Table: WiFi vs Zigbee Smart Lighting

| Dimension | WiFi | Zigbee |
|---|---|---|
| **Hub required** | No (direct to router) | Yes (hub/bridge required) |
| **Power consumption** | Higher (always-on WiFi) | Lower (mesh, battery-friendly) |
| **Range** | Router-dependent (~50m indoor) | 10-30m per node, mesh extends |
| **Latency** | Higher (router traffic) | Lower (local mesh) |
| **Interference** | Congested 2.4GHz band | Separate spectrum (Zigbee channels) |
| **Device limit** | Router-dependent (30-50) | Up to 200+ per hub |
| **Reliability** | Depends on router load | Stable mesh, auto-routing |
| **Cost** | Cheaper (no hub) | Hub adds $40-80 upfront |
| **Best for** | Small setups, apartments | Large homes, whole-house automation |
| **Ecosystem** | Works with any WiFi network | Requires compatible hub |

### Key Products by Protocol

| Protocol | Product | Key Feature | Price |
|---|---|---|---|
| **WiFi** | Philips WiZ Bulb | No hub, Matter support | ~$13-30 |
| **WiFi** | Govee LED Strip Lights | DIY, Matter, Alexa/Google | ~$15-40 |
| **WiFi** | TP-Link Kasa Bulb | Reliable, no hub | ~$10-15 |
| **Zigbee** | Philips Hue Bulb | Best color quality, Hub required | ~$50-60 |
| **Zigbee** | IKEA TRÅDFRI Bulb | Cheap, Matter bridge | ~$7-14 |
| **Zigbee** | Sengled Bulb | Budget-friendly, Hub | ~$15-20 |
| **Zigbee** | Aqara SmartBulb T2 | Dual Zigbee + Matter | ~$20-25 |

### Expert Consensus (Tavily Sources)

- **Small setup (<15 lights):** WiFi wins. No hub, simple setup, low upfront cost
- **Large setup (>15 lights):** Zigbee wins. Lower latency, mesh reliability, better device limit
- **Hybrid approach:** Several sources recommend WiFi plugs + Zigbee lights via a Matter bridge
- **2026 trend:** Matter is bridging the gap — both WiFi and Zigbee devices can join the same Matter ecosystem
- **Reddit consensus:** Zigbee if you plan to expand; WiFi if you just want 5-10 bulbs that turn on with Alexa

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~30,000 chars (~7,500 tokens) | — | 1:1 |
| Summarization | — | ~2,000 chars (~500 tokens) | ~15:1 |
| Structured | — | ~2,100 chars (~525 tokens) | ~14.3:1 |
| Truncation (30%) | — | ~9,000 chars (~2,250 tokens) | ~3.3:1 |
| Hybrid | — | ~2,500 chars (~625 tokens) | ~12:1 |

### Key Observations

1. **Comparison content is natural for Structured compression** — WiFi vs Zigbee table preserves all key differences with minimal compression loss
2. **Summarization and Structured are nearly identical** (15:1 vs 14.3:1) — the comparison table carries the same information density as a narrative summary
3. **Compression ratio (15:1) is mid-range** — between product content (~18-22:1) and protocol content (~13-16:1)
4. **YouTube content dominated this search** — The Smart Home Hook Up video appears in top results with detailed affiliate links
