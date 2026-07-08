import json, os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

# Load Bonferroni results
with open(os.path.join(data_dir, "advanced_statistical_analysis.json"), "r", encoding="utf-8") as f:
    adv = json.load(f)

bonf = adv.get("bonferroni_corrections", [])
print("="*80)
print("HOLM-BONFERRONI CORRECTION")
print("="*80)

# Holm-Bonferroni: sort p-values ascending, adjust sequentially
tests = []
for b in bonf:
    tests.append({
        "comparison": b["comparison"],
        "t_stat": b["t_stat"],
        "p_raw": b["p_value"],
        "p_bonferroni": b["p_corrected"],
    })

# Sort by p-value ascending
tests_sorted = sorted(tests, key=lambda x: x["p_raw"])
m = len(tests_sorted)

print(f"\nNumber of tests: {m}")
print(f"Alpha level: 0.05\n")
print(f"{'Comparison':<35} {'p_raw':>8} {'p_Holm':>8} {'Bonf':>8} {'Holm':>8} {'Sig (Bonf)':>10} {'Sig (Holm)':>10}")
print("-"*100)

results_holm = []
for i, t in enumerate(tests_sorted):
    # Holm adjustment: p * (m - i)
    p_holm = min(t["p_raw"] * (m - i), 1.0)
    sig_bonf = "Yes" if t["p_bonferroni"] < 0.05 else "No"
    sig_holm = "Yes" if p_holm < 0.05 else "No"
    
    results_holm.append({
        "comparison": t["comparison"],
        "t_stat": t["t_stat"],
        "p_raw": t["p_raw"],
        "p_bonferroni": t["p_bonferroni"],
        "p_holm": p_holm,
        "sig_bonferroni": sig_bonf,
        "sig_holm": sig_holm,
    })
    
    print(f"{t['comparison']:<35} {t['p_raw']:>8.4f} {p_holm:>8.4f} {t['p_bonferroni']:>8.4f} {p_holm:>8.4f} {sig_bonf:>10} {sig_holm:>10}")

# Summary
bonf_sig = sum(1 for r in results_holm if r["sig_bonferroni"] == "Yes")
holm_sig = sum(1 for r in results_holm if r["sig_holm"] == "Yes")

print(f"\nSummary:")
print(f"  Bonferroni significant: {bonf_sig}/{m}")
print(f"  Holm-Bonferroni significant: {holm_sig}/{m}")
print(f"  Holm detected {holm_sig - bonf_sig} more significant results")

# Save results
with open(os.path.join(data_dir, "holm_correction.json"), "w", encoding="utf-8") as f:
    json.dump(results_holm, f, indent=2, ensure_ascii=False)

print(f"\nSaved: holm_correction.json ({os.path.getsize(os.path.join(data_dir, 'holm_correction.json'))} bytes)")
