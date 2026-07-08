import json, os, re, sys

# Fix encoding
sys.stdout.reconfigure(encoding='utf-8')

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

print("="*80)
print("DATA VERIFICATION: Round File Spot Checks")
print("="*80)

# Load merged data
with open(os.path.join(data_dir, "all_rounds_merged.json"), "r", encoding="utf-8") as f:
    all_data = json.load(f)

# Build lookup by round_id + source
lookup = {}
for r in all_data:
    key = f"{r['round_id']}_{r['mcp_source']}"
    lookup[key] = r

# Pick 10 random files to verify
# Mix of PS and Tavily, early and late rounds
test_cases = [
    ("R001", "PS"),      # Early round, PS
    ("R001", "Tavily"),  # Early round, Tavily
    ("R010", "PS"),      # Mid round, PS
    ("R010", "Tavily"),  # Mid round, Tavily
    ("R020", "PS"),      # Mid round, PS
    ("R020", "Tavily"),  # Mid round, Tavily
    ("R030", "PS"),      # Late round, PS
    ("R030", "Tavily"),  # Late round, Tavily
    ("R039", "PS"),      # Near end, PS
    ("R039", "Tavily"),  # Near end, Tavily
]

passed = 0
failed = 0

for round_id, source in test_cases:
    key = f"{round_id}_{source}"
    if key not in lookup:
        print(f"\n❌ {key}: NOT FOUND in merged data")
        failed += 1
        continue
    
    record = lookup[key]
    
    # Read the actual round file
    if source == "PS":
        file_path = os.path.join(data_dir, f"round_ps_{round_id.lower()}.md")
    else:
        file_path = os.path.join(data_dir, f"round_tavily_{round_id.lower()}.md")
    
    if not os.path.exists(file_path):
        print(f"\n❌ {key}: FILE NOT FOUND ({file_path})")
        failed += 1
        continue
    
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Verify 1: Round ID matches
    file_has_id = round_id.replace("R", "R") in content
    if not file_has_id:
        print(f"\n❌ {key}: Round ID not found in file")
        failed += 1
        continue
    
    # Verify 2: Keyword matches
    file_keyword_match = record['keyword'] in content
    if not file_keyword_match:
        print(f"\n❌ {key}: Keyword mismatch")
        print(f"   Expected: {record['keyword'][:60]}...")
        failed += 1
        continue
    
    # Verify 3: MCP Source matches
    if source == "PS":
        file_source_match = "Parallel Search" in content
    else:
        file_source_match = "Tavily" in content
    if not file_source_match:
        print(f"\n❌ {key}: Source mismatch")
        failed += 1
        continue
    
    # Verify 4: Compression ratio section exists
    has_compression = "Compression Comparison" in content or "Compression" in content
    if not has_compression:
        print(f"\n❌ {key}: Missing compression section")
        failed += 1
        continue
    
    # Verify 5: Response time is mentioned
    has_response_time = "Response time" in content or "response time" in content
    if not has_response_time:
        print(f"\n❌ {key}: Missing response time")
        failed += 1
        continue
    
    # Verify 6: Raw data size is mentioned
    has_raw_size = "Raw" in content or "chars" in content.lower()
    if not has_raw_size:
        print(f"\n❌ {key}: Missing raw data size")
        failed += 1
        continue
    
    # Verify 7: Key Observations section exists
    has_observations = "Key Observations" in content or "Observations" in content
    if not has_observations:
        print(f"\n❌ {key}: Missing observations")
        failed += 1
        continue
    
    print(f"\n✅ {key}: All checks passed")
    print(f"   Keyword: {record['keyword'][:60]}...")
    print(f"   File size: {os.path.getsize(file_path)} bytes")
    passed += 1

print(f"\n{'='*80}")
print(f"VERIFICATION RESULT: {passed}/{passed+failed} passed")
print(f"{'='*80}")

# Save results
with open(os.path.join(data_dir, "data_verification_results.json"), "w", encoding="utf-8") as f:
    json.dump({
        "total_tests": passed + failed,
        "passed": passed,
        "failed": failed,
        "pass_rate": f"{passed/(passed+failed)*100:.1f}%" if (passed+failed) > 0 else "0%"
    }, f, indent=2, ensure_ascii=False)

print(f"\nResults saved: data_verification_results.json")
