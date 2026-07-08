import json, os, math, random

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

valid = [r for r in records if r['summarization'] > 0 and r['structured'] > 0 and r['hybrid'] > 0]
print(f"Total valid records: {len(valid)}")

# ============================================================
# CROSS-VALIDATION
# ============================================================
print("\n" + "="*80)
print("CROSS-VALIDATION")
print("="*80)

# Group by round_id (each keyword has PS + Tavily)
by_round = {}
for r in valid:
    rid = r['round_id']
    if rid not in by_round:
        by_round[rid] = []
    by_round[rid].append(r)

round_ids = sorted(by_round.keys())
print(f"\nUnique keywords: {len(round_ids)}")

# 5-fold cross-validation
random.seed(42)  # Reproducibility
fold_size = len(round_ids) // 5
folds = []
for i in range(5):
    fold = round_ids[i*fold_size:(i+1)*fold_size]
    folds.append(fold)

# Shuffle folds for better distribution
random.shuffle(folds)

print(f"\nFold sizes: {[len(f) for f in folds]}")

# For each fold, train on 4 folds, test on 1
results = {
    "fold_results": [],
    "overall": {}
}

for fold_idx in range(5):
    test_fold = folds[fold_idx]
    train_folds = [f for i, f in enumerate(folds) if i != fold_idx]
    train_rounds = [r for f in train_folds for r in f]
    test_rounds = [r for r in round_ids if r in test_fold for r in by_round[r]]
    
    # Train: calculate mean compression ratio for each strategy
    train_rounds_data = []
    for f in train_folds:
        for rid in f:
            train_rounds_data.extend(by_round[rid])
    
    train_summarization = mean([r['summarization'] for r in train_rounds_data if r['summarization'] > 0])
    train_structured = mean([r['structured'] for r in train_rounds_data if r['structured'] > 0])
    train_hybrid = mean([r['hybrid'] for r in train_rounds_data if r['hybrid'] > 0])
    
    # Test: predict using train means, compare with actual
    test_rounds_data = []
    for rid in test_fold:
        test_rounds_data.extend(by_round[rid])
    
    test_summarization_actual = [r['summarization'] for r in test_rounds_data if r['summarization'] > 0]
    test_structured_actual = [r['structured'] for r in test_rounds_data if r['structured'] > 0]
    test_hybrid_actual = [r['hybrid'] for r in test_rounds_data if r['hybrid'] > 0]
    
    # Calculate MAE (Mean Absolute Error)
    def mae(predictions, actuals):
        return sum(abs(p - a) for a, p in zip(actuals, predictions)) / len(actuals) if actuals else 0
    
    pred_sum = [train_summarization] * len(test_summarization_actual)
    pred_str = [train_structured] * len(test_structured_actual)
    pred_hyb = [train_hybrid] * len(test_hybrid_actual)
    
    mae_sum = mae(pred_sum, test_summarization_actual)
    mae_str = mae(pred_str, test_structured_actual)
    mae_hyb = mae(pred_hyb, test_hybrid_actual)
    
    fold_result = {
        "fold": fold_idx + 1,
        "test_rounds": len(test_rounds),
        "train_means": {
            "summarization": train_summarization,
            "structured": train_structured,
            "hybrid": train_hybrid
        },
        "test_actual_means": {
            "summarization": mean(test_summarization_actual),
            "structured": mean(test_structured_actual),
            "hybrid": mean(test_hybrid_actual)
        },
        "mae": {
            "summarization": mae_sum,
            "structured": mae_str,
            "hybrid": mae_hyb
        }
    }
    results["fold_results"].append(fold_result)
    
    print(f"\nFold {fold_idx+1} (test: {len(test_rounds)} rounds):")
    print(f"  Train means: Sum={train_summarization:.1f}, Str={train_structured:.1f}, Hyb={train_hybrid:.1f}")
    print(f"  Test actual: Sum={mean(test_summarization_actual):.1f}, Str={mean(test_structured_actual):.1f}, Hyb={mean(test_hybrid_actual):.1f}")
    print(f"  MAE: Sum={mae_sum:.2f}, Str={mae_str:.2f}, Hyb={mae_hyb:.2f}")

