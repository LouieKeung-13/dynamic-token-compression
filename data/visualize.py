import json, os, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

data_dir = r"C:\Users\73991\.openclaw\workspace\reports\dynamic-token-compression\data"

# Load comparison data
with open(os.path.join(data_dir, "ps_vs_tavily_comparison.json"), "r", encoding="utf-8") as f:
    comparison = json.load(f)

# Load statistical results
with open(os.path.join(data_dir, "statistical_results.json"), "r", encoding="utf-8") as f:
    stats = json.load(f)

def std(v):
    if len(v)<2: return 0
    m=sum(v)/len(v)
    return math.sqrt(sum((x-m)**2 for x in v)/(len(v)-1))

def parse_ratio(val):
    if not val or val == '': return 0
    if isinstance(val, str) and ':' in val:
        try: return float(val.replace('~','').strip().split(':')[0])
        except: return 0
    elif isinstance(val, (int, float)): return float(val)
    return 0

# Extract data for visualization
strategies = ['Summarization', 'Structured', 'Hybrid']
strategy_keys = {'Summarization': ('ps_sum_num', 'tv_sum_num'), 'Structured': ('ps_str_num', 'tv_str_num'), 'Hybrid': ('ps_hyb_num', 'tv_hyb_num')}

# Prepare data
ps_data = {s: [] for s in strategies}
tv_data = {s: [] for s in strategies}

for c in comparison:
    for s in strategies:
        pk, tk = strategy_keys[s]
        ps_val = c.get(pk, 0)
        tv_val = c.get(tk, 0)
        if ps_val > 0: ps_data[s].append(ps_val)
        if tv_val > 0: tv_data[s].append(tv_val)

# Set font for Chinese/emoji
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Dynamic Token Compression: PS vs Tavily Statistical Analysis', fontsize=16, fontweight='bold', y=0.98)

# 1. Box plot - Compression ratios by strategy
ax1 = axes[0, 0]
box_data = []
box_labels = []
box_colors = []
for s in strategies:
    combined = ps_data[s] + tv_data[s]
    box_data.append(combined)
    box_labels.append(f'{s}\n(PS+Tavily)')
    box_colors.append(['#4472C4', '#ED7D31'])

# Separate PS and TV for clearer comparison
ax1_box_ps = []
ax1_box_tv = []
ax1_labels_ps = []
ax1_labels_tv = []
for s in strategies:
    ax1_box_ps.append(ps_data[s])
    ax1_box_tv.append(tv_data[s])
    ax1_labels_ps.append(s)
    ax1_labels_tv.append(s)

pos_ps = [i + 0.15 for i in range(len(strategies))]
pos_tv = [i + 0.45 for i in range(len(strategies))]

bp_ps = ax1.boxplot(ax1_box_ps, positions=pos_ps, widths=0.25, patch_artist=True,
                     boxprops=dict(edgecolor='#4472C4', linewidth=1.5),
                     medianprops=dict(color='#4472C4', linewidth=2),
                     whiskerprops=dict(color='#4472C4', linewidth=1.5),
                     capprops=dict(color='#4472C4', linewidth=1.5))
for patch in bp_ps['boxes']:
    patch.set_facecolor('#4472C4')
    patch.set_alpha(0.7)

bp_tv = ax1.boxplot(ax1_box_tv, positions=pos_tv, widths=0.25, patch_artist=True,
                     boxprops=dict(edgecolor='#ED7D31', linewidth=1.5),
                     medianprops=dict(color='#ED7D31', linewidth=2),
                     whiskerprops=dict(color='#ED7D31', linewidth=1.5),
                     capprops=dict(color='#ED7D31', linewidth=1.5))
for patch in bp_tv['boxes']:
    patch.set_facecolor('#ED7D31')
    patch.set_alpha(0.7)

# Add legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor='#4472C4', alpha=0.7, label='PS (Parallel Search)'),
                   Patch(facecolor='#ED7D31', alpha=0.7, label='Tavily')]
ax1.legend(handles=legend_elements, loc='upper right')

ax1.set_xticks([0.3, 1.3, 2.3])
ax1.set_xticklabels(strategies)
ax1.set_ylabel('Compression Ratio (:1)')
ax1.set_title('A: Compression Ratio Distribution by Strategy', fontweight='bold')
ax1.grid(axis='y', alpha=0.3)

