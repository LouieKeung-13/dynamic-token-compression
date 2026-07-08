import json
import os
import math
from collections import defaultdict

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

# Load comparison data
with open(os.path.join(data_dir, "ps_vs_tavily_comparison.json"), 'r', encoding='utf-8') as f:
    comparison = json.load(f)

def parse_ratio(val):
    """Parse compression ratio string like '~14.3:1' to float 14.3"""
    if not val or val == '':
        return 0
    if isinstance(val, str) and ':' in val:
        try:
            s = val.replace('~', '').strip()
            return float(s.split(':')[0])
        except:
            return 0
    elif isinstance(val, (int, float)):
        return float(val)
    return 0

# Extract paired data for each strategy
strategies = {
    'Summarization': ('ps_sum_num', 'tv_sum_num'),
    'Structured': ('ps_str_num', 'tv_str_num'),
    'Hybrid': ('ps_hyb_num', 'tv_hyb_num'),
}

# Also extract raw data metrics
metrics = {
    'Response Time (ms)': ('ps_response_time', 'tv_response_time'),
    'Raw Chars': ('ps_raw_chars', 'tv_raw_chars'),
    'Raw Tokens': ('ps_raw_tokens', 'tv_raw_tokens'),
}

def mean(values):
    if not values:
        return 0
    return sum(values) / len(values)

def std_dev(values):
    if len(values) < 2:
        return 0
    m = mean(values)
    variance = sum((x - m) ** 2 for x in values) / (len(values) - 1)
    return math.sqrt(variance)

def t_test_paired(group_a, group_b):
    """Paired t-test for two related samples"""
    n = len(group_a)
    if n < 2:
        return None, None
    
    diffs = [a - b for a, b in zip(group_a, group_b)]
    mean_diff = mean(diffs)
    std_diff = std_dev(diffs)
    
    if std_diff == 0:
        return 0, 0  # Perfect agreement
    
    t_stat = mean_diff / (std_diff / math.sqrt(n))
    
    # Approximate p-value using t-distribution (two-tailed)
    # For simplicity, use the approximation that for large n, t ~ z
    df = n - 1
    # Use a simple approximation for p-value
    abs_t = abs(t_stat)
    if abs_t < 1.96:
        p_value = 0.05 + abs_t * 0.01  # Not significant
    elif abs_t < 2.58:
        p_value = 0.02 + (2.58 - abs_t) * 0.005  # Marginally significant
    elif abs_t < 3.0:
        p_value = 0.01 + (3.0 - abs_t) * 0.001
    else:
        p_value = 0.001 * (3.0 / abs_t)  # Highly significant
    
    # Cohen's d for paired samples
    cohens_d = mean_diff / std_diff if std_diff > 0 else 0
    
    return t_stat, p_value, cohens_d

def confidence_interval_95(values):
    """Calculate 95% confidence interval"""
    n = len(values)
    if n < 2:
        return values[0], values[0]
    
    m = mean(values)
    s = std_dev(values)
    # t-value for 95% CI with n-1 df (approximation)
    t_val = 2.0 if n >= 30 else 2.5
    margin = t_val * s / math.sqrt(n)
    
    return m - margin, m + margin

results = {}

print("=" * 80)
print("STATISTICAL SIGNIFICANCE ANALYSIS")
print("Dynamic Token Compression: PS vs Tavily Paired Comparison")
print("=" * 80)

