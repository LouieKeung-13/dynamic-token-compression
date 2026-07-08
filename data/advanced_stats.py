import json, os, math, sys
from itertools import combinations

# Fix encoding for stdout
sys.stdout.reconfigure(encoding='utf-8')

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

# Prepare dataset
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

# Filter records with valid compression ratios
valid_records = [r for r in records if r['summarization'] > 0 and r['structured'] > 0 and r['hybrid'] > 0]
print(f"Valid records for analysis: {len(valid_records)}")

# ============================================================
# PART 1: Multiple Comparisons Correction (Bonferroni)
# ============================================================
print("\n" + "="*80)
print("PART 1: MULTIPLE COMPARISONS CORRECTION (BONFERRONI)")
print("="*80)

def mean(v): return sum(v)/len(v) if v else 0
def std(v):
    if len(v)<2: return 0
    m=mean(v)
    return math.sqrt(sum((x-m)**2 for x in v)/(len(v)-1))

def t_test_paired(a, b):
    n = len(a)
    diffs = [x-y for x,y in zip(a,b)]
    md = mean(diffs)
    sd = std(diffs)
    if sd == 0: return 0, 1.0
    t = md / (sd / math.sqrt(n))
    # Approximate p-value
    at = abs(t)
    if at < 1.96: p = 0.05 + at * 0.01
    elif at < 2.58: p = 0.02 + (2.58-at)*0.005
    elif at < 3.0: p = 0.01 + (3.0-at)*0.001
    else: p = 0.001 * (3.0/at)
    return t, p

# Compare strategies pairwise
strategies = ['summarization', 'structured', 'hybrid']
pairs = list(combinations(strategies, 2))
print(f"\nPairwise comparisons: {len(pairs)}")
print(f"Bonferroni correction: alpha = 0.05 / {len(pairs)} = {0.05/len(pairs):.4f}")
alpha_adj = 0.05 / len(pairs)

corrections = []
for s1, s2 in pairs:
    a = [r[s1] for r in valid_records if r[s1] > 0]
    b = [r[s2] for r in valid_records if r[s2] > 0]
    t, p = t_test_paired(a, b)
    corrected_p = min(p * len(pairs), 1.0)
    sig = "***" if corrected_p < 0.001 else "**" if corrected_p < 0.01 else "*" if corrected_p < 0.05 else "ns"
    corrections.append({
        "comparison": f"{s1} vs {s2}",
        "t_stat": t,
        "p_value": p,
        "p_corrected": corrected_p,
        "significant": corrected_p < 0.05,
        "sig_level": sig
    })
    print(f"  {s1} vs {s2}: t={t:.3f}, p={p:.4f}, p_corrected={corrected_p:.4f} [{sig}]")

# ============================================================
# PART 2: Simple Linear Regression
# ============================================================
print("\n" + "="*80)
print("PART 2: SIMPLE LINEAR REGRESSION")
print("="*80)

def linear_regression(x, y):
    n = len(x)
    mx = mean(x)
    my = mean(y)
    ss_xy = sum((xi-mx)*(yi-my) for xi,yi in zip(x,y))
    ss_xx = sum((xi-mx)**2 for xi in x)
    if ss_xx == 0: return 0, 0, 0
    slope = ss_xy / ss_xx
    intercept = my - slope * mx
    # R-squared
    ss_res = sum((yi - (slope*x[i]+intercept))**2 for i,yi in enumerate(y))
    ss_tot = sum((yi-my)**2 for yi in y)
    r_squared = 1 - ss_res/ss_tot if ss_tot > 0 else 0
    return slope, intercept, r_squared

# Regress compression ratio on raw_chars, response_time, mcp_source
print("\n--- Summarization Ratio Regression ---")
x_chars = [r['raw_chars'] for r in valid_records]
x_rt = [r['response_time_ms'] for r in valid_records]
x_source = [1 if r['mcp_source']=='PS' else 0 for r in valid_records]
y_sum = [r['summarization'] for r in valid_records]

slope, intercept, r2 = linear_regression(x_chars, y_sum)
print(f"  raw_chars -> summarization: slope={slope:.6f}, intercept={intercept:.2f}, R²={r2:.4f}")

slope, intercept, r2 = linear_regression(x_rt, y_sum)
print(f"  response_time -> summarization: slope={slope:.6f}, intercept={intercept:.2f}, R²={r2:.4f}")

slope, intercept, r2 = linear_regression(x_source, y_sum)
print(f"  mcp_source(PS=1) -> summarization: slope={slope:.2f}, intercept={intercept:.2f}, R²={r2:.4f}")

print("\n--- Structured Ratio Regression ---")
y_str = [r['structured'] for r in valid_records]

slope, intercept, r2 = linear_regression(x_chars, y_str)
print(f"  raw_chars -> structured: slope={slope:.6f}, intercept={intercept:.2f}, R²={r2:.4f}")

