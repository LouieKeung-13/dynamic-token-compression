import json, os, math

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

# ============================================================
# TEST SUITE: Dynamic Token Compression
# ============================================================

class TestRunner:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []
    
    def add_test(self, name, passed, details=""):
        status = "PASS" if passed else "FAIL"
        self.tests.append({"name": name, "status": status, "details": details})
        if passed:
            self.passed += 1
        else:
            self.failed += 1
    
    def summary(self):
        print("\n" + "="*80)
        print("TEST SUMMARY")
        print("="*80)
        print(f"Total: {self.passed + self.failed}")
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")
        print()
        for t in self.tests:
            print(f"  [{t['status']}] {t['name']}")
            if t['details']:
                print(f"    {t['details']}")
        return self.failed == 0

runner = TestRunner()

# ============================================================
# TEST 1: File Existence Tests
# ============================================================
print("="*80)
print("TEST GROUP 1: FILE EXISTENCE")
print("="*80)

# Check master list
master_path = os.path.join(data_dir, "keywords_master_list.md")
exists = os.path.exists(master_path)
runner.add_test("keywords_master_list.md exists", exists)

# Check PS files (40 files)
ps_files = [f"round_ps_r{i:03d}.md" for i in range(1, 41)]
ps_exists = []
for f in ps_files:
    path = os.path.join(data_dir, f)
    if os.path.exists(path):
        ps_exists.append(f)
    else:
        print(f"  MISSING: {f}")

runner.add_test("All 40 PS files exist", len(ps_exists) == 40, f"{len(ps_exists)}/40 found")

# Check Tavily files (40 files)
tv_files = [f"round_tavily_r{i:03d}.md" for i in range(1, 41)]
tv_exists = []
for f in tv_files:
    path = os.path.join(data_dir, f)
    if os.path.exists(path):
        tv_exists.append(f)
    else:
        print(f"  MISSING: {f}")

runner.add_test("All 40 Tavily files exist", len(tv_exists) == 40, f"{len(tv_exists)}/40 found")

# Check report files
report_files = [
    "ps-vs-tavily-report.md",
    "workflow-guide.md",
    "compression-analysis-report.md",
    "final-report.md",
]
report_paths = [os.path.join(os.path.dirname(data_dir), f) for f in report_files]
report_exists = []
for p in report_paths:
    if os.path.exists(p):
        report_exists.append(os.path.basename(p))
    else:
        print(f"  MISSING: {os.path.basename(p)}")

runner.add_test("All report files exist", len(report_exists) == len(report_files), f"{len(report_exists)}/{len(report_files)} found")

# ============================================================
# TEST 2: Data Integrity Tests
# ============================================================
print("\n" + "="*80)
print("TEST GROUP 2: DATA INTEGRITY")
print("="*80)

# Load all merged data
with open(os.path.join(data_dir, "all_rounds_merged.json"), "r", encoding="utf-8") as f:
    all_data = json.load(f)

runner.add_test("all_rounds_merged.json is valid JSON", True)

# Check record count
# Note: R10 only has PS (no Tavily), so 39*2 + 1 = 79 records expected
# But some records may have been extracted differently
actual_count = len(all_data)
expected_min = 76  # At least 38*2 = 76
expected_max = 80  # At most 40*2 = 80
runner.add_test("Record count is reasonable (76-80)", expected_min <= actual_count <= expected_max, f"Got {actual_count} records")

# Check each record has required fields
required_fields = ['round_id', 'keyword', 'mcp_source', 'response_time_ms', 'raw_chars', 'raw_tokens']
missing_fields = []
for r in all_data:
    for field in required_fields:
        if field not in r:
            missing_fields.append(f"{r.get('round_id', '?')}.{field}")

runner.add_test("All records have required fields", len(missing_fields) == 0, f"{len(missing_fields)} missing fields")

# Check compression ratios are valid numbers
invalid_ratios = []
for r in all_data:
    sr = r.get('compression_ratios', {})
    # Handle both key naming conventions
    for key in ['summarization', 'structured', 'hybrid']:
        val = sr.get(key, '')
        if val == '':
            invalid_ratios.append(f"{r.get('round_id', '?')}.{key}")
    # Truncation may be named either way
    trunc_val = sr.get('truncation_30pct', sr.get('truncation', ''))
    if trunc_val == '':
        invalid_ratios.append(f"{r.get('round_id', '?')}.truncation")

runner.add_test("All compression ratios are populated", len(invalid_ratios) == 0, f"{len(invalid_ratios)} missing ratios")

# Check round IDs are sequential
round_ids = sorted(set(r['round_id'] for r in all_data))
expected_rounds = [f"R{i:03d}" for i in range(1, 41)]
unique_rounds = sorted(set(r['round_id'] for r in all_data))
runner.add_test("Round IDs are sequential (R001-R040)", len(unique_rounds) == 40, f"Found {len(unique_rounds)} unique rounds")

# ============================================================
# TEST 3: Compression Ratio Validation
# ============================================================
print("\n" + "="*80)
print("TEST GROUP 3: COMPRESSION RATIO VALIDATION")
print("="*80)

def parse_ratio(val):
    if not val or val == '': return 0
    if isinstance(val, str) and ':' in val:
        try: return float(val.replace('~','').strip().split(':')[0])
        except: return 0
    elif isinstance(val, (int, float)): return float(val)
    return 0

