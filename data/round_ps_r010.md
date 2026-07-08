# Round 10 Test Data — Parallel Search

> **Round ID:** R010
> **Keyword:** Ring vs Arlo vs Eufy security camera subscription cost 2026
> **MCP Source:** Parallel Search (免费)
> **Test Date:** 2026-07-07
> **Session Context:** Current session ~9% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| Response time | 1,899 ms |
| Results count | 10 |
| Top sources | CCTV Info, YouTube (Max Circuit, SafeWise), Security.org, SIPKO Security, CompareSecurity NZ, US News, Reddit (EufyCam) |

### Key Comparison Summary

| Brand | Philosophy | Entry Price | Subscription | Storage |
|---|---|---|---|---|
| **Ring** | Ecosystem-first (Amazon) | $100-200 | $4-20/mo | Cloud |
| **Arlo** | Premium hardware + cloud | $180-250 | $7.99-17.99/mo | Cloud |
| **Eufy** | Privacy-first, local | $42-200 | **$0** | HomeBase 3 (16TB) |

### Key Data Points from PS Sources

- **5-year cost (4-camera):** Ring ~$1,380, Arlo ~$1,899, Eufy ~$699
- **Reddit:** "Why is everyone ditching Arlo for Eufy?" — subscription fee backlash
- **SafeWise:** Arlo Secure now $5-25/mo; Eufy local storage 16TB, cloud optional $2.99/mo per cam
- **CCTV Info:** "Pick Arlo for HomeKit, Pick Ring for Alexa, Pick Eufy/Reolink if you want no subscriptions"
- **US News:** Eufy ranked 4th best home security, Ring 2nd; Eufy wins on no monthly fees
- **CompareSecurity NZ:** Eufy saves ~$432 over 3 years vs Arlo

### Coverage Gap (vs Tavily)

- ❌ **Missed:** Full spec comparison tables (Tavily had cleaner comparison matrix)
- ❌ **Missed:** Ring Protect Pro plan details ($20/mo with professional monitoring)
- ✅ **Unique found:** SIPKO Security Melbourne-based review (detailed local storage comparison)
- ✅ **Unique found:** Reddit "How does Eufy compare to Arlo?" — active community thread
- ✅ **Unique found:** CompareSecurity NZ pricing with regional NZD pricing (useful for cross-market)
- ✅ **Unique found:** SafeWise YouTube video (739 likes, 91K views — popular content)

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~18,000 chars (~4,500 tokens) | — | 1:1 |
| Summarization | — | ~1,300 chars (~325 tokens) | ~13.8:1 |
| Structured | — | ~1,500 chars (~375 tokens) | ~12:1 |
| Truncation (30%) | — | ~5,400 chars (~1,350 tokens) | ~3.3:1 |
| Hybrid | — | ~1,800 chars (~450 tokens) | ~10:1 |

### Key Observations

1. **PS results count matches Tavily (10 each)** — consistent since R009
2. **PS content more opinion-focused** — Reddit, YouTube, SafeWise news. Less structured tables.
3. **PS found unique regional pricing** (NZD from CompareSecurity NZ, AUD from SIPKO) — Tavily didn't have this
4. **YouTube content dominated PS results** — 3 of 10 results were video descriptions (SafeWise, Max Circuit, Reddit)
5. **Compression ratio lower than Tavily** (13.8:1 vs 15:1) — less structured data, more narrative
6. **Subscription cost analysis survives compression well** — the brand positioning (Eufy=$0, Ring/Arlo=pay) compresses cleanly