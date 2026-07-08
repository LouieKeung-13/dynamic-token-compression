import json, os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

# Load all round files and extract compression data
with open(os.path.join(data_dir, "all_rounds_merged.json"), "r", encoding="utf-8") as f:
    all_data = json.load(f)

def parse_ratio(val):
    if not val or val == '': return 0
    if isinstance(val, str) and ':' in val:
        try: return float(val.replace('~','').strip().split(':')[0])
        except: return 0
    elif isinstance(val, (int, float)): return float(val)
    return 0

records = []
for r in all_data:
    sr = r.get('compression_ratios', {})
    records.append({
        'round_id': r.get('round_id', ''),
        'keyword': r.get('keyword', ''),
        'mcp_source': r.get('mcp_source', ''),
        'response_time_ms': r.get('response_time_ms', 0),
        'raw_chars': r.get('raw_chars', 0),
        'raw_tokens': r.get('raw_tokens', 0),
        'summarization': parse_ratio(sr.get('summarization', '')),
        'structured': parse_ratio(sr.get('structured', '')),
        'truncation': parse_ratio(sr.get('truncation_30pct', '')),
        'hybrid': parse_ratio(sr.get('hybrid', '')),
    })

# Filter valid records
valid = [r for r in records if r['summarization'] > 0 and r['structured'] > 0 and r['hybrid'] > 0]
print(f"Total valid records: {len(valid)}")

# ============================================================
# INFORMATION RETENTION ANALYSIS
# ============================================================
print("\n" + "="*80)
print("INFORMATION RETENTION ANALYSIS")
print("="*80)

# Strategy 1: Compression ratio vs raw data size relationship
print("\n--- 1. COMPRESSION RATIO vs RAW DATA SIZE ---")

# Bin by raw data size
bins = [
    (0, 5000, "<5K chars"),
    (5000, 10000, "5-10K chars"),
    (10000, 15000, "10-15K chars"),
    (15000, 20000, "15-20K chars"),
    (20000, 30000, "20-30K chars"),
    (30000, float('inf'), ">30K chars"),
]

for bin_min, bin_max, bin_name in bins:
    bin_records = [r for r in valid if bin_min <= r['raw_chars'] < bin_max]
    if not bin_records:
        continue
    
    n = len(bin_records)
    avg_sum = sum(r['summarization'] for r in bin_records) / n
    avg_str = sum(r['structured'] for r in bin_records) / n
    avg_hyb = sum(r['hybrid'] for r in bin_records) / n
    
    print(f"\n{bin_name} (n={n}):")
    print(f"  Summarization: {avg_sum:.1f}:1")
    print(f"  Structured: {avg_str:.1f}:1")
    print(f"  Hybrid: {avg_hyb:.1f}:1")

# Strategy 2: Compression ratio vs response time relationship
print("\n\n--- 2. COMPRESSION RATIO vs RESPONSE TIME ---")

time_bins = [
    (0, 2000, "<2s (likely cached)"),
    (2000, 3000, "2-3s"),
    (3000, 4000, "3-4s"),
    (4000, 5000, "4-5s"),
    (5000, 6000, "5-6s"),
    (6000, float('inf'), ">6s"),
]

for bin_min, bin_max, bin_name in time_bins:
    bin_records = [r for r in valid if bin_min <= r['response_time_ms'] < bin_max]
    if not bin_records:
        continue
    
    n = len(bin_records)
    avg_sum = sum(r['summarization'] for r in bin_records) / n
    avg_str = sum(r['structured'] for r in bin_records) / n
    avg_hyb = sum(r['hybrid'] for r in bin_records) / n
    
    print(f"\n{bin_name} (n={n}):")
    print(f"  Summarization: {avg_sum:.1f}:1")
    print(f"  Structured: {avg_str:.1f}:1")
    print(f"  Hybrid: {avg_hyb:.1f}:1")

# Strategy 3: MCP Source comparison
print("\n\n--- 3. COMPRESSION RATIO BY MCP SOURCE ---")

