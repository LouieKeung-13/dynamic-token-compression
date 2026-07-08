# Round 7 Test Data — Tavily

> **Round ID:** R007
> **Keyword:** Matter protocol smart home devices compatibility guide 2026
> **MCP Source:** Tavily (付费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 2,897 ms |
| Results count | 10 |
| Top sources | TH Theater, Aqara, CSA Alliance, YMH, DataWire Solutions, Security.org, matter-smarthome.de, Reddit |

### Key Content (Matter Protocol Detail)

| Topic | Source | Key Takeaway |
|---|---|---|
| Protocol overview | TH Theater | Open-source, IP-based, supported by Apple/Google/Amazon/Samsung |
| Upgrade guide | Aqara | Audit devices → choose hub → prioritize Matter-native devices |
| Official specification | CSA Alliance | Wi-Fi + Thread + BLE commissioning, Matter 1.6 latest (June 2026) |
| Device list | YMH | 850+ certified products, $7.99 bulbs, $15.99 plugs available |
| Matter vs Thread | DataWire | Thread is separate low-power mesh, Matter runs on Wi-Fi/Thread/Ethernet |
| 2026 status | matter-smarthome | IKEA 20+ Thread products, Aqara FP300 multi-sensor, ABB/Maco pro segment |
| User experience | Reddit | Mixed: easy pairing (Linkind), but non-feature parity for high-end lights |
| CES 2026 | matter-smarthome | Aqara W200 thermostat hub, Hisense ConnectLife, Athom camera support |

### Key Brands with Matter-Native Devices

| Vendor | Category | Product |
|---|---|---|
| Apple | Controller | HomePod mini, Apple TV 4K, Home app |
| Google | Controller | Nest Hub (2nd Gen), Nest Hub Max, Nest WiFi Pro |
| Amazon | Controller | Echo (4th gen), Alexa app |
| Samsung | Controller | SmartThings Station, SmartThings app |
| IKEA | Lighting/Sensors | TRÅDFRI bulbs ($7.99), PARASOLL sensor ($9.99), Dirigera hub |
| TP-Link | Plugs/Lighting | Tapo P100 plug ($15.99), Kasa EP25 |
| Philips Hue | Lighting | Hue Hub v2 (bridge to Matter) |
| Aqara | Multi-sensor/Hub | Hub M3, FP300 sensor, SmartBulb T2, G350 camera |
| Eve | Sensors | Eve Smart Plug, Eve Motion |
| Bosch | Air purifiers | Air 2000i/4000i/6000i |

### Matter Version Timeline

| Version | Key Feature | Status |
|---|---|---|
| Matter 1.0 | Lights, plugs, locks, sensors | Ratified |
| Matter 1.4 | HRAP/Network Infrastructure Manager, Thread 1.4 cert | Ratified |
| Matter 1.5 | Cameras, doorbells, closures, intercoms, energy mgmt | Ratified late 2025 |
| Matter 1.6 | Latest spec | June 22, 2026 |
| 2027 roadmap | Robot vacuums, washers, dryers, EV chargers, solar | Planned |

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~35,000 chars (~8,750 tokens) | — | 1:1 |
| Summarization | — | ~2,200 chars (~550 tokens) | ~15.9:1 |
| Structured | — | ~2,500 chars (~625 tokens) | ~14:1 |
| Truncation (30%) | — | ~10,500 chars (~2,625 tokens) | ~3.3:1 |
| Hybrid | — | ~2,800 chars (~700 tokens) | ~12.5:1 |

### Key Observations

1. **Technical protocol content is less compressible** — Compression ratio (15.9:1) is lower than product-focused rounds (~18-22:1)
2. **Cross-vendor compatibility data is naturally tabular** — Structured ratio (14:1) nearly matches Summarization (15.9:1)
3. **Specs and firmware details are hard to compress without losing nuance** — Matter version history and vendor compatibility matrices lose detail under heavy summarization
4. **Lowest compression ratio this test so far** — Protocol content is dense with technical terms and version numbers
