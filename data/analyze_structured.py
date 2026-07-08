import json, os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

# Load all merged data
with open(os.path.join(data_dir, "all_rounds_merged.json"), "r", encoding="utf-8") as f:
    all_data = json.load(f)

# Load comparison data for paired analysis
with open(os.path.join(data_dir, "ps_vs_tavily_comparison.json"), "r", encoding="utf-8") as f:
    comparison = json.load(f)

def parse_ratio(val):
    if not val or val == '': return 0
    if isinstance(val, str) and ':' in val:
        try: return float(val.replace('~','').strip().split(':')[0])
        except: return 0
    elif isinstance(val, (int, float)): return float(val)
    return 0

# Extract Structured compression ratios from all records
structured_data = []
for r in all_data:
    sr = r.get('compression_ratios', {})
    struct_val = parse_ratio(sr.get('structured', ''))
    summar_val = parse_ratio(sr.get('summarization', ''))
    hybrid_val = parse_ratio(sr.get('hybrid', ''))
    
    structured_data.append({
        'round_id': r.get('round_id', ''),
        'keyword': r.get('keyword', ''),
        'mcp_source': r.get('mcp_source', ''),
        'response_time_ms': r.get('response_time_ms', 0),
        'raw_chars': r.get('raw_chars', 0),
        'raw_tokens': r.get('raw_tokens', 0),
        'structured_ratio': struct_val,
        'summarization_ratio': summar_val,
        'hybrid_ratio': hybrid_val,
        'top_sources': r.get('top_sources', []),
    })

# Sort by structured ratio descending
sorted_by_struct = sorted(structured_data, key=lambda x: x['structured_ratio'], reverse=True)

print("="*80)
print("STRUCTURED COMPRESSION RATIO ANALYSIS")
print("="*80)

print("\n--- TOP 5 HIGHEST STRUCTURED RATIOS ---")
for item in sorted_by_struct[:5]:
    print(f"\n{item['round_id']} ({item['mcp_source']}): {item['structured_ratio']:.1f}:1")
    print(f"  Keyword: {item['keyword']}")
    print(f"  Raw chars: {item['raw_chars']:,}, Raw tokens: {item['raw_tokens']:,}")
    print(f"  Summarization: {item['summarization_ratio']:.1f}:1, Hybrid: {item['hybrid_ratio']:.1f}:1")
    print(f"  Top sources: {', '.join(item['top_sources'][:5])}")

print("\n--- BOTTOM 5 LOWEST STRUCTURED RATIOS ---")
for item in sorted_by_struct[-5:]:
    print(f"\n{item['round_id']} ({item['mcp_source']}): {item['structured_ratio']:.1f}:1")
    print(f"  Keyword: {item['keyword']}")
    print(f"  Raw chars: {item['raw_chars']:,}, Raw tokens: {item['raw_tokens']:,}")
    print(f"  Summarization: {item['summarization_ratio']:.1f}:1, Hybrid: {item['hybrid_ratio']:.1f}:1")
    print(f"  Top sources: {', '.join(item['top_sources'][:5])}")

# Analyze patterns
print("\n" + "="*80)
print("PATTERN ANALYSIS")
print("="*80)

# Group by source type
ps_structured = [item['structured_ratio'] for item in structured_data if item['mcp_source'] == 'PS' and item['structured_ratio'] > 0]
tv_structured = [item['structured_ratio'] for item in structured_data if item['mcp_source'] == 'Tavily' and item['structured_ratio'] > 0]

print(f"\nPS Structured Ratios: n={len(ps_structured)}, mean={sum(ps_structured)/len(ps_structured):.1f}, min={min(ps_structured):.1f}, max={max(ps_structured):.1f}")
print(f"Tavily Structured Ratios: n={len(tv_structured)}, mean={sum(tv_structured)/len(tv_structured):.1f}, min={min(tv_structured):.1f}, max={max(tv_structured):.1f}")

# Correlation with raw data size
print("\n--- CORRELATION: Raw Data Size vs Structured Compression Ratio ---")
high_raw = [item for item in structured_data if item['raw_chars'] > 20000 and item['structured_ratio'] > 0]
low_raw = [item for item in structured_data if item['raw_chars'] <= 20000 and item['structured_ratio'] > 0]

if high_raw:
    print(f"High raw data (>20K chars): n={len(high_raw)}, avg structured ratio={sum(i['structured_ratio'] for i in high_raw)/len(high_raw):.1f}")
if low_raw:
    print(f"Low raw data (<=20K chars): n={len(low_raw)}, avg structured ratio={sum(i['structured_ratio'] for i in low_raw)/len(low_raw):.1f}")

# Correlation with response time
print("\n--- CORRELATION: Response Time vs Structured Compression Ratio ---")
fast = [item for item in structured_data if item['response_time_ms'] < 3000 and item['structured_ratio'] > 0]
slow = [item for item in structured_data if item['response_time_ms'] >= 3000 and item['structured_ratio'] > 0]

if fast:
    print(f"Fast response (<3s): n={len(fast)}, avg structured ratio={sum(i['structured_ratio'] for i in fast)/len(fast):.1f}")
if slow:
    print(f"Slow response (>=3s): n={len(slow)}, avg structured ratio={sum(i['structured_ratio'] for i in slow)/len(slow):.1f}")

# Save detailed analysis
analysis = {
    "top5_high": sorted_by_struct[:5],
    "bottom5_low": sorted_by_struct[-5:],
    "ps_stats": {"n": len(ps_structured), "mean": sum(ps_structured)/len(ps_structured) if ps_structured else 0, "min": min(ps_structured) if ps_structured else 0, "max": max(ps_structured) if ps_structured else 0},
    "tv_stats": {"n": len(tv_structured), "mean": sum(tv_structured)/len(tv_structured) if tv_structured else 0, "min": min(tv_structured) if tv_structured else 0, "max": max(tv_structured) if tv_structured else 0},
    "high_raw_correlation": {"n": len(high_raw), "avg_ratio": sum(i['structured_ratio'] for i in high_raw)/len(high_raw) if high_raw else 0},
    "low_raw_correlation": {"n": len(low_raw), "avg_ratio": sum(i['structured_ratio'] for i in low_raw)/len(low_raw) if low_raw else 0},
    "fast_response_correlation": {"n": len(fast), "avg_ratio": sum(i['structured_ratio'] for i in fast)/len(fast) if fast else 0},
    "slow_response_correlation": {"n": len(slow), "avg_ratio": sum(i['structured_ratio'] for i in slow)/len(slow) if slow else 0},
}

with open(os.path.join(data_dir, "structured_ratio_analysis.json"), "w", encoding="utf-8") as f:
    json.dump(analysis, f, indent=2, ensure_ascii=False)

print(f"\n\nAnalysis saved: structured_ratio_analysis.json ({os.path.getsize(os.path.join(data_dir, 'structured_ratio_analysis.json'))} bytes)")