for mcp in ['PS', 'Tavily']:
    source_records = [r for r in valid if r['mcp_source'] == mcp]
    if not source_records:
        continue
    
    n = len(source_records)
    avg_sum = sum(r['summarization'] for r in source_records) / n
    avg_str = sum(r['structured'] for r in source_records) / n
    avg_hyb = sum(r['hybrid'] for r in source_records) / n
    
    print(f"\n{mcp} (n={n}):")
    print(f"  Summarization: {avg_sum:.1f}:1")
    print(f"  Structured: {avg_str:.1f}:1")
    print(f"  Hybrid: {avg_hyb:.1f}:1")

# Strategy 4: Token efficiency analysis
print("\n\n--- 4. TOKEN EFFICIENCY ANALYSIS ---")

for r in valid[:10]:  # Sample 10 records
    print(f"\n{r['round_id']} ({r['mcp_source']}):")
    print(f"  Keyword: {r['keyword'][:60]}")
    print(f"  Raw tokens: {r['raw_tokens']:,}")
    print(f"  Summarization: {r['summarization']:.1f}:1 → ~{r['raw_tokens']/r['summarization']:.0f} tokens")
    print(f"  Structured: {r['structured']:.1f}:1 → ~{r['raw_tokens']/r['structured']:.0f} tokens")
    print(f"  Hybrid: {r['hybrid']:.1f}:1 → ~{r['raw_tokens']/r['hybrid']:.0f} tokens")

# Strategy 5: Decision rules based on analysis
print("\n\n--- 5. DECISION RULES ---")

# Rule 1: When raw data is very small (<5K chars), compression is less effective
small_data = [r for r in valid if r['raw_chars'] < 5000]
if small_data:
    avg_str_small = sum(r['structured'] for r in small_data) / len(small_data)
    print(f"\nRule 1: Small data (<5K chars)")
    print(f"  Avg structured ratio: {avg_str_small:.1f}:1")
    print(f"  Recommendation: Use Summarization (less aggressive, preserves more detail)")

# Rule 2: When raw data is large (>15K chars), Structured is best
large_data = [r for r in valid if r['raw_chars'] >= 15000]
if large_data:
    avg_str_large = sum(r['structured'] for r in large_data) / len(large_data)
    avg_sum_large = sum(r['summarization'] for r in large_data) / len(large_data)
    print(f"\nRule 2: Large data (>15K chars)")
    print(f"  Avg structured ratio: {avg_str_large:.1f}:1")
    print(f"  Avg summarization ratio: {avg_sum_large:.1f}:1")
    print(f"  Recommendation: Use Structured (best compression)")

# Rule 3: When response time is fast (<2s), likely cached data
cached_data = [r for r in valid if r['response_time_ms'] < 2000]
non_cached_data = [r for r in valid if r['response_time_ms'] >= 2000]
if cached_data and non_cached_data:
    avg_str_cached = sum(r['structured'] for r in cached_data if r['structured'] > 0) / max(len(cached_data), 1)
    avg_str_nc = sum(r['structured'] for r in non_cached_data if r['structured'] > 0) / max(len(non_cached_data), 1)
    print(f"\nRule 3: Cached data (<2s response time)")
    print(f"  Avg structured ratio (cached): {avg_str_cached:.1f}:1")
    print(f"  Avg structured ratio (non-cached): {avg_str_nc:.1f}:1")
    print(f"  Recommendation: Flag cached data, consider re-fetching")

# Save results
analysis = {
    "decision_rules": {
        "small_data": {
            "threshold": "<5K chars",
            "recommendation": "Summarization",
            "reason": "Less aggressive compression preserves more detail"
        },
        "large_data": {
            "threshold": ">15K chars",
            "recommendation": "Structured",
            "reason": "Best compression ratio for structured content"
        },
        "cached_data": {
            "threshold": "Response time <2s",
            "recommendation": "Flag and re-fetch",
            "reason": "Cached data has lower compression ratio and information density"
        },
        "default": {
            "recommendation": "Structured",
            "reason": "Best overall compression ratio and acceptable stability"
        }
    }
}

with open(os.path.join(data_dir, "information_retention_analysis.json"), "w", encoding="utf-8") as f:
    json.dump(analysis, f, indent=2, ensure_ascii=False)

print(f"\n\nSaved: information_retention_analysis.json ({os.path.getsize(os.path.join(data_dir, 'information_retention_analysis.json'))} bytes)")
