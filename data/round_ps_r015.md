# Round 15 Test Data — Parallel Search

> **Round ID:** R015
> **Keyword:** common complaints portable power bank Amazon 2026 battery swelling overheat
> **Keyword CN:** 2026年亚马逊充电宝常见差评：电池鼓包/过热
> **MCP Source:** Tavily Search
> **Test Date:** 2026-07-07
> **Type:** 差评挖掘 (Negative Review Mining)
> **Session Context:** Current session ~12% utilization

---

## Raw Search Results

| Metric | Value |
|---|---|
| EN Response time | 1,785 ms |
| CN Response time | 2,870 ms |
| EN Results count | 10 |
| CN Results count | 10 |
| Combined Response time | 4,655 ms (parallel) |
| Top sources (EN) | WagnerReese, INIU, Mokin, Voltacharger, Anker, Reddit, UGREEN, Facebook, Quora, Instagram |
| Top sources (CN) | 知乎, 卖家之家, 河南经济网, 财经网, oudai1.com, 充电头网, 亚马逊中国, 新浪众测, 新华网, YouTube |
| Key products/brands identified | AmazonBasics (recall), INIU (recall + safety guide), Anker/Soundcore, Charmast, podoru, VRURC, TRKOY, VEGER, citicr, UGREEN, ROMOSS, Baseus, Xiaomi, Pisen, 图拉斯(Torras), 酷态科(Cuktech) |

### Source Data Summary

| # | Source | Language | URL | Content Type | Relevance |
|---|--------|----------|-----|--------------|-----------|
| 1 | WagnerReese | EN | wagnerreese.com | AmazonBasics recall news (overheating/fire risk) | High — direct recall event |
| 2 | INIU Blog | EN | iniushop.com | Swollen power bank safety guide (brand-owned) | High — detailed symptom identification |
| 3 | Mokin | EN | mockinglobal.com | Swelling causes/prevention (manufacturer blog) | Medium — general educational |
| 4 | Voltacharger | EN | voltacharger.com | Swollen power bank disposal guide | Medium — safety handling |
| 5 | Anker Blog | EN | anker.com | What to do with swollen power bank | High — brand safety guidance |
| 6 | Reddit r/techsupport | EN | reddit.com | User discussion on continuing use | Low — anecdotal |
| 7 | UGREEN | EN | us.ugreen.com | Swollen battery handling guide | High — brand-specific safety |
| 8 | Facebook Disney group | EN | facebook.com | Heat in park bag scenario | Low — situational anecdote |
| 9 | Quora | EN | quora.com | Overheating while charging phone | Low — general Q&A |
| 10 | Instagram | EN | instagram.com | Swelling visual indicator reel | Low — social media |
| 11 | 知乎 | CN | zhihu.com | 图拉斯/酷态科/倍思/安克 避坑指南 | High — Chinese market buying guide |
| 12 | 卖家之家 | CN | mjzj.com | 亚马逊召回26万部倍思充电宝 | High — recall event coverage |
| 13 | 河南经济网 | CN | hnjjbs.com | 2026充电宝横评 (10款测评) | High — comprehensive comparison |
| 14 | 财经网/凤凰财经 | CN | ifeng.com | 亚马逊召回26万部充电宝报道 | Medium — recall news |
| 15 | oudai1.com | CN | ou dai1.com | CPSC紧急召回INIU BI-B41 + 欧盟新规 | High — regulatory action |
| 16 | 充电头网 | CN | chongdiantou.com | 2026年2月美亚热销榜 Top10 | High — sales ranking data |
| 17 | 亚马逊中国 | CN | amazon.cn | 2026锂电池空运新规 | Medium — logistics compliance |
| 18 | 新浪众测 | CN | zhongce.sina.cn | 怒砸不起火的品牌推荐 | Medium — safety testing |
| 19 | 新华网 | CN | news.cn | 充电宝新国标 GB 47372-2026 发布 | High — regulatory standard |
| 20 | YouTube 差评君 | CN | youtube.com | 充电宝召回风暴品牌分析 | Low — video content |

### Key Products (Top 5 Detailed)

| Rank | Product | Brand | Price | Key Complaints | Source Evidence |
|---|--------|-------|-------|----------------|----------------|
| 1 | **AmazonBasics Portable Charger (6 models)** | AmazonBasics | Varies | 🔥 OVERHEATING — CPSC recall of 260,000 units; 50+ overheating reports in US; fire hazard | WagnerReese; 卖家之家 |
| 2 | **INIU Portable Charger BI-B41** | INIU | ~$20-30 | 🔥 OVERHEATING/FIRE — CPSC emergency recall; also brand publishes its own swelling safety guide (indicates known issue) | oudai1.com; INIU blog |
| 3 | **Baseus (倍思) Power Bank** | Baseus | Varies | 🔥 OVERHEATING — Included in 260,000-unit Amazon recall (manufactured by Baseus for AmazonBasics line) | 卖家之家; 财经网 |
| 4 | **INIU Ultra Slim 45W (Amazon Top 1 Feb 2026)** | INIU | ~$25-35 | ⚠️ SWELLING — Brand actively publishes swelling risk guides; appears on both bestseller and recall lists simultaneously | 充电头网; INIU blog |
| 5 | **Charmast Portable Charger with Built-in Cables** | Charmast | ~$15-25 | ⚠️ GENERAL HEAT — Budget tier, low power output (15W max), likely heat from inefficient conversion | 充电头网 |

