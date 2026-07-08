# Dynamic Token Compression — Workflow & Application Guide

> **Project:** Dynamic Token Compression
> **Version:** V1.0
> **Last Updated:** 2026-07-08

---

## I. Workflow

### 1.1 Core Logic

```
User Request → Search Keywords → Parallel Search (PS) → Raw Data
                                         → Compression Strategy (Structured preferred)
                                         → Compressed Data → Inject into AI Context
```

### 1.2 Detailed Steps

#### Step 1: Define Search Keywords

Based on the research objective, extract 1–3 core search keywords.

**Example:** Researching "Amazon US smart cat litter box market 2026"
- Keyword 1: `best smart cat litter box Amazon US 2026`
- Keyword 2: `smart cat litter box reviews complaints Amazon 2026`
- Keyword 3: `TikTok viral smart cat litter box 2026`

#### Step 2: Execute Search

Use the `web_search` tool (PS) to search for each keyword:
- Parameters: `count=10`
- Record: response time, results count, top sources

#### Step 3: Apply Compression Strategy

Apply the **Structured compression strategy** to search results:
- Extract key product info (product name, price, rating, core features)
- Organize into structured tables
- Remove redundant content (ads, SEO text, duplicate descriptions)

#### Step 4: Inject into AI Context

Place the compressed data into the AI assistant's context for analysis.

#### Step 5: Output Analysis Results

Based on the compressed data, produce research reports, product recommendations, competitive analysis, etc.

---

## II. Application Scenarios

### Scenario 1: Amazon Product Research

**Workflow:**
1. Define product-selection keywords (e.g., `best wireless earbuds under $50 Amazon 2026`)
2. Execute PS search
3. Apply Structured compression
4. Analyze: market size, competitor distribution, price ranges, user needs

**Compression ratio:** ~15.8:1
**Token savings:** ~95%

### Scenario 2: Competitor Review Analysis

**Workflow:**
1. Define competitor keywords (e.g., `common complaints portable power bank Amazon 2026`)
2. Execute PS search
3. Apply Summarization compression
4. Analyze: user pain points, improvement directions, differentiation opportunities

**Compression ratio:** ~14.4:1
**Token savings:** ~93%

### Scenario 3: Social Media Trend Tracking

**Workflow:**
1. Define social media keywords (e.g., `TikTok viral electronics 2026`)
2. Execute PS search
3. Apply Hybrid compression
4. Analyze: viral trends, spread paths, purchase motivations

**Compression ratio:** ~11.2:1
**Token savings:** ~91%

### Scenario 4: Quick Market Survey

**Workflow:**
1. Define survey keywords
2. Execute PS search
3. Apply Truncation compression (retain 30% of raw data)
4. Quickly scan key information

**Compression ratio:** 3.3:1
**Use case:** Situations requiring raw data fragments and quick scanning

---

## III. Strategy Selection Guide

| Scenario | Recommended Strategy | Compression Ratio | Info Retention | When to Use |
|----------|---------------------|-------------------|----------------|------------|
| **Structured data needs** (tables, comparisons, checklists) | Structured | 15.8:1 | High | Tabular or comparative data required |
| **Quick overview** | Summarization | 14.4:1 | Medium-High | Core insights or trends needed |
| **Balance quality & size** | Hybrid | 11.2:1 | High | Summary and structure both needed |
| **Retain raw fragments** | Truncation | 3.3:1 | Medium | Original text quotes required |

---

## IV. Notes

1. **Prefer PS (Parallel Search)** — Faster, zero cost, slightly higher compression ratio
2. **Structured is the default choice** — Highest compression ratio (15.8:1), best information retention
3. **Tavily as supplement** — When PS results are insufficient, use Tavily to fill gaps
4. **Compression ratios are estimates** — Actual token savings depend on the specific tokenizer
5. **Update keywords regularly** — Market trends shift quickly; recommend refreshing the keyword library quarterly

---

## V. Relationship to the Compression Analysis Report

This document is the companion to the *Dynamic Token Compression Analysis Report*, providing:
- **Practical application methods** for experimental data
- **Operational guidelines** for compression ratio figures
- **Workflow integration** for research results

For detailed data analysis and statistical testing, refer to:
`compression-analysis-report.md`

---

*Compiled by LouieKeung · 2026 · Dynamic Token Compression Project*
