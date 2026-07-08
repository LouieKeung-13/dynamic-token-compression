import json, os, math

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

def mean(v): return sum(v)/len(v) if v else 0
def std(v):
    if len(v)<2: return 0
    m=mean(v)
    return math.sqrt(sum((x-m)**2 for x in v)/(len(v)-1))

records = []
for r in all_data:
    sr = r.get('compression_ratios', {})
    records.append({
        'round_id': r.get('round_id', ''),
        'keyword': r.get('keyword', ''),
        'mcp_source': r.get('mcp_source', ''),
        'response_time_ms': r.get('response_time_ms', 0),
        'raw_chars': r.get('raw_chars', 0),
        'summarization': parse_ratio(sr.get('summarization', '')),
        'structured': parse_ratio(sr.get('structured', '')),
        'hybrid': parse_ratio(sr.get('hybrid', '')),
    })

# Valid records
valid = [r for r in records if r['summarization'] > 0 and r['structured'] > 0 and r['hybrid'] > 0]
print(f"Total valid records: {len(valid)}")

# ============================================================
# SENSITIVITY ANALYSIS
# ============================================================
print("\n" + "="*80)
print("SENSITIVITY ANALYSIS")
print("="*80)

# 1. Remove top 5% and bottom 5% compression ratios
for strat_name, strat_key in [('Summarization', 'summarization'), ('Structured', 'structured'), ('Hybrid', 'hybrid')]:
    vals = sorted([r[strat_key] for r in valid if r[strat_key] > 0])
    n = len(vals)
    idx_5 = int(n * 0.05)
    idx_95 = int(n * 0.95)
    
    original_mean = mean(vals)
    trimmed = vals[idx_5:idx_95]
    trimmed_mean = mean(trimmed)
    
    print(f"\n{strat_name}:")
    print(f"  Original: n={n}, mean={original_mean:.1f}:1")
    print(f"  Trimmed (top/bottom 5% removed): n={len(trimmed)}, mean={trimmed_mean:.1f}:1")
    print(f"  Change: {(trimmed_mean-original_mean)/original_mean*100:+.1f}%")
    print(f"  Conclusion: {'CONCLUSION HOLDS' if abs(trimmed_mean-original_mean) < 2 else 'CONCLUSION CHANGES'}")

# 2. Remove extreme response times (top/bottom 5%)
print(f"\nResponse Time Filtering:")
rt_vals = sorted([r['response_time_ms'] for r in valid])
n = len(rt_vals)
idx_5 = int(n * 0.05)
idx_95 = int(n * 0.95)
rt_trimmed = rt_vals[idx_5:idx_95]
rt_original = mean(rt_vals)
rt_trimmed_mean = mean(rt_trimmed)
print(f"  Original: n={n}, mean={rt_original:.0f}ms")
print(f"  Trimmed: n={len(rt_trimmed)}, mean={rt_trimmed_mean:.0f}ms")

# 3. Remove Tavily cached results (response time < 2000ms often indicates cache)
print(f"\nCached Results Filtering:")
non_cached = [r for r in valid if r['response_time_ms'] >= 2000]
cached = [r for r in valid if r['response_time_ms'] < 2000]
print(f"  Cached (<2s): n={len(cached)}")
print(f"  Non-cached (>=2s): n={len(non_cached)}")

for strat_name, strat_key in [('Summarization', 'summarization'), ('Structured', 'structured'), ('Hybrid', 'hybrid')]:
    cached_vals = [r[strat_key] for r in cached if r[strat_key] > 0]
    non_cached_vals = [r[strat_key] for r in non_cached if r[strat_key] > 0]
    if cached_vals and non_cached_vals:
        cached_mean = mean(cached_vals)
        nc_mean = mean(non_cached_vals)
        print(f"  {strat_name}: Cached={cached_mean:.1f}, Non-cached={nc_mean:.1f}, Diff={(nc_mean-cached_mean)/cached_mean*100:+.1f}%")

# 4. PS-only subset
print(f"\nPS-Only Subset:")
ps_only = [r for r in valid if r['mcp_source'] == 'PS']
print(f"  PS records: n={len(ps_only)}")
for strat_name, strat_key in [('Summarization', 'summarization'), ('Structured', 'structured'), ('Hybrid', 'hybrid')]:
    vals = [r[strat_key] for r in ps_only if r[strat_key] > 0]
    if vals:
        print(f"  {strat_name}: mean={mean(vals):.1f}, min={min(vals):.1f}, max={max(vals):.1f}")

# 5. Tavily-only subset
print(f"\nTavily-Only Subset:")
tv_only = [r for r in valid if r['mcp_source'] == 'Tavily']
print(f"  Tavily records: n={len(tv_only)}")
for strat_name, strat_key in [('Summarization', 'summarization'), ('Structured', 'structured'), ('Hybrid', 'hybrid')]:
    vals = [r[strat_key] for r in tv_only if r[strat_key] > 0]
    if vals:
        print(f"  {strat_name}: mean={mean(vals):.1f}, min={min(vals):.1f}, max={max(vals):.1f}")

# Save results
sensitivity = {
    "total_valid_records": len(valid),
    "trimmed_analysis": {},
    "cached_vs_non_cached": {},
    "ps_only": {},
    "tv_only": {},
}

for strat_name, strat_key in [('Summarization', 'summarization'), ('Structured', 'structured'), ('Hybrid', 'hybrid')]:
    vals = sorted([r[strat_key] for r in valid if r[strat_key] > 0])
    idx_5 = int(len(vals) * 0.05)
    idx_95 = int(len(vals) * 0.95)
    trimmed = vals[idx_5:idx_95]
    
    sensitivity["trimmed_analysis"][strat_name] = {
        "original_mean": mean(vals),
        "trimmed_mean": mean(trimmed),
        "change_pct": (mean(trimmed)-mean(vals))/mean(vals)*100,
        "conclusion_holds": abs(mean(trimmed)-mean(vals)) < 2
    }

with open(os.path.join(data_dir, "sensitivity_analysis.json"), "w", encoding="utf-8") as f:
    json.dump(sensitivity, f, indent=2, ensure_ascii=False)

print(f"\n\nResults saved: sensitivity_analysis.json ({os.path.getsize(os.path.join(data_dir, 'sensitivity_analysis.json'))} bytes)")