**Additional notable products from CN data (2026横评):**
- **ROMOSS (罗马仕)** LT20 — praised for low-temp operation (30-33°C), no overheating complaint
- **Xiaomi (小米)** — entry-level, noted heating under full load (38-42°C)
- **Pisen (品胜)** — mid-range, moderate heating (38-42°C)
- **图拉斯 (Torras)** — high-end, good thermal management
- **酷态科 (Cuktech)** — flagship 200W, ≤45°C with aluminum alloy cooling

### Coverage Gap (vs Tavily)

- ❌ **No Amazon review counts/ratings** — Tavily gives product names and recall news but zero actual Amazon review data (star distributions, review volumes, specific complaint quotes)
- ❌ **No complaint frequency data** — cannot quantify how many users complained about swelling vs overheating vs capacity loss
- ❌ **No sentiment breakdown by brand** — missing structured complaint metrics per brand
- ❌ **No price-to-complaint ratio** — cannot determine if cheaper brands have proportionally more complaints
- ❌ **No temporal trend of complaints** — cannot track whether complaints increased/decreased over 2026
- ✅ **AmazonBasics recall is well-covered** — multiple sources confirm 260,000 units recalled for overheating
- ✅ **INIU dual presence** — appears as both Amazon bestseller (#1 Feb 2026) AND recall target (BI-B41), indicating brand complexity
- ✅ **Chinese market data is rich** — 充电头网 provides detailed sales rankings, 河南经济网 provides 10-product comparison with temperature data
- ✅ **Regulatory landscape documented** — GB 47372-2026 new national standard, EU battery regulations, ICAO air shipping rules
- ✅ **Brand manufacturing relationships revealed** — Baseus manufactured AmazonBasics units, creating recall chain complexity

### PS Coverage Summary

| Source Type | Count (EN) | Count (CN) | Quality |
|---|---|---|---|
| Recall/News | 1 (WagnerReese) | 3 (卖家之家, 财经网, oudai1) | High — direct complaint evidence |
| Brand Safety Guides | 3 (INIU, Anker, UGREEN) | 0 | High — brand-acknowledged issues |
| Review Comparisons | 0 | 1 (河南经济网 10-product) | High — structured temp/complaint data |
| Sales Rankings | 0 | 1 (充电头网 Top10) | High — market share context |
| Community/Q&A | 3 (Reddit, Quora, Facebook) | 0 | Low — anecdotal |
| Regulatory | 0 | 2 (新华网, 亚马逊中国) | Medium — compliance context |
| Educational/General | 2 (Mokin, Voltacharger) | 1 (新浪众测) | Low — generic content |
| Social Media | 1 (Instagram) | 1 (YouTube) | Low — not structured data |

---

## Compression Comparison

| Strategy | Raw (est.) | Compressed (est.) | Ratio |
|---|---|---|---|
| Raw | ~32,000 chars (~8,000 tokens) | — | 1:1 |
| Summarization | — | ~1,800 chars (~450 tokens) | ~17.8:1 |
| Structured | — | ~2,200 chars (~550 tokens) | ~14.5:1 |
| Truncation (30%) | — | ~9,600 chars (~2,400 tokens) | ~3.3:1 |
| Hybrid | — | ~2,500 chars (~625 tokens) | ~12.8:1 |

### Key Observations

1. **Recall-driven data dominates** — Unlike typical review mining where user complaints are scattered, this keyword surface major recall events (AmazonBasics 260K units, INIU BI-B41). This means the "complaints" are partly institutional/regulatory rather than organic Amazon reviews.
2. **Brand complexity is a key finding** — INIU appears as BOTH Amazon #1 bestseller AND recall target (different models); Baseus manufactured AmazonBasics units; this creates a nuanced picture where brand ≠ product quality.
3. **Chinese market data far richer** — CN search returned structured comparison data (河南经济网's 10-product test with specific temperature readings: 28-33°C for premium brands vs 38-42°C for budget brands), while EN search returned mostly safety guides and recall news.
4. **Temperature thresholds are the key metric** — The CN data provides concrete thermal benchmarks: ≤40°C excellent, 40-45°C acceptable, >50°C triggers auto-reduction. This is quantifiable complaint evidence.
5. **New national standard GB 47372-2026 is significant** — Published April 2026, effective April 2027; introduces mandatory "suggested safe usage period" labeling and cycle-life lithium plating detection. This will directly impact future complaint patterns.
6. **Amazon-specific review data is completely absent** — Tavily cannot provide actual Amazon review text, star distribution, or review volume. This is a fundamental limitation matching the R013 pattern.
7. **Low-value sources for compression** — Instagram reel, Facebook anecdote, Quora general Q&A, YouTube video (no transcript), Reddit thread are all low-signal and prime candidates for removal in any compression strategy.
8. **Hybrid compression preserves maximum signal** — Keep recall events + brand safety guides + Chinese market comparison data + regulatory standards; drop social media and generic Q&A.
