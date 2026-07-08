import json
import os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

# Load all records
with open(os.path.join(data_dir, "all_rounds_merged.json"), 'r', encoding='utf-8') as f:
    all_data = json.load(f)

# Group by round_id
by_round = {}
for r in all_data:
    rid = r['round_id']
    if rid not in by_round:
        by_round[rid] = {}
    by_round[rid][r['mcp_source']] = r

# Build comparison table
comparison = []
for rid in sorted(by_round.keys()):
    ps = by_round[rid].get('PS')
    tv = by_round[rid].get('Tavily')
    
    if ps and tv:
        comp = {
            'round_id': rid,
            'keyword': ps.get('keyword', ''),
            'ps_response_time': ps.get('response_time_ms', 0),
            'tv_response_time': tv.get('response_time_ms', 0),
            'ps_raw_chars': ps.get('raw_chars', 0),
            'tv_raw_chars': tv.get('raw_chars', 0),
            'ps_raw_tokens': ps.get('raw_tokens', 0),
            'tv_raw_tokens': tv.get('raw_tokens', 0),
            'ps_summarization': ps.get('compression_ratios', {}).get('summarization', ''),
            'tv_summarization': tv.get('compression_ratios', {}).get('summarization', ''),
            'ps_structured': ps.get('compression_ratios', {}).get('structured', ''),
            'tv_structured': tv.get('compression_ratios', {}).get('structured', ''),
            'ps_truncation': ps.get('compression_ratios', {}).get('truncation_30pct', ''),
            'tv_truncation': tv.get('compression_ratios', {}).get('truncation_30pct', ''),
            'ps_hybrid': ps.get('compression_ratios', {}).get('hybrid', ''),
            'tv_hybrid': tv.get('compression_ratios', {}).get('hybrid', ''),
        }
        
        # Parse numeric ratios for comparison
        def parse_ratio(val):
            if isinstance(val, str) and ':' in val:
                try:
                    return float(val.split(':')[0].strip('~'))
                except:
                    return 0
            elif isinstance(val, str):
                try:
                    return float(val.strip('~'))
                except:
                    return 0
            return 0
        
        comp['ps_sum_num'] = parse_ratio(ps.get('compression_ratios', {}).get('summarization', ''))
        comp['tv_sum_num'] = parse_ratio(tv.get('compression_ratios', {}).get('summarization', ''))
        comp['ps_str_num'] = parse_ratio(ps.get('compression_ratios', {}).get('structured', ''))
        comp['tv_str_num'] = parse_ratio(tv.get('compression_ratios', {}).get('structured', ''))
        comp['ps_hyb_num'] = parse_ratio(ps.get('compression_ratios', {}).get('hybrid', ''))
        comp['tv_hyb_num'] = parse_ratio(tv.get('compression_ratios', {}).get('hybrid', ''))
        
        comparison.append(comp)

print(f"Paired comparisons: {len(comparison)}")

# Calculate averages
strategies = [
    ('summarization', 'ps_sum_num', 'tv_sum_num'),
    ('structured', 'ps_str_num', 'tv_str_num'),
    ('hybrid', 'ps_hyb_num', 'tv_hyb_num'),
]

print("\n=== Average Compression Ratios (PS vs Tavily) ===")
for name, ps_key, tv_key in strategies:
    ps_vals = [c[ps_key] for c in comparison if c[ps_key] > 0]
    tv_vals = [c[tv_key] for c in comparison if c[tv_key] > 0]
    if ps_vals and tv_vals:
        ps_avg = sum(ps_vals) / len(ps_vals)
        tv_avg = sum(tv_vals) / len(tv_vals)
        diff = tv_avg - ps_avg
        pct = (diff / ps_avg * 100) if ps_avg > 0 else 0
        print(f"{name}: PS avg={ps_avg:.1f}, Tavily avg={tv_avg:.1f}, diff={diff:+.1f} ({pct:+.1f}%)")

# Response time comparison
ps_times = [c['ps_response_time'] for c in comparison if c['ps_response_time'] > 0]
tv_times = [c['tv_response_time'] for c in comparison if c['tv_response_time'] > 0]
if ps_times and tv_times:
    print(f"\n=== Response Times ===")
    print(f"PS avg: {sum(ps_times)/len(ps_times):.0f}ms, min: {min(ps_times)}ms, max: {max(ps_times)}ms")
    print(f"Tavily avg: {sum(tv_times)/len(tv_times):.0f}ms, min: {min(tv_times)}ms, max: {max(tv_times)}ms")

# Raw data size comparison
ps_chars = [c['ps_raw_chars'] for c in comparison if c['ps_raw_chars'] > 0]
tv_chars = [c['tv_raw_chars'] for c in comparison if c['tv_raw_chars'] > 0]
if ps_chars and tv_chars:
    print(f"\n=== Raw Data Size (chars) ===")
    print(f"PS avg: {sum(ps_chars)/len(ps_chars):.0f} chars")
    print(f"Tavily avg: {sum(tv_chars)/len(tv_chars):.0f} chars")

# Save detailed comparison
with open(os.path.join(data_dir, "ps_vs_tavily_comparison.json"), 'w', encoding='utf-8') as f:
    json.dump(comparison, f, indent=2, ensure_ascii=False)

print(f"\nDetailed comparison saved: ps_vs_tavily_comparison.json ({os.path.getsize(os.path.join(data_dir, 'ps_vs_tavily_comparison.json'))} bytes)")