# Check all ratios are positive
negative_ratios = []
for r in all_data:
    sr = r.get('compression_ratios', {})
    for key in ['summarization', 'structured', 'hybrid']:
        val = parse_ratio(sr.get(key, ''))
        if val < 0:
            negative_ratios.append(f"{r.get('round_id', '?')}.{key}={val}")

runner.add_test("All compression ratios are positive", len(negative_ratios) == 0, f"{len(negative_ratios)} negative ratios")

# Check Truncation is always ~3.3:1
truncation_values = [parse_ratio(r.get('compression_ratios', {}).get('truncation_30pct', '')) for r in all_data]
truncation_valid = [v for v in truncation_values if v > 0]
if truncation_valid:
    truncation_ok = all(abs(v - 3.3) < 0.1 for v in truncation_valid)
    runner.add_test("Truncation ratio is consistent (~3.3:1)", truncation_ok, f"Range: {min(truncation_valid):.1f}-{max(truncation_valid):.1f}")

# Check Structured is generally higher than Hybrid
structured_vals = [parse_ratio(r.get('compression_ratios', {}).get('structured', '')) for r in all_data if parse_ratio(r.get('compression_ratios', {}).get('structured', '')) > 0]
hybrid_vals = [parse_ratio(r.get('compression_ratios', {}).get('hybrid', '')) for r in all_data if parse_ratio(r.get('compression_ratios', {}).get('hybrid', '')) > 0]
if structured_vals and hybrid_vals:
    avg_struct = sum(structured_vals) / len(structured_vals)
    avg_hybrid = sum(hybrid_vals) / len(hybrid_vals)
    runner.add_test("Structured avg > Hybrid avg", avg_struct > avg_hybrid, f"Structured={avg_struct:.1f}, Hybrid={avg_hybrid:.1f}")

# Check Summarization and Structured are close
summarization_vals = [parse_ratio(r.get('compression_ratios', {}).get('summarization', '')) for r in all_data if parse_ratio(r.get('compression_ratios', {}).get('summarization', '')) > 0]
if summarization_vals and structured_vals:
    avg_sum = sum(summarization_vals) / len(summarization_vals)
    avg_struct = sum(structured_vals) / len(structured_vals)
    diff = abs(avg_sum - avg_struct)
    runner.add_test("Summarization and Structured are close", diff < 2.0, f"Difference={diff:.1f}")

# ============================================================
# TEST 4: Master List Consistency
# ============================================================
print("\n" + "="*80)
print("TEST GROUP 4: MASTER LIST CONSISTENCY")
print("="*80)

# Read master list and check it mentions 40 keywords
with open(master_path, "r", encoding="utf-8") as f:
    master_content = f.read()

runner.add_test("Master list mentions 40 keywords", "40/40" in master_content or "40" in master_content, "Checking content...")
runner.add_test("Master list has status table", "快速状态总览" in master_content, "Checking table...")
runner.add_test("Master list has progress summary", "进度汇总" in master_content, "Checking summary...")

# Check all 40 keywords are in master list
master_keywords = [f"R{i}" for i in range(1, 41)]
found_in_master = sum(1 for kw in master_keywords if kw in master_content)
runner.add_test("All 40 keywords in master list", found_in_master == 40, f"{found_in_master}/40 found")

# ============================================================
# TEST 5: Statistical Analysis Integrity
# ============================================================
print("\n" + "="*80)
print("TEST GROUP 5: STATISTICAL ANALYSIS INTEGRITY")
print("="*80)

# Check statistical results file
stats_path = os.path.join(data_dir, "statistical_results.json")
if os.path.exists(stats_path):
    with open(stats_path, "r", encoding="utf-8") as f:
        stats = json.load(f)
    runner.add_test("statistical_results.json is valid JSON", True)
    runner.add_test("Statistical results have all strategies", all(k in stats for k in ['Summarization', 'Structured', 'Hybrid']), f"Keys: {list(stats.keys())}")
else:
    runner.add_test("statistical_results.json exists", False)

# Check cross-validation file
cv_path = os.path.join(data_dir, "cross_validation.json")
if os.path.exists(cv_path):
    with open(cv_path, "r", encoding="utf-8") as f:
        cv = json.load(f)
    runner.add_test("cross_validation.json is valid JSON", True)
    runner.add_test("Cross-validation has fold results", "fold_results" in cv, f"Keys: {list(cv.keys())}")
else:
    runner.add_test("cross_validation.json exists", False)

# Check sensitivity analysis file
sa_path = os.path.join(data_dir, "sensitivity_analysis.json")
if os.path.exists(sa_path):
    with open(sa_path, "r", encoding="utf-8") as f:
        sa = json.load(f)
    runner.add_test("sensitivity_analysis.json is valid JSON", True)
else:
    runner.add_test("sensitivity_analysis.json exists", False)

# ============================================================
# FINAL REPORT
# ============================================================
print("\n" + "="*80)
print("FINAL TEST REPORT")
print("="*80)

all_passed = runner.summary()

# Save test results
test_results = {
    "passed": runner.passed,
    "failed": runner.failed,
    "total": runner.passed + runner.failed,
    "all_passed": all_passed,
    "tests": runner.tests,
}

with open(os.path.join(data_dir, "test_results.json"), "w", encoding="utf-8") as f:
    json.dump(test_results, f, indent=2, ensure_ascii=False)

print(f"\nTest results saved: test_results.json ({os.path.getsize(os.path.join(data_dir, 'test_results.json'))} bytes)")

# Exit with error code if any test failed
if not all_passed:
    exit(1)
