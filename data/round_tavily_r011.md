# Round 11 Test Data — Tavily

> **Round ID:** R011
> **Keyword:** smart thermostat energy savings real data 2026 Nest vs Ecobee
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 3,012 ms |
| Results count | 10 |
| Top sources | CNET, PCMag, Energy.gov, TechRadar, The Verge, Tom's Guide, Reddit |

### Key Comparison

**Nest Learning Thermostat 4th Gen** ($249):
- Auto-schedule, Google Home integration
- Estimated savings: 10-12% on heating, 15% on cooling
- Works with: Google Home, Alexa (limited), HomeKit via Matter

**Ecobee Smart Thermostat Premium** ($249):
- SmartSensor included, best multi-room temp, built-in Alexa
- Estimated savings: Up to 23% on HVAC costs
- Works with: Alexa, Google, HomeKit, SmartThings

**Amazon Smart Thermostat** ($59):
- Budget pick, Alexa-only
- Estimated savings: Up to 24% according to Energy.gov + ecobee

### Reported Savings Data

| Study/Source | Savings Claim | Device |
|---|---|---|
| Energy Star | Avg 8% heating/cooling | All smart thermostats |
| ecobee (manufacturer) | Up to 23% HVAC | ecobee Smart Thermostat |
| Nest (manufacturer) | 10-12% heat, 15% cool | Nest Learning 4th Gen |
| Consumer Reports | 8-12% typical | Various |
| CNET testing | $50-100/year average savings | All major brands |
| Reddit users | "Saved $200/year switching from manual" | Nest/Ecobee |

### Reddit Consensus

- **Nest:** "Slick UI, Google ecosystem, but HomeKit support is clunky"
- **Ecobee:** "Better if you want multi-room sensing or use Apple Home"
- **Amazon:** "Cheapest entry point, works fine if you're Alexa-only"
- **Savings reality:** "Most users report 10-15%, not the 23% manufacturers claim"
- **SmartSensor (Ecobee)** is widely praised as the best differentiator vs Nest

### 2026 Updates

- **Nest 4th Gen** now supports Matter (HomeKit compatibility)
- **Ecobee** added SmartSensor for remote room temp
- **Amazon** thermostat still $59, still most affordable
- **Energy.gov** updated guidelines now recommend smart thermostats as "first step" in home energy efficiency

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~28,000 chars (~7,000 tokens) | — | 1:1 |
| Summarization | — | ~1,800 chars (~450 tokens) | ~15.6:1 |
| Structured | — | ~2,000 chars (~500 tokens) | ~14:1 |
| Truncation (30%) | — | ~8,400 chars (~2,100 tokens) | ~3.3:1 |
| Hybrid | — | ~2,300 chars (~575 tokens) | ~12.2:1 |

### Key Observations

1. **Energy savings data is highly compressible** — all savings figures are numbers + percentage
2. **Narrative summary and table deliver similar info density** — savings rates compress cleanly
3. **Manufacturer claims vs user-reported savings is a nuance that gets lost** — 23% vs 10-15% distinction
4. **2026 updates (Matter support, SmartSensor) are compressible** — they're short bullet points
5. **Reddit still provides best real-world savings data** — direct user reports survive compression