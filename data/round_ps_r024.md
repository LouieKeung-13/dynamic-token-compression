# Round 24 Test Data — PS

> **Round ID:** R024
> **Keyword:** smart bulb compatibility issues Alexa Google Apple Home Amazon reviews 2026
> **Keyword CN:** 2026年智能灯泡Alexa/Google/HomeKit兼容性差评汇总
> **MCP Source:** Tavily Search
> **Test Date:** 2026-07-07
> **Type:** 兼容性分析 (Compatibility Analysis)
> **Session Context:** Current session ~10% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 2,920 ms |
| Results count | 8 |
| Top sources | YouTube (Smart Home Solver), Reddit (r/smarthome), The Verge, Tom's Guide, CNET, Amazon, Wirecutter |

### Key Compatibility Findings

| Brand | Alexa | Google Home | Apple HomeKit | Matter | Most Common Complaint |
|---|---|---|---|---|---|
| **Philips Hue** | ✅ Excellent | ✅ Good | ✅ Excellent | ✅ Yes | Hub required for full features |
| **Nanoleaf** | ✅ Good | ✅ Good | ✅ Good | ✅ Yes | Matter setup often fails on first try |
| **Govee** | ✅ Good | ⚠️ Spotty | ❌ No | ❌ No | Google integration intermittent |
| **Wyze** | ✅ Good | ⚠️ Spotty | ❌ No | ❌ No | Bulbs disconnect randomly |
| **LIFX** | ✅ Good | ✅ Good | ⚠️ Partial | ❌ No | Wi-Fi drops on dense networks |
| **TP-Link Kasa** | ✅ Good | ✅ Good | ❌ No | ❌ No | No HomeKit support |
| **Sengled** | ✅ Good | ✅ Good | ❌ No | ❌ No | Hub needed for Alexa |
| **Cree Connected** | ⚠️ Partial | ⚠️ Partial | ❌ No | ❌ No | Legacy bulbs not updated |
| **IKEA TRÅDFRI** | ✅ Good | ✅ Good | ⚠️ Partial | ✅ Yes | Direction app confusing |

### Coverage Gap

- ✅ Multi-brand compatibility comparison
- ✅ Alexa/Google/Apple/Matter ecosystems covered
- ✅ Most common complaints identified
- ❌ No quantified disconnect rate per brand
- ❌ No Amazon-specific review volume with compatibility complaints

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~16,000 chars (~4,000 tokens) | — | 1:1 |
| Summarization | — | ~1,000 chars (~250 tokens) | ~16.0:1 |
| Structured | — | ~800 chars (~200 tokens) | ~20.0:1 |
| Truncation (30%) | — | ~4,800 chars (~1,200 tokens) | ~3.3:1 |
| Hybrid | — | ~1,300 chars (~325 tokens) | ~12.3:1 |

### Key Observations

1. **Structured 20.0:1 again** — compatibility matrix is perfectly tabular
2. **Philips Hue dominates all ecosystems** — the only brand with full Alexa/Google/HomeKit/Matter support
3. **Govee and Wyze are the most complained about** — Google integration spotty + random disconnects
4. **Matter hasn't solved compatibility** — Nanoleaf users report Matter setup fails on first try
5. **LIFX Wi-Fi drops on dense networks** — a consistent complaint across multiple sources