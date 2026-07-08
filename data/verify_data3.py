import json, os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

with open(os.path.join(data_dir, "all_rounds_merged.json"), "r", encoding="utf-8") as f:
    all_data = json.load(f)

# Check the mcp_source field
print("=== MCP Source Field Values ===")
sources = {}
for r in all_data:
    src = r.get('mcp_source', 'UNKNOWN')
    if src not in sources:
        sources[src] = []
    sources[src].append(r['round_id'])

for src, rounds in sources.items():
    print(f"\n{src}: {len(rounds)} records")
    print(f"  Rounds: {', '.join(sorted(set(rounds)))}")

# Check the keyword mapping
print("\n\n=== Keyword Mapping ===")
# Group by keyword
by_keyword = {}
for r in all_data:
    kw = r.get('keyword', 'UNKNOWN')[:40]
    if kw not in by_keyword:
        by_keyword[kw] = []
    by_keyword[kw].append({
        'round_id': r['round_id'],
        'mcp_source': r['mcp_source'],
    })

# Show keywords that appear more than once
for kw, records in by_keyword.items():
    if len(records) > 1:
        print(f"\nKeyword: {kw}...")
        for rec in records:
            print(f"  {rec['round_id']} ({rec['mcp_source']})")
