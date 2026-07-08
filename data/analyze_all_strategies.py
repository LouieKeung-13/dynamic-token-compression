import json, os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

with open(os.path.join(data_dir, "all_rounds_merged.json"), "r", encoding="utf-8") as f:
    all_data = json.load(f)

def parse_ratio(val):
    if not val or val == '': return 0
    if isinstance(val, str) and ':' in val:
        try: return float(val.replace('~','').strip().split(':')[0])
        except: return 0
    elif isinstance(val, (int, float)): return float(val)
    return 0

# Extract all compression ratios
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
        'top_sources': r.get('top_sources', []),
    })

strategies = ['Summarization', 'Structured', 'Truncation', 'Hybrid']
strategy_keys = ['summarization', 'structured', 'truncation', 'hybrid']

print("="*80)
print("ALL STRATEGIES PARAMETER ANALYSIS")
print("="*80)

for strat_name, strat_key in zip(strategies, strategy_keys):
    vals = [r[strat_key] for r in records if r[strat_key] > 0]
    if not vals:
        continue
    
    print(f"\n{'='*60}")
    print(f"STRATEGY: {strat_name}")
    print(f"{'='*60}")
    print(f"  Count: {len(vals)}")
    print(f"  Mean: {sum(vals)/len(vals):.1f}:1")
    print(f"  Min: {min(vals):.1f}:1")
    print(f"  Max: {max(vals):.1f}:1")
    print(f"  Std Dev: {((sum((x-sum(vals)/len(vals))**2 for x in vals))/(len(vals)-1))**0.5:.1f}")
    
    # Top 5
    sorted_records = sorted(records, key=lambda x: x[strat_key], reverse=True)
    print(f"\n  TOP 5:")
    for r in sorted_records[:5]:
        print(f"    {r['round_id']} ({r['mcp_source']}): {r[strat_key]:.1f}:1 — {r['keyword'][:60]}")
    
    # Bottom 5
    print(f"\n  BOTTOM 5:")
    for r in sorted_records[-5:]:
        print(f"    {r['round_id']} ({r['mcp_source']}): {r[strat_key]:.1f}:1 — {r['keyword'][:60]}")
    
    # Correlation: Raw data size
    high_raw = [r[strat_key] for r in records if r['raw_chars'] > 15000 and r[strat_key] > 0]
    low_raw = [r[strat_key] for r in records if r['raw_chars'] <= 15000 and r[strat_key] > 0]
    if high_raw:
        print(f"\n  HIGH RAW DATA (>15K chars): avg={sum(high_raw)/len(high_raw):.1f}:1 (n={len(high_raw)})")
    if low_raw:
        print(f"  LOW RAW DATA (<=15K chars): avg={sum(low_raw)/len(low_raw):.1f}:1 (n={len(low_raw)})")
    
    # Correlation: Response time
    fast = [r[strat_key] for r in records if r['response_time_ms'] < 3000 and r[strat_key] > 0]
    slow = [r[strat_key] for r in records if r['response_time_ms'] >= 3000 and r[strat_key] > 0]
    if fast:
        print(f"  FAST RESPONSE (<3s): avg={sum(fast)/len(fast):.1f}:1 (n={len(fast)})")
    if slow:
        print(f"  SLOW RESPONSE (>=3s): avg={sum(slow)/len(slow):.1f}:1 (n={len(slow)})")
    
    # By MCP Source
    ps_vals = [r[strat_key] for r in records if r['mcp_source'] == 'PS' and r[strat_key] > 0]
    tv_vals = [r[strat_key] for r in records if r['mcp_source'] == 'Tavily' and r[strat_key] > 0]
    if ps_vals:
        print(f"  PS: avg={sum(ps_vals)/len(ps_vals):.1f}:1 (n={len(ps_vals)})")
    if tv_vals:
        print(f"  Tavily: avg={sum(tv_vals)/len(tv_vals):.1f}:1 (n={len(tv_vals)})")

# Save full analysis
analysis = {
    "strategies": {}
}
for strat_name, strat_key in zip(strategies, strategy_keys):
    vals = [r[strat_key] for r in records if r[strat_key] > 0]
    if not vals:
        continue
    analysis["strategies"][strat_name] = {
        "count": len(vals),
        "mean": sum(vals)/len(vals),
        "min": min(vals),
        "max": max(vals),
        "std": ((sum((x-sum(vals)/len(vals))**2 for x in vals))/(len(vals)-1))**0.5,
        "ps_avg": sum(r[strat_key] for r in records if r['mcp_source']=='PS' and r[strat_key]>0)/len([r[strat_key] for r in records if r['mcp_source']=='PS' and r[strat_key]>0]) if [r[strat_key] for r in records if r['mcp_source']=='PS' and r[strat_key]>0] else 0,
        "tv_avg": sum(r[strat_key] for r in records if r['mcp_source']=='Tavily' and r[strat_key]>0)/len([r[strat_key] for r in records if r['mcp_source']=='Tavily' and r[strat_key]>0]) if [r[strat_key] for r in records if r['mcp_source']=='Tavily' and r[strat_key]>0] else 0,
    }

with open(os.path.join(data_dir, "all_strategies_analysis.json"), "w", encoding="utf-8") as f:
    json.dump(analysis, f, indent=2, ensure_ascii=False)

print(f"\n\nAnalysis saved: all_strategies_analysis.json ({os.path.getsize(os.path.join(data_dir, 'all_strategies_analysis.json'))} bytes)")
