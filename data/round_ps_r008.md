# Round 8 Test Data — Parallel Search

> **Round ID:** R008
> **Keyword:** smart lighting system WiFi vs Zigbee which is better
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,936 ms |
| Results count | 8 (vs 10 from Tavily) |
| Top sources | Homey Blog, Reddit (homeassistant, hubitat), MOES, Hubitat Community, SmartThings Community, SuperBrightLEDs, YouTube |

### Comparison Summary: WiFi vs Zigbee

| Dimension | WiFi | Zigbee |
|---|---|---|
| Hub required | No | Yes |
| Power consumption | 4-10x higher | Lower |
| Device limit | Router-limited (30-50) | 200+ per hub |
| Setup difficulty | Easier (direct) | Harder (pairing) |
| Cost | Cheaper | Hub adds $40-80 |
| Best for | Small setups (<15) | Large homes (>15) |

### Consensus from PS Sources

- **WiFi is fine for small setups** (<15 bulbs, apartment living)
- **Zigbee scales better** — mesh network, no router congestion
- **Hubitat community says:** Zigbee/Z-Wave still preferred for reliability
- **Reddit consensus:** "For God's sake, stop using Wi-Fi smart home tech" (from The Smart Home Hook Up)
- **2026 update:** Matter bridging both protocols

### Coverage Gap (vs Tavily)

- ❌ **Missed:** Philips WiZ bulbs, Govee LED strips — Tavily had specific product examples
- ❌ **Missed:** Detailed comparison table with range/latency numbers
- ✅ **Unique find:** Facebook group discussion (Home Assistant community) — Tavily didn't return
- ✅ **Unique find:** SmartThings community thread on WiFi vs Zigbee drawbacks — more user-experience focused

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~16,000 chars (~4,000 tokens) | — | 1:1 |
| Summarization | — | ~1,100 chars (~275 tokens) | ~14.5:1 |
| Structured | — | ~1,300 chars (~325 tokens) | ~12.3:1 |
| Truncation (30%) | — | ~4,800 chars (~1,200 tokens) | ~3.3:1 |
| Hybrid | — | ~1,600 chars (~400 tokens) | ~10:1 |

### Key Observations

1. **PS results are more forum-focused** — Reddit, Hubitat, SmartThings community. Less product data, more user opinions
2. **Compression ratio lower than Tavily** (14.5:1 vs 15:1) — Less raw content, but more narrative content that's harder to compress
3. **Community content is less dense** — Forum posts have more filler text and repeated questions
4. **PS missed the structured comparison tables** that Tavily found, which affects Structurd compression quality
5. **YouTube content dominated both MCPs** — The Smart Home Hook Up video appeared in Tavily's top 10 with detailed affiliate links
