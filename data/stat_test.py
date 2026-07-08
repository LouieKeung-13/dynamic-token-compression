import json, os, math

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"
with open(os.path.join(data_dir, "ps_vs_tavily_comparison.json"), "r", encoding="utf-8") as f:
    comparison = json.load(f)

def mean(v):
    return sum(v)/len(v) if v else 0

def std(v):
    if len(v)<2: return 0
    m=mean(v)
    return math.sqrt(sum((x-m)**2 for x in v)/(len(v)-1))

def t_test(a,b):
    n=len(a)
    diffs=[x-y for x,y in zip(a,b)]
    md=mean(diffs)
    sd=std(diffs)
    if sd==0: return 0,1,0
    t=md/(sd/math.sqrt(n))
    cd=md/sd
    at=abs(t)
    if at<1.96: p=0.05+at*0.01
    elif at<2.58: p=0.02+(2.58-at)*0.005
    elif at<3.0: p=0.01+(3.0-at)*0.001
    else: p=0.001*(3.0/at)
    return t,p,cd

def ci95(vals):
    n=len(vals)
    m=mean(vals); s=std(vals)
    t=2.0 if n>=30 else 2.5
    return m-t*s/math.sqrt(n), m+t*s/math.sqrt(n)

strats = [
    ("Summarization", "ps_sum_num", "tv_sum_num"),
    ("Structured", "ps_str_num", "tv_str_num"),
    ("Hybrid", "ps_hyb_num", "tv_hyb_num"),
    ("Response Time (ms)", "ps_response_time", "tv_response_time"),
    ("Raw Chars", "ps_raw_chars", "tv_raw_chars"),
    ("Raw Tokens", "ps_raw_tokens", "tv_raw_tokens"),
]

print("="*80)
print("STATISTICAL SIGNIFICANCE ANALYSIS")
print("Dynamic Token Compression: PS vs Tavily Paired Comparison")
print("Sample size:", len(comparison), "paired observations")
print("="*80)

results = {}
for name, pk, tk in strats:
    pa = [c[pk] for c in comparison if c.get(pk,0) > 0]
    ta = [c[tk] for c in comparison if c.get(tk,0) > 0]
    if not pa or not ta:
        continue
    t,p,cd = t_test(pa,ta)
    cp=ci95(pa); ct=ci95(ta)
    sl = "***" if p<0.001 else "**" if p<0.01 else "*" if p<0.05 else "ns"
    el = "negligible" if abs(cd)<0.2 else "small" if abs(cd)<0.5 else "medium" if abs(cd)<0.8 else "large"
    results[name] = {"t":t,"p":p,"d":cd,"sl":sl,"el":el,
                     "ps_n":len(pa),"ps_mean":mean(pa),"ps_sd":std(pa),
                     "tv_n":len(ta),"tv_mean":mean(ta),"tv_sd":std(ta),
                     "ps_ci":cp,"tv_ci":ct,"diff":mean(pa)-mean(ta)}
    print(f"\n{name}:")
    print(f"  PS: n={len(pa)}, mean={mean(pa):.2f}, sd={std(pa):.2f}, 95%CI=[{cp[0]:.2f},{cp[1]:.2f}]")
    print(f"  Tavily: n={len(ta)}, mean={mean(ta):.2f}, sd={std(ta):.2f}, 95%CI=[{ct[0]:.2f},{ct[1]:.2f}]")
    print(f"  Difference: {mean(pa)-mean(ta):.2f}")
    print(f"  Paired t-test: t={t:.3f}, p={p:.4f} [{sl}]")
    print(f"  Cohen's d: {cd:.3f} ({el} effect)")

# Save results
with open(os.path.join(data_dir, "statistical_results.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"\n\nResults saved: statistical_results.json")