# 2. Scatter plot - PS vs Tavily for each keyword (per strategy)
ax2 = axes[0, 1]
all_ps = []; all_tv = []
for s in strategies:
    all_ps.extend(ps_data[s])
    all_tv.extend(tv_data[s])

# Use first strategy data for scatter to keep it clean
ax2.scatter(ps_data['Summarization'], tv_data['Summarization'], alpha=0.6, s=40, c='#4472C4', label='Summarization')
ax2.scatter(ps_data['Structured'], tv_data['Structured'], alpha=0.6, s=40, c='#ED7D31', label='Structured')
ax2.scatter(ps_data['Hybrid'], tv_data['Hybrid'], alpha=0.6, s=40, c='#70AD47', label='Hybrid')

# Add diagonal line (y=x)
min_val = min(min(all_ps), min(all_tv))
max_val = max(max(all_ps), max(all_tv))
ax2.plot([min_val, max_val], [min_val, max_val], 'k--', alpha=0.3, linewidth=1, label='y=x')

ax2.set_xlabel('PS Compression Ratio')
ax2.set_ylabel('Tavily Compression Ratio')
ax2.set_title('B: PS vs Tavily Compression Ratio Comparison', fontweight='bold')
ax2.legend(loc='lower right', fontsize=8)
ax2.grid(alpha=0.3)

# 3. Response time distribution
ax3 = axes[1, 0]
ps_times = [c['ps_response_time'] for c in comparison if c['ps_response_time'] > 0]
tv_times = [c['tv_response_time'] for c in comparison if c['tv_response_time'] > 0]

ax3.bar(['PS', 'Tavily'], [sum(ps_times)/len(ps_times), sum(tv_times)/len(tv_times)], 
        yerr=[[std(ps_times) if ps_times else 0], [std(tv_times) if tv_times else 0]],
        capsize=5, color=['#4472C4', '#ED7D31'], alpha=0.7, edgecolor='black', linewidth=1)
ax3.set_ylabel('Response Time (ms)')
ax3.set_title('C: Average Response Time', fontweight='bold')
ax3.grid(axis='y', alpha=0.3)
ax3.set_ylim(0, max(max(ps_times), max(tv_times))*1.1)

# Add mean values on bars
for i, v in enumerate([sum(ps_times)/len(ps_times), sum(tv_times)/len(tv_times)]):
    ax3.text(i, v + 100, f'{v:.0f}ms', ha='center', fontweight='bold')

# 4. Raw data size comparison
ax4 = axes[1, 1]
ps_chars = [c['ps_raw_chars'] for c in comparison if c['ps_raw_chars'] > 0]
tv_chars = [c['tv_raw_chars'] for c in comparison if c['tv_raw_chars'] > 0]

ax4.bar(['PS', 'Tavily'], [sum(ps_chars)/len(ps_chars), sum(tv_chars)/len(tv_chars)],
        yerr=[[std(ps_chars) if ps_chars else 0], [std(tv_chars) if tv_chars else 0]],
        capsize=5, color=['#4472C4', '#ED7D31'], alpha=0.7, edgecolor='black', linewidth=1)
ax4.set_ylabel('Raw Data Size (characters)')
ax4.set_title('D: Average Raw Data Size', fontweight='bold')
ax4.grid(axis='y', alpha=0.3)
ax4.set_ylim(0, max(max(ps_chars), max(tv_chars))*1.1)

for i, v in enumerate([sum(ps_chars)/len(ps_chars), sum(tv_chars)/len(tv_chars)]):
    ax4.text(i, v + 500, f'{v:.0f} chars', ha='center', fontweight='bold')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(os.path.join(data_dir, "visualizations.png"), dpi=150, bbox_inches='tight')
print(f"Visualization saved: visualizations.png ({os.path.getsize(os.path.join(data_dir, 'visualizations.png'))} bytes)")

# Also save raw data for reference
with open(os.path.join(data_dir, "visualization_data.json"), "w", encoding="utf-8") as f:
    json.dump({
        "strategies": strategies,
        "ps_data": {s: ps_data[s] for s in strategies},
        "tv_data": {s: tv_data[s] for s in strategies},
        "ps_times": ps_times,
        "tv_times": tv_times,
        "ps_chars": ps_chars,
        "tv_chars": tv_chars,
        "sample_size": len(comparison)
    }, f, indent=2, ensure_ascii=False)

print(f"Raw data saved: visualization_data.json")
