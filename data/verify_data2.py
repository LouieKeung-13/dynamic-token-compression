import json, os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

with open(os.path.join(data_dir, "all_rounds_merged.json"), "r", encoding="utf-8") as f:
    all_data = json.load(f)

# Check what round IDs and sources exist
sources_by_round = {}
for r in all_data:
    rid = r['round_id']
    src = r['mcp_source']
    if rid not in sources_by_round:
        sources_by_round[rid] = []
    sources_by_round[rid].append(src)

print("Round ID | PS | Tavily | Total")
print("-" * 50)
for rid in sorted(sources_by_round.keys()):
    ps = "YES" if "PS" in sources_by_round[rid] else "NO"
    tv = "YES" if "Tavily" in sources_by_round[rid] else "NO"
    print(f"  {rid}  | {ps:^6} | {tv:^7} | {len(sources_by_round[rid])}")

# Check specific problematic rounds
print("\n--- Checking R001 ---")
for r in all_data:
    if r['round_id'] == 'R001':
        print(f"  {r['round_id']} {r['mcp_source']}: keyword={r['keyword'][:50]}")

print("\n--- Checking R010 ---")
for r in all_data:
    if r['round_id'] == 'R010':
        print(f"  {r['round_id']} {r['mcp_source']}: keyword={r['keyword'][:50]}")

print("\n--- Checking R030 ---")
for r in all_data:
    if r['round_id'] == 'R030':
        print(f"  {r['round_id']} {r['mcp_source']}: keyword={r['keyword'][:50]}")

print("\n--- Checking R039 ---")
for r in all_data:
    if r['round_id'] == 'R039':
        print(f"  {r['round_id']} {r['mcp_source']}: keyword={r['keyword'][:50]}")

# Count total
print(f"\nTotal records: {len(all_data)}")
print(f"Unique rounds: {len(sources_by_round)}")
print(f"Rounds with both PS and Tavily: {sum(1 for v in sources_by_round.values() if len(v) == 2)}")
print(f"Rounds with only PS: {sum(1 for v in sources_by_round.values() if v == ['PS'])}")
print(f"Rounds with only Tavily: {sum(1 for v in sources_by_round.values() if v == ['Tavily'])}")