# Overall cross-validation
print("\n" + "-"*60)
print("OVERALL CROSS-VALIDATION RESULTS")
print("-"*60)

all_mae_sum = [r['mae']['summarization'] for r in results['fold_results']]
all_mae_str = [r['mae']['structured'] for r in results['fold_results']]
all_mae_hyb = [r['mae']['hybrid'] for r in results['fold_results']]

results['overall'] = {
    "mae_mean": {
        "summarization": mean(all_mae_sum),
        "structured": mean(all_mae_str),
        "hybrid": mean(all_mae_hyb)
    },
    "mae_std": {
        "summarization": std(all_mae_sum),
        "structured": std(all_mae_str),
        "hybrid": std(all_mae_hyb)
    }
}

for strat_name, mae_vals in [("Summarization", all_mae_sum), ("Structured", all_mae_str), ("Hybrid", all_mae_hyb)]:
    print(f"  {strat_name}: MAE={mean(mae_vals):.2f}±{std(mae_vals):.2f}")

# 10-fold cross-validation (more robust)
print("\n" + "="*80)
print("10-FOLD CROSS-VALIDATION")
print("="*80)

fold_size_10 = len(round_ids) // 10
folds_10 = []
for i in range(10):
    fold = round_ids[i*fold_size_10:(i+1)*fold_size_10]
    folds_10.append(fold)

random.shuffle(folds_10)

mae_sum_10 = []
mae_str_10 = []
mae_hyb_10 = []

for fold_idx in range(10):
    test_fold = folds_10[fold_idx]
    train_folds = [f for i, f in enumerate(folds_10) if i != fold_idx]
    
    train_rounds_data = []
    for f in train_folds:
        for rid in f:
            train_rounds_data.extend(by_round[rid])
    
    test_rounds_data = []
    for rid in test_fold:
        test_rounds_data.extend(by_round[rid])
    
    train_sum = mean([r['summarization'] for r in train_rounds_data if r['summarization'] > 0])
    train_str = mean([r['structured'] for r in train_rounds_data if r['structured'] > 0])
    train_hyb = mean([r['hybrid'] for r in train_rounds_data if r['hybrid'] > 0])
    
    test_sum_vals = [r['summarization'] for r in test_rounds_data if r['summarization'] > 0]
    test_str_vals = [r['structured'] for r in test_rounds_data if r['structured'] > 0]
    test_hyb_vals = [r['hybrid'] for r in test_rounds_data if r['hybrid'] > 0]
    
    if test_sum_vals:
        mae_sum_10.append(mean([abs(train_sum - a) for a in test_sum_vals]))
        mae_str_10.append(mean([abs(train_str - a) for a in test_str_vals]))
        mae_hyb_10.append(mean([abs(train_hyb - a) for a in test_hyb_vals]))

print(f"\n10-Fold MAE:")
print(f"  Summarization: {mean(mae_sum_10):.2f}±{std(mae_sum_10):.2f}")
print(f"  Structured: {mean(mae_str_10):.2f}±{std(mae_str_10):.2f}")
print(f"  Hybrid: {mean(mae_hyb_10):.2f}±{std(mae_hyb_10):.2f}")

# Save results
results['fold_results_10'] = {
    "mae_mean": {
        "summarization": mean(mae_sum_10),
        "structured": mean(mae_str_10),
        "hybrid": mean(mae_hyb_10)
    },
    "mae_std": {
        "summarization": std(mae_sum_10),
        "structured": std(mae_str_10),
        "hybrid": std(mae_hyb_10)
    }
}

with open(os.path.join(data_dir, "cross_validation.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"\n\nResults saved: cross_validation.json ({os.path.getsize(os.path.join(data_dir, 'cross_validation.json'))} bytes)")
