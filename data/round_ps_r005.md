# Round 5 Test Data — Parallel Search

> **Round ID:** R005
> **Keyword:** best smart home devices 2026 US under $50
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 2,152 ms |
| Results count | 7 (vs 10 from Tavily) |
| Top sources | PCMag, TechRadar, Tom's Guide, CNET, Wirecutter, Amazon, YouTube |

### Key Products

| Product | Price | Key Features |
|---|---|---|---|
| **Kasa Smart Plug Mini EP25** | ~$10/plug | Multi-platform, energy monitoring |
| **Wyze Bulb Color** | ~$20 | No hub required, Alexa/Google |
| **Govee LED Strip Lights** | ~$15 | DIY lighting, Matter compatibility |
| **Amazon Smart Plug** | ~$25 | Alexa-only, simple setup |
| **SwitchBot Hub Mini** | ~$38 | Infrared remote, universal control |
| **Eufy Security SmartTrack Card** | ~$30 | Bluetooth tracker |
| **TP-Link Tapo L530E Bulb** | ~$12 | Smart bulb, Wi-Fi |

### Coverage Gap (vs Tavily)

- ❌ **Missed entirely:** Blink Wired Doorbell 2K+, Flic Twist, IKEA Dirigera Hub, Philips WiZ line, SwitchBot Mini (non-hub)
- ✅ **Unique find:** Eufy Security SmartTrack Card (Tavily didn't return this)

### Key Observations

1. **Price-boundary queries expose PS weaknesses** — Searching "under $50" but missing the Blink doorbell at exactly $49.99 is a significant gap
2. **PS missed the entire video doorbell and smart button categories** — Two whole product categories
3. **SwitchBot Hub Mini (infrared) is a different product** — Tavily returned SwitchBot Mini (button pusher), PS returned SwitchBot Hub Mini (IR remote)

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~16,000 chars (~4,000 tokens) | — | 1:1 |
| Summarization | — | ~1,000 chars (~250 tokens) | ~16:1 |
| Structured | — | ~1,200 chars (~300 tokens) | ~13.3:1 |
| Truncation (30%) | — | ~4,800 chars (~1,200 tokens) | ~3.3:1 |
| Hybrid | — | ~1,400 chars (~350 tokens) | ~11.4:1 |