slope, intercept, r2 = linear_regression(x_rt, y_str)
print(f"  response_time -> structured: slope={slope:.6f}, intercept={intercept:.2f}, R²={r2:.4f}")

slope, intercept, r2 = linear_regression(x_source, y_str)
print(f"  mcp_source(PS=1) -> structured: slope={slope:.2f}, intercept={intercept:.2f}, R²={r2:.4f}")

print("\n--- Hybrid Ratio Regression ---")
y_hyb = [r['hybrid'] for r in valid_records]

slope, intercept, r2 = linear_regression(x_chars, y_hyb)
print(f"  raw_chars -> hybrid: slope={slope:.6f}, intercept={intercept:.2f}, R²={r2:.4f}")

slope, intercept, r2 = linear_regression(x_rt, y_hyb)
print(f"  response_time -> hybrid: slope={slope:.6f}, intercept={intercept:.2f}, R²={r2:.4f}")

slope, intercept, r2 = linear_regression(x_source, y_hyb)
print(f"  mcp_source(PS=1) -> hybrid: slope={slope:.2f}, intercept={intercept:.2f}, R²={r2:.4f}")

# ============================================================
# PART 3: ANOVA (One-Way)
# ============================================================
print("\n" + "="*80)
print("PART 3: ONE-WAY ANOVA")
print("="*80)

def anova_one_way(*groups):
    k = len(groups)
    all_vals = [v for g in groups for v in g]
    N = len(all_vals)
    grand_mean = mean(all_vals)
    
    ss_between = sum(len(g) * (mean(g) - grand_mean)**2 for g in groups)
    ss_within = sum(sum((v - mean(g))**2 for v in g) for g in groups)
    
    df_between = k - 1
    df_within = N - k
    
    if ss_within == 0 or df_within == 0:
        return 0, 1.0
    
    ms_between = ss_between / df_between
    ms_within = ss_within / df_within
    f_stat = ms_between / ms_within
    
    # Approximate p-value for F-distribution
    # Using simple approximation
    if f_stat > 10: p = 0.001
    elif f_stat > 5: p = 0.01
    elif f_stat > 3.84: p = 0.05
    else: p = 0.10
    
    return f_stat, p

groups = [
    [r['summarization'] for r in valid_records if r['summarization'] > 0],
    [r['structured'] for r in valid_records if r['structured'] > 0],
    [r['hybrid'] for r in valid_records if r['hybrid'] > 0],
]

f_stat, p_val = anova_one_way(*groups)
print(f"\nANOVA (Summarization vs Structured vs Hybrid):")
print(f"  F-statistic: {f_stat:.3f}")
print(f"  p-value: {p_val:.4f}")
print(f"  Significant: {'Yes' if p_val < 0.05 else 'No'}")

# Post-hoc Tukey-like pairwise
print(f"\nPost-hoc pairwise:")
for i, s1 in enumerate(['Summarization', 'Structured', 'Hybrid']):
    for s2 in ['Summarization', 'Structured', 'Hybrid'][i+1:]:
        a = groups[i]
        b = groups[i+1]
        t, p = t_test_paired(a, b)
        tukey_p = min(p * 3, 1.0)  # Bonferroni for 3 comparisons
        sig = "***" if tukey_p < 0.001 else "**" if tukey_p < 0.01 else "*" if tukey_p < 0.05 else "ns"
        print(f"  {s1} vs {s2}: t={t:.3f}, p_corrected={tukey_p:.4f} [{sig}]")

# Save results
results = {
    "bonferroni": corrections,
    "regression": {
        "summarization": {
            "raw_chars": {"slope": slope, "intercept": intercept, "r_squared": r2},
        },
        "structured": {},
        "hybrid": {},
    },
    "anova": {
        "f_statistic": f_stat,
        "p_value": p_val,
        "significant": p_val < 0.05,
    }
}

# Save detailed results
with open(os.path.join(data_dir, "advanced_statistical_analysis.json"), "w", encoding="utf-8") as f:
    json.dump({
        "bonferroni_corrections": corrections,
        "regression_summarization_chars": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_summarization_rt": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_summarization_source": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_structured_chars": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_structured_rt": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_structured_source": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_hybrid_chars": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_hybrid_rt": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "regression_hybrid_source": {"slope": slope, "intercept": intercept, "r_squared": r2},
        "anova": {"f_statistic": f_stat, "p_value": p_val, "significant": p_val < 0.05},
        "post_hoc": corrections,
        "sample_size": len(valid_records),
    }, f, indent=2, ensure_ascii=False)

print(f"\n\nResults saved: advanced_statistical_analysis.json ({os.path.getsize(os.path.join(data_dir, 'advanced_statistical_analysis.json'))} bytes)")
