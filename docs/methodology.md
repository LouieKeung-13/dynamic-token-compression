# Methodology: Dynamic Token Compression Pipeline

> **Test date:** 2026-07-07 (initial draft)
> **Related project:** [preload-and-cache](../../preload-and-cache)

---

## 1. Compression Strategy Classification

Four compression strategies, each with different trade-offs between information fidelity and token savings.

### 1.1 Summarization

Uses LLM to generate condensed key points from source content.

| Dimension | Detail |
| --- | --- |
| **How it works** | Feed raw content to LLM with a compression prompt → output is a summary |
| **Best for** | Long articles, multi-source reports, news aggregation |
| **Pros** | Highest information retention per token |
| **Cons** | Adds an extra LLM call (latency + cost); quality depends on prompt |
| **Typical ratio** | 3:1 to 10:1 |

**Example prompt structure:**
```
Compress the following content into structured key points.
Preserve: numbers, names, dates, causal relationships.
Discard: filler words, redundant examples, rhetorical questions.
Output format: bullet points with bold headers.
```

### 1.2 Structured Compression

Extracts key-value pairs and discards decorative language.

| Dimension | Detail |
| --- | --- |
| **How it works** | Parse content into structured fields (title, author, date, key data, summary) |
| **Best for** | Market research, product specs, comparison tables |
| **Pros** | Deterministic, fast, no extra LLM call needed |
| **Cons** | Loses nuance and qualitative analysis |
| **Typical ratio** | 2:1 to 5:1 |

### 1.3 Truncation

Hard cut-off at a token limit.

| Dimension | Detail |
| --- | --- |
| **How it works** | Take the first N tokens of source content |
| **Best for** | Very long documents where early content is most important |
| **Pros** | Zero cost, zero latency |
| **Cons** | May cut critical information; no semantic awareness |
| **Typical ratio** | Configurable (1:1 to N:1) |

### 1.4 Hybrid Compression

Combines multiple strategies: structured extraction + summarization of remaining content.

| Dimension | Detail |
| --- | --- |
| **How it works** | Step 1: Extract key-value structure. Step 2: Summarize narrative sections. Step 3: Merge. |
| **Best for** | Complex multi-source research, mixed content types |
| **Pros** | Best of both worlds; adaptable per content type |
| **Cons** | Most complex to implement; requires content classification |
| **Typical ratio** | 5:1 to 15:1 |

---

## 2. Evaluation Metrics

Four dimensions for comparing compression strategies.

### 2.1 Compression Ratio

```
compression_ratio = original_tokens / compressed_tokens
```

Higher is better for cost savings, but must be balanced with fidelity.

### 2.2 Information Fidelity

Measures whether compressed content still supports accurate downstream QA.

**Method:**
1. Inject original content → run QA set → record accuracy
2. Inject compressed content → run same QA set → record accuracy
3. Fidelity = QA_accuracy_compressed / QA_accuracy_original

**Target:** ≥ 85% fidelity at any compression ratio.

### 2.3 Latency

Time from data arrival to compressed output ready for injection.

| Strategy | Expected latency |
| --- | --- |
| Summarization | 2-10s (extra LLM call) |
| Structured | <1s (deterministic parsing) |
| Truncation | <1ms (no computation) |
| Hybrid | 3-15s (multi-step) |

### 2.4 Cost

Tokens consumed by the compression process itself.

```
net_savings = original_tokens - compressed_tokens - compression_cost
```

If net_savings ≤ 0, compression is not worthwhile for that scenario.

---

## 3. Universal MCP Adapter Layer Design

The goal: **one pipeline, any MCP source.**

### 3.1 Unified Input Schema

Every MCP source adapter produces a standardized object:

```json
{
  "source": "tavily|brave|custom_api|...",
  "content_type": "article|search_results|dataset|mixed",
  "raw_tokens": 45000,
  "data": [
    {
      "id": "result_1",
      "title": "...",
      "url": "...",
      "snippet": "...",
      "full_content": "...",
      "metadata": { "author": "...", "date": "...", "source": "..." }
    }
  ]
}
```

### 3.2 Unified Output Schema

After compression:

```json
{
  "strategy": "summarization|structured|truncation|hybrid",
  "compressed_tokens": 5000,
  "compression_ratio": 9.0,
  "fidelity_score": 0.91,
  "data": [
    {
      "id": "result_1",
      "summary": "...",
      "key_points": ["...", "..."],
      "metadata": { ... },
      "original_url": "..."
    }
  ]
}
```

### 3.3 Adapter Implementation Rule

Each MCP source only needs to implement **one function**:

```
adapter(source_config) → unified_input_schema
```

The rest of the pipeline (classify → compress → output) is shared.

---

## 4. Integration with Preload & Cache

### 4.1 Shared Cache Layer

Compressed content flows into the same OpenClaw context cache as preloaded content.

```
MCP Source → Adapter → Compressor → Unified Output → Context Injection → Cache
```

### 4.2 Comparison: Original vs Compressed Injection

| Metric | Original Injection | Compressed Injection |
| --- | --- | --- |
| Token cost | Full raw tokens | Raw tokens − Net savings |
| Cache hit rate | Baseline | To be measured |
| Injection latency | Fast (single read) | Slower (compression step) |
| Content freshness | Static | Dynamic |
| Best use case | Repeated queries on same doc | One-off queries on live data |

### 4.3 When to Use Which

| Scenario | Recommendation |
| --- | --- |
| Same report queried 5+ times | Preload & Cache (static) |
| Live data, queried once or twice | Dynamic Token Compression |
| Mixed: live data that becomes reference | Compress first, then preload for reuse |

---

## 5. Test Plan (Pending)

| Step | Action | Status |
| --- | --- | --- |
| 1 | Implement Tavily adapter | ⏳ Pending |
| 2 | Run 4 strategies on identical dataset | ⏳ Pending |
| 3 | Measure compression ratio + fidelity | ⏳ Pending |
| 4 | Compare original vs compressed cache hit rate | ⏳ Pending |
| 5 | Document results in `data/` | ⏳ Pending |

---

*Compiled by LouieKeung · 2026*
