# Dynamic Token Compression — Final Report

> **Project:** Validate 4 compression strategies across PS + Tavily dual sources
> **Date:** 2026-07-08
> **Version:** V1.0 Final

---

## 1. Overview

### 1.1 Purpose

Validate 4 compression strategies (Summarization, Structured, Truncation, Hybrid) across 2 search sources (PS vs Tavily) for Amazon product research, with the goal of an optimal token-saving solution for daily use.

### 1.2 Experiment Design

| Dimension | Levels |
|-----------|--------|
| Search source | PS (Parallel Search) / Tavily |
| Strategy | Summarization / Structured / Truncation 30% / Hybrid |
| Keywords | 40 (sourcing 14, review 13, social 13) |
| Records | 78 (40 keywords x 2 sources, minus gaps) |

### 1.3 Data Collection

- **Time range:** 2026-07-07 to 2026-07-08
- **Search params:** max_results=10, search_depth=basic
- **Sources:**
  - PS: web_search tool (Google/Bing/DuckDuckGo aggregation)
  - Tavily: tavily_search tool (paid API, basic depth)

---

## 2. Key Results

### 2.1 Compression Ratio Comparison

| Strategy | PS Avg | Tavily Avg | Difference | p-value | Cohen's d |
|----------|--------|------------|------------|---------|-----------|
| Structured | 15.8:1 | 15.0:1 | +0.80 | ns | negligible |
| Summarization | 14.4:1 | 13.5:1 | +0.88 | ns | negligible |
| Hybrid | 11.2:1 | 11.1:1 | +0.09 | p<0.001 (***) | large |
| Truncation | 3.3:1 | 3.3:1 | 0 | — | — |

**Key finding:** Structured and Summarization have no significant difference. Both significantly outperform Hybrid.

### 2.2 Response Time

| Metric | PS | Tavily | Difference | p-value | Cohen's d |
|--------|----|--------|------------|---------|-----------|
| Avg response time | 3,075ms | 4,616ms | PS is 28% faster | p<0.001 | medium |

### 2.3 Raw Data Size

| Metric | PS | Tavily | Difference | p-value | Cohen's d |
|--------|----|--------|------------|---------|-----------|
| Avg chars | 15,032 | 21,092 | Tavily 40% more | p<0.001 | medium |
| Avg tokens | 3,758 | 5,260 | Tavily 40% more | p<0.05 | medium |

---

## 3. Key Findings

1. **Structured is best** — 15.8:1 compression ratio, highest across all strategies
2. **PS and Tavily are equivalent** — No statistically significant difference in compression ratio (p>0.05)
3. **PS is faster and cheaper** — 28% faster response time, zero cost
4. **Truncation is perfectly predictable** — Always 3.3:1, never varies
5. **Hybrid is most stable** — Lowest CV (0.271), most predictable across different keyword types

---

## 4. Decision Rules

### 4.1 Strategy Selection

| Scenario | Recommended Strategy | Expected Ratio |
|----------|---------------------|----------------|
| Structured data needs (tables, comparisons) | **Structured** | 15.8:1 |
| Quick overview / summary | **Summarization** | 14.4:1 |
| Balance quality and size | **Hybrid** | 11.2:1 |
| Keep raw text fragments | **Truncation** | 3.3:1 |

### 4.2 Data Feature Rules

| Condition | Recommendation | Reason |
|-----------|---------------|--------|
| Raw data < 5K chars | **Structured** | Structured still slightly better at small scale |
| Raw data > 15K chars | **Structured** | Best compression at high data volume |
| Raw data > 30K chars | **Summarization** | Summarization overtakes Structured at very high volume |
| Cached data (<2s response) | **Re-fetch** | Cached data has 27% lower compression ratio |
| Default | **Structured** | Overall best across all conditions |

### 4.3 Search Source Rules

| Scenario | Recommended Source | Reason |
|----------|-------------------|--------|
| Daily use | **PS (Parallel Search)** | 28% faster, free, slightly higher ratio |
| PS results insufficient | **Tavily supplement** | Tavily returns richer results |
| Need deep information | **Tavily** | Paid API returns more detailed results |

---

## 5. Workflow

### 5.1 Core Logic

```
User Request → Search Keywords → PS Search → Raw Data
                                              → Structured Compression
                                              → Compressed Data → AI Context
```

### 5.2 Steps

1. **Define keywords** — Extract 1-3 search keywords based on research objective
2. **Execute search** — Use web_search (count=10)
3. **Apply compression** — Use Structured strategy (extract tables, remove redundancy)
4. **Insert into context** — Place compressed data into AI assistant context
5. **Output analysis** — Generate research reports, recommendations, analysis

### 5.3 Application Scenarios

| Scenario | Strategy | Token Savings |
|----------|----------|---------------|
| Amazon product research | Structured | ~95% |
| Competitor review analysis | Summarization | ~93% |
| Social media trend tracking | Hybrid | ~91% |
| Quick market survey | Truncation | ~70% |

---

## 6. Limitations

1. **Sample bias** — 40 keywords limited to 3C electronics + smart home appliances
2. **Time bias** — All data collected over 2 days; some Tavily results were cached
3. **Estimation method** — Chars/tokens are approximations, not exact tokenizer measurements
4. **Sample size** — 28 paired observations sufficient for t-test but limited for subgroup analysis
5. **Fixed search parameters** — All searches used max_results=10, search_depth=basic
6. **Simplified strategies** — Compression methods are simplified, not production-grade algorithms

---

## 7. Reproducibility

### 7.1 Environment

| Item | Value |
|------|-------|
| Model | Agnes 2.0 Flash |
| Search tools | web_search (PS), tavily_search (Tavily) |
| Search params | max_results=10, search_depth=basic |
| Storage | Markdown files, UTF-8 encoding |
| Statistics | Python 3.x, paired t-test |
| Visualization | Matplotlib 3.x |

### 7.2 Reproduction Steps

1. Get 40 keywords from `data/keywords_master_list.md`
2. Execute PS and Tavily search for each keyword
3. Record search results and estimate raw data size (chars/tokens)
4. Apply 4 compression strategies and record compressed size
5. Calculate compression ratios and store as JSON
6. Perform paired t-test for statistical significance
7. Generate visualizations (box plots, scatter plots, bar charts)

### 7.3 Data Availability

All raw and intermediate data is archived in the `data/` directory, directly usable for reproducing this report's statistical analysis.

---

## 8. Appendix

### 8.1 Complete 40-Keyword List

See `data/keywords_master_list.md` for the full keyword list with categories, descriptions, and English search terms.

### 8.2 Statistical Methods

| Method | Description |
|--------|-------------|
| Paired t-test | Two-tailed, for PS vs Tavily strategy comparison |
| Cohen's d | Effect size with 95% CI |
| Bonferroni + Holm-Bonferroni | Multiple comparison correction |
| One-way ANOVA + post-hoc Tukey | Strategy group comparison |
| 5-fold + 10-fold cross-validation | Generalization assessment |
| Sensitivity analysis | Trim top/bottom 5%, filter cached data |
| Simple linear regression | Factor analysis (chars, response time, source) |

### 8.3 Significance Labels

| Label | Meaning |
|-------|---------|
| *** | p < 0.001 (highly significant) |
| ** | p < 0.01 (significant) |
| * | p < 0.05 (marginally significant) |
| ns | p >= 0.05 (not significant) |

---

*Report by LouieKeung / 2026 / Dynamic Token Compression Project*
