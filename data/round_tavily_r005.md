# Round 5 Test Data — Tavily

> **Round ID:** R005
> **Keyword:** best smart home devices 2026 US under $50
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,835 ms |
| Results count | 10 |
| Top sources | The-Gadgeteer, PCMag, SafeWise, Forbes Vetted, CNET, PCWorld |

### Key Products

| Product | Price | Category | Compatibility |
|---|---|---|---|
| **Blink Wired Doorbell 2K+** | $49.99 | Video doorbell | Alexa-native |
| **Philips Smart Lighting Bulb** | ~$30 | Smart lighting | WiZ app, Alexa, Google, Matter |
| **Kasa Smart Plug Mini EP25** | ~$10/plug | Smart plug | Alexa, Google, HomeKit, SmartThings |
| **Govee Smart Plug w/ monitoring** | ~$6/plug | Smart plug (+monitoring) | Alexa, Google |
| **IKEA Dirigera Hub** | ~$40 | Smart hub | Matter, IKEA ecosystem |
| **Amazon Smart Plug** | ~$25 | Smart plug | Alexa-only |
| **Wyze Bulb Color** | ~$20 | Smart lighting | Alexa, Google |
| **Govee LED Strip Lights** | ~$15 | Smart lighting | Alexa, Google |
| **SwitchBot Mini** | ~$35 | Smart button pusher | Alexa, Google, HomeKit via hub |
| **Flic Twist** | ~$45 | Smart button | Custom automations |

### Market Structure

| Under-$50 Category | Price Band | Key Products |
|---|---|---|
| Smart plugs | $6-25 | Kasa EP25, Govee, Amazon Smart Plug |
| Smart lighting | $15-40 | Philips WiZ, Wyze, Govee strips, IKEA |
| Video doorbells | $49.99 | Blink Wired 2K+ |
| Smart buttons/remotes | $35-45 | SwitchBot Mini, Flic Twist |
| Smart hubs | ~$40 | IKEA Dirigera Hub |

### Key Trends

- Matter protocol now in sub-$50 territory (new in 2026)
- "Smart home tax" shrinking — feature parity with more expensive devices
- IKEA full Matter relaunch rolling out globally
- Blink's first sub-$50 2K doorbell

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~28,000 chars (~7,000 tokens) | — | 1:1 |
| Summarization | — | ~1,600 chars (~400 tokens) | ~17.5:1 |
| Structured | — | ~1,800 chars (~450 tokens) | ~15.6:1 |
| Truncation (30%) | — | ~8,400 chars (~2,100 tokens) | ~3.3:1 |
| Hybrid | — | ~2,000 chars (~500 tokens) | ~14:1 |

### Key Observations

1. **Smart home under-$50 is highly compressible** — Product lists with price+category+compatibility are naturally structured
2. **Summarization and Structured nearly equal** — For this content type, structured compression matches summarization quality without extra LLM cost
3. **Matter protocol emergence** is a 2026-specific data point captured well
