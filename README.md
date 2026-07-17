# Dynamic Token Compression

[![License: Internal](https://img.shields.io/badge/License-Internal-red.svg)](LICENSE)

<p align="center">
  <a href="README_zh-CN.md">
    🇨🇳 中文版
  </a>
</p>

> **Project:** Validate Dynamic Token Compression strategies across Parallel Search + Tavily dual sources  
> **Author:** LouieKeung  
> **Date:** 2026-07-08  
> **Version:** V1.0  

---

## 📌 Overview

Dynamic Token Compression validates the effectiveness of 4 compression strategies across 40 Amazon research keywords using two search sources (Parallel Search and Tavily). The goal is to provide an optimal token compression solution for Amazon product research, competitor analysis, and social media trend tracking.

**Core achievement: 15.8:1 compression ratio with 95% token savings using Structured strategy + Parallel Search.**

---

## ⚡ Quick Stats

| Metric | Value |
|--------|-------|
| Keywords tested | 40 |
| Records analyzed | 78 (39 paired × 2 sources) |
| Best compression ratio | 15.8:1 (Structured + PS) |
| Token savings | ~95% |
| Statistical significance | p < 0.001 (Structured vs Hybrid) |
| Cross-validation MAE | 2.38 (Hybrid), 3.29 (Summarization), 4.42 (Structured) |

---

## 📂 Directory Structure

```
reports/dynamic-token-compression/
├── README.md                          # This file
├── final-report.md                    # Final project report
├── ps-vs-tavily-report.md             # PS vs Tavily preliminary report
├── workflow-guide.md                  # Workflow and application guide
├── data/
│   ├── keywords_master_list.md        # 40-keyword master list
│   ├── round_ps_r001.md ~ round_ps_r040.md  # 40 Parallel Search results
│   ├── round_tavily_r001.md ~ round_tavily_r040.md  # 40 Tavily results
│   ├── all_rounds_merged.json         # Merged data from all rounds
│   ├── ps_vs_tavily_comparison.json   # PS vs Tavily paired comparison
│   ├── statistical_results.json       # Statistical test results
│   ├── visualizations.png             # Data visualization charts
│   ├── visualization_data.json        # Visualization raw data
│   ├── all_strategies_analysis.json   # All 4 strategies parameter analysis
│   ├── advanced_statistical_analysis.json  # Advanced stats (Bonferroni, regression, ANOVA)
│   ├── holm_correction.json           # Holm-Bonferroni correction
│   ├── effect_sizes.json              # Effect size report
│   ├── sensitivity_analysis.json      # Sensitivity analysis
│   ├── cross_validation.json          # 5-fold + 10-fold cross-validation
│   ├── information_retention_analysis.json  # Information retention analysis
│   ├── test_results.json              # Test suite results
│   └── test_suite.py                  # Automated test script
├── *.py                               # Analysis scripts
└── *.json                             # Data files
```

---

## 🔑 Key Findings

### 1. Compression Strategy Comparison

| Strategy | PS Avg | Tavily Avg | Cohen's d | Significance |
|----------|--------|------------|-----------|--------------|
| **Structured** | **15.8:1** | 15.0:1 | 0.123 | ns |
| **Summarization** | 14.4:1 | 13.5:1 | 0.158 | ns |
| **Hybrid** | 11.2:1 | 11.1:1 | 1.841 | *** |
| **Truncation** | 3.3:1 | 3.3:1 | — | Fixed |

**Structured is the best strategy** — highest compression ratio with acceptable stability.

### 2. PS vs Tavily

- **Compression ratio:** No statistically significant difference (p > 0.05)
- **Response time:** PS is **50% faster** (3,075ms vs 4,616ms, p < 0.001)
- **Data size:** PS returns **40% less data** but with higher information density
- **Cost:** PS is free, Tavily is paid

### 3. Decision Rules

| Scenario | Recommended Strategy | Expected Ratio |
|----------|---------------------|----------------|
| Large data (>15K chars) | Structured | ~16.5:1 |
| Small data (<5K chars) | Summarization | ~4.2:1 |
| Need stability | Hybrid | ~11.2:1 |
| Keep raw fragments | Truncation | 3.3:1 |
| Cached data (<2s response) | Re-fetch | — |

---

## 🛠️ Usage

### Basic Workflow

```
User Request → Search Keywords → Parallel Search → Raw Data
                                           → Compression (Structured)
                                           → Compressed Data → AI Context
```

### Step-by-Step

1. **Define keywords** — Extract 1-3 search keywords based on research objectives
2. **Execute search** — Use `web_search` tool with `count=10`
3. **Apply compression** — Use Structured strategy (tables, remove redundancy)
4. **Place in context** — Insert compressed data into AI assistant context
5. **Output analysis** — Generate research reports, product recommendations, competitive analysis

### Application Scenarios

| Scenario | Strategy | Token Savings |
|----------|----------|---------------|
| Amazon product research | Structured | ~95% |
| Competitor review analysis | Summarization | ~93% |
| Social media trend tracking | Hybrid | ~91% |
| Quick market survey | Truncation | ~70% |

---

## 🧪 Testing

### Run Tests

```bash
cd reports/dynamic-token-compression/data
python test_suite.py
```

### Test Coverage

- ✅ File existence (80 round files + 4 reports)
- ✅ Data integrity (78 records, required fields, compression ratios)
- ✅ Compression ratio validation (positivity, consistency, strategy ordering)
- ✅ Master list consistency (40 keywords present)
- ✅ Statistical analysis integrity (results, cross-validation, sensitivity)

**Current result: 22/22 tests passed**

---

## 📐 Methodology

### Statistical Methods

- **Paired t-test** (two-tailed) for strategy and source comparisons
- **Cohen's d** for effect size estimation
- **Bonferroni + Holm-Bonferroni** for multiple comparison correction
- **One-way ANOVA** with post-hoc Tukey test
- **5-fold + 10-fold cross-validation** for generalization assessment
- **Sensitivity analysis** (trimming top/bottom 5%)
- **Simple linear regression** for factor analysis

### Significance Levels

- `***` p < 0.001 (highly significant)
- `**` p < 0.01 (significant)
- `*` p < 0.05 (marginally significant)
- `ns` p ≥ 0.05 (not significant)

---

## 📊 Limitations

1. **Sample bias:** 40 keywords cover only 3C electronics + smart home appliances
2. **Time bias:** All data collected on 2026-07-07 to 2026-07-08
3. **Estimation method:** Chars/tokens are approximations, not exact tokenizer measurements
4. **Sample size:** 28 paired observations for primary analysis
5. **Fixed parameters:** max_results=10, search_depth=basic
6. **Simplified compression:** Strategies are simplified implementations, not production-grade algorithms

---

## 🔬 Reproducibility

### Environment

| Item | Value |
|------|-------|
| Model | Agnes 2.0 Flash (agnes-ai/agnes-2.0-flash) |
| Search tools | `web_search` (PS), `tavily_search` (Tavily) |
| Search params | max_results=10, search_depth=basic |
| Storage | Markdown files, UTF-8 encoding |
| Statistics | Python 3.x, paired t-test |
| Visualization | Matplotlib 3.x |

### Reproduction Steps

1. Obtain 40 keywords from `keywords_master_list.md`
2. Execute PS and Tavily search for each keyword
3. Record search results and estimate raw data size
4. Apply 4 compression strategies and record compressed sizes
5. Calculate compression ratios and store as JSON
6. Perform paired t-test for statistical significance
7. Generate visualizations

---

## 🔗 Related Projects

### Preload & Cache — Static Document Reuse

Dynamic Token Compression and Preload & Cache together form a complete context-management strategy for AI-assisted research:

| Aspect | Dynamic Token Compression | Preload & Cache |
|--------|--------------------------|-----------------|
| **Data type** | Live, dynamic search results | Static, long-form documents |
| **Use case** | One-off queries on fresh data | Repeated queries on the same report |
| **Core technique** | Structured compression + ratio optimization | Context caching + injection |
| **Best for** | Single query on scraped data | 5+ queries on one document |
| **Reference** | This document | [../preload-and-cache/](../preload-and-cache/) |

**Together they form a complete pipeline:**

```
Live Data → Dynamic Token Compression → Compressed Result
                                              ↓
                                    If reused repeatedly → Preload & Cache
```

See the https://github.com/LouieKeung-13/preload-and-cache/blob/main/README.md for context caching patterns, baseline hit rates, and A/B test methodology.

---

## 📄 License

This project is for internal research and practical application purposes.

---

*Compiled by LouieKeung · 2026*

For more detailed information, please send an email to: markdlouis1995@gmail.com