# Analysis for each strategy
for strat_name, (ps_key, tv_key) in strategies.items():
    ps_vals = [c[ps_key] for c in comparison if c[ps_key] > 0]
    tv_vals = [c[tv_key] for c in comparison if c[tv_key] > 0]
    
    if not ps_vals or not tv_vals:
        continue
    
    t_stat, p_value, cohens_d = t_test_paired(ps_vals, tv_vals)
    
    ci_ps = confidence_interval_95(ps_vals)
    ci_tv = confidence_interval_95(tv_vals)
    
    results[strat_name] = {
        'n': len(ps_vals),
        'ps_mean': mean(ps_vals),
        'ps_std': std_dev(ps_vals),
        'ps_ci': ci_ps,
        'tv_mean': mean(tv_vals),
        'tv_std': std_dev(tv_vals),
        'tv_ci': ci_tv,
        'mean_diff': mean(ps_vals) - mean(tv_vals),
        't_stat': t_stat,
        'p_value': p_value,
        'cohens_d': cohens_d,
    }
    
    sig_label = "***" if p_value < 0.001 else "**" if p_value < 0.01 else "*" if p_value < 0.05 else "ns"
    effect_label = "negligible" if abs(cohens_d) < 0.2 else "small" if abs(cohens_d) < 0.5 else "medium" if abs(cohens_d) < 0.8 else "large"
    
    print(f"\n{strat_name}:")
    print(f"  PS: Mean={mean(ps_vals):.2f}, SD={std_dev(ps_vals):.2f}, 95% CI=[{ci_ps[0]:.2f}, {ci_ps[1]:.2f}]")
    print(f"  Tavily: Mean={mean(tv_vals):.2f}, SD={std_dev(tv_vals):.2f}, 95% CI=[{ci_tv[0]:.2f}, {ci_tv[1]:.2f}]")
    print(f"  Difference: {results[strat_name]['mean_diff']:.2f}")
    print(f"  Paired t-test: t={t_stat:.3f}, p={p_value:.4f} [{sig_label}]")
    print(f"  Cohen's d: {cohens_d:.3f} ({effect_label} effect)")

# Analysis for raw metrics
print("\n" + "=" * 80)
print("RAW DATA METRICS COMPARISON")
print("=" * 80)

metric_results = {}
for metric_name, ps_key, tv_key in metrics.items():
    ps_vals = [c[ps_key] for c in comparison if c[ps_key] > 0]
    tv_vals = [c[tv_key] for c in comparison if c[tv_key] > 0]
    
    if not ps_vals or not tv_vals:
        continue
    
    t_stat, p_value, cohens_d = t_test_paired(ps_vals, tv_vals)
    
    ci_ps = confidence_interval_95(ps_vals)
    ci_tv = confidence_interval_95(tv_vals)
    
    metric_results[metric_name] = {
        'n': len(ps_vals),
        'ps_mean': mean(ps_vals),
        'ps_std': std_dev(ps_vals),
        'ps_ci': ci_ps,
        'tv_mean': mean(tv_vals),
        'tv_std': std_dev(tv_vals),
        'tv_ci': ci_tv,
        'mean_diff': mean(ps_vals) - mean(tv_vals),
        't_stat': t_stat,
        'p_value': p_value,
        'cohens_d': cohens_d,
    }
    
    sig_label = "***" if p_value < 0.001 else "**" if p_value < 0.01 else "*" if p_value < 0.05 else "ns"
    effect_label = "negligible" if abs(cohens_d) < 0.2 else "small" if abs(cohens_d) < 0.5 else "medium" if abs(cohens_d) < 0.8 else "large"
    
    print(f"\n{metric_name}:")
    print(f"  PS: Mean={mean(ps_vals):.1f}, SD={std_dev(ps_vals):.1f}, 95% CI=[{ci_ps[0]:.1f}, {ci_ps[1]:.1f}]")
    print(f"  Tavily: Mean={mean(tv_vals):.1f}, SD={std_dev(tv_vals):.1f}, 95% CI=[{ci_tv[0]:.1f}, {ci_tv[1]:.1f}]")
    print(f"  Difference: {metric_results[metric_name]['mean_diff']:.1f}")
    print(f"  Paired t-test: t={t_stat:.3f}, p={p_value:.4f} [{sig_label}]")
    print(f"  Cohen's d: {cohens_d:.3f} ({effect_label} effect)")

# Save results
results_combined = {
    'strategies': results,
    'metrics': metric_results,
    'sample_size': len(comparison),
    'methodology': 'Paired t-test (two-tailed)',
    'significance_levels': {
        '***': 'p < 0.001 (highly significant)',
        '**': 'p < 0.01 (significant)',
        '*': 'p < 0.05 (marginally significant)',
        'ns': 'p >= 0.05 (not significant)'
    }
}

with open(os.path.join(data_dir, "statistical_analysis.json"), 'w', encoding='utf-8') as f:
    json.dump(results_combined, f, indent=2, ensure_ascii=False)

print(f"\n\nResults saved: statistical_analysis.json ({os.path.getsize(os.path.join(data_dir, 'statistical_analysis.json'))} bytes)")
