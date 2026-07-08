import json
import os

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

files = [
    os.path.join(data_dir, "extract_r01_to_r10.json"),
    os.path.join(data_dir, "extract_r11_to_r20.json"),
    os.path.join(data_dir, "extract_r21_to_r40.json"),
]

all_data = []
for f in files:
    try:
        with open(f, 'r', encoding='utf-8') as fh:
            records = json.load(fh)
            all_data.extend(records)
    except Exception as e:
        print(f"Error reading {f}: {e}")

print(f"Total records: {len(all_data)}")

# Count by source
ps_count = sum(1 for r in all_data if r.get('mcp_source') == 'PS')
tavily_count = sum(1 for r in all_data if r.get('mcp_source') == 'Tavily')
print(f"PS: {ps_count}, Tavily: {tavily_count}")

# Calculate average compression ratios by strategy
strategies = ['summarization', 'structured', 'truncation_30pct', 'hybrid']
for strat in strategies:
    ratios = []
    for r in all_data:
        cr = r.get('compression_ratios', {})
        val = cr.get(strat, '')
        if isinstance(val, str) and ':' in val:
            try:
                num = float(val.split(':')[0].strip('~'))
                ratios.append(num)
            except:
                pass
    if ratios:
        avg = sum(ratios) / len(ratios)
        print(f"{strat}: avg={avg:.1f}:1, min={min(ratios):.1f}, max={max(ratios):.1f}, n={len(ratios)}")

# Save merged data
with open(os.path.join(data_dir, "all_rounds_merged.json"), 'w', encoding='utf-8') as f:
    json.dump(all_data, f, indent=2, ensure_ascii=False)

print(f"\nMerged file written: all_rounds_merged.json ({os.path.getsize(os.path.join(data_dir, 'all_rounds_merged.json'))} bytes)")
