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
        'summarization': parse_ratio(sr.get('summarization', '')),
        'structured': parse_ratio(sr.get('structured', '')),
        'hybrid': parse_ratio(sr.get('hybrid', '')),
    })

valid = [r for r in records if r['summarization'] > 0 and r['structured'] > 0 and r['hybrid'] > 0]
print(f"Total valid records: {len(valid)}")

# ============================================================
# EFFECT SIZE WITH CONFIDENCE INTERVALS
# ============================================================
print("\n" + "="*80)
print("EFFECT SIZE REPORT (Cohen's d with 95% CI)")
print("="*80)

def cohens_d_paired(a, b):
    """Paired sample Cohen's d"""
    n = len(a)
    diffs = [x-y for x,y in zip(a,b)]
    md = mean(diffs)
    sd = std(diffs)
    if sd == 0: return 0, 0, 0
    d = md / sd
    # SE for d
    se = math.sqrt((n / (sum((x-md)**2 for x in diffs)) + d**2 / (4*n))) * sd
    # 95% CI
    ci_lower = d - 1.96 * se
    ci_upper = d + 1.96 * se
    return d, ci_lower, ci_upper

def cohens_d_independent(group1, group2):
    """Independent sample Cohen's d (pooled SD)"""
    n1, n2 = len(group1), len(group2)
    m1, m2 = mean(group1), mean(group2)
    s1, s2 = std(group1), std(group2)
    pooled_se = math.sqrt((s1**2/n1) + (s2**2/n2))
    pooled_sd = math.sqrt(((n1-1)*s1**2 + (n2-1)*s2**2) / (n1+n2-2)) if n1+n2 > 2 else 1
    if pooled_sd == 0: return 0, 0, 0
    d = (m1-m2) / pooled_sd
    # 95% CI
    se = math.sqrt((n1+n2)/(n1*n2) + d**2/(2*(n1+n2-2)))
    ci_lower = d - 1.96 * pooled_se
    ci_upper = d + 1.96 * pooled_se
    return d, ci_lower, ci_upper

# Pairwise comparisons
comparisons = [
    ("Summarization vs Structured", 'summarization', 'structured'),
    ("Summarization vs Hybrid", 'summarization', 'hybrid'),
    ("Structured vs Hybrid", 'structured', 'hybrid'),
]

effect_sizes = []
for name, s1, s2 in comparisons:
    a = [r[s1] for r in valid if r[s1] > 0]
    b = [r[s2] for r in valid if r[s2] > 0]
    
    d_paired, dl_paired, du_paired = cohens_d_paired(a, b)
    d_indep, dl_indep, du_indep = cohens_d_independent(a, b)
    
    # Interpretation
    def interpret(d):
        ad = abs(d)
        if ad < 0.2: return "negligible"
        elif ad < 0.5: return "small"
        elif ad < 0.8: return "medium"
        else: return "large"
    
    print(f"\n{name}:")
    print(f"  Paired Cohen's d: {d_paired:.3f} ({interpret(d_paired)})")
    print(f"  Paired 95% CI: [{dl_paired:.3f}, {du_paired:.3f}]")
    print(f"  Independent Cohen's d: {d_indep:.3f} ({interpret(d_indep)})")
    print(f"  Independent 95% CI: [{dl_indep:.3f}, {du_indep:.3f}]")
    
    effect_sizes.append({
        "comparison": name,
        "paired_d": d_paired,
        "paired_ci": [dl_paired, du_paired],
        "independent_d": d_indep,
        "independent_ci": [dl_indep, du_indep],
        "interpretation": interpret(d_paired),
    })

# Effect size by MCP Source
print("\n" + "="*80)
print("EFFECT SIZE BY MCP SOURCE")
print("="*80)

ps_records = [r for r in valid if r['mcp_source'] == 'PS']
tv_records = [r for r in valid if r['mcp_source'] == 'Tavily']

for strat_name, strat_key in [("Summarization", "summarization"), ("Structured", "structured"), ("Hybrid", "hybrid")]:
    ps_vals = [r[strat_key] for r in ps_records if r[strat_key] > 0]
    tv_vals = [r[strat_key] for r in tv_records if r[strat_key] > 0]
    if ps_vals and tv_vals:
        d, dl, du = cohens_d_independent(ps_vals, tv_vals)
        print(f"\n{strat_name} (PS vs Tavily):")
        print(f"  Cohen's d: {d:.3f} ({interpret(d)})")
        print(f"  95% CI: [{dl:.3f}, {du:.3f}]")
        print(f"  PS mean: {mean(ps_vals):.1f}, Tavily mean: {mean(tv_vals):.1f}")

# Save results
with open(os.path.join(data_dir, "effect_sizes.json"), "w", encoding="utf-8") as f:
    json.dump(effect_sizes, f, indent=2, ensure_ascii=False)

print(f"\n\nSaved: effect_sizes.json ({os.path.getsize(os.path.join(data_dir, 'effect_sizes.json'))} bytes)")
