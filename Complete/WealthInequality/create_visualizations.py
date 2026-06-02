import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Simple, lightweight visualizations - no heavy computation
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette('Set2')

print("Creating visualizations from processed data...")

# Load pre-processed results
SCRIPT_DIR = Path(__file__).resolve().parent
results_file = SCRIPT_DIR / 'data' / 'wid_pca_analysis_results.csv'

if not results_file.exists():
    print(f"Error: Results file not found at {results_file}")
    print("Please run wealth_ineq_pca_analysis.py first")
    exit(1)

df = pd.read_csv(results_file)
print(f"Loaded {len(df)} countries")

# Convert to percentages
df['Top10_Pct'] = df['Top10_Income_Share'] * 100

# Create outputs directory
output_dir = SCRIPT_DIR / 'outputs'
output_dir.mkdir(exist_ok=True)

# VIZ 1: Group Averages - Simple Bar Chart
print("\n1. Creating group comparison chart...")
fig, ax = plt.subplots(figsize=(10, 6))

group_avg = df.groupby('Group')['Top10_Pct'].mean().sort_values(ascending=True)
colors = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#9b59b6']
group_avg.plot(kind='barh', ax=ax, color=colors[:len(group_avg)])

ax.set_xlabel('Top 10% Income Share (%)', fontsize=12)
ax.set_title('Wealth Inequality by Country Group\n(Lower = More Equal)', fontsize=14, fontweight='bold')
ax.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig(output_dir / '01_inequality_by_group.png', dpi=150, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: 01_inequality_by_group.png")

# VIZ 2: Country Ranking - Top 10 and Bottom 10
print("\n2. Creating country ranking chart...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Most unequal
top10 = df.nlargest(10, 'Top10_Pct')
ax1.barh(range(len(top10)), top10['Top10_Pct'].values, color='#e74c3c')
ax1.set_yticks(range(len(top10)))
ax1.set_yticklabels(top10['Country'].values)
ax1.set_xlabel('Top 10% Share (%)')
ax1.set_title('Most Unequal Countries', fontweight='bold')
ax1.grid(axis='x', alpha=0.3)
ax1.invert_yaxis()

# Least unequal
bottom10 = df.nsmallest(10, 'Top10_Pct')
ax2.barh(range(len(bottom10)), bottom10['Top10_Pct'].values, color='#2ecc71')
ax2.set_yticks(range(len(bottom10)))
ax2.set_yticklabels(bottom10['Country'].values)
ax2.set_xlabel('Top 10% Share (%)')
ax2.set_title('Most Equal Countries', fontweight='bold')
ax2.grid(axis='x', alpha=0.3)
ax2.invert_yaxis()

plt.tight_layout()
plt.savefig(output_dir / '02_country_ranking.png', dpi=150, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: 02_country_ranking.png")

# VIZ 3: Distribution by Group - Box Plot
print("\n3. Creating distribution chart...")
fig, ax = plt.subplots(figsize=(12, 6))

# Shortened group names for display
df['Group_Short'] = df['Group'].str.replace('(Low Inst, Low Soc)', '').str.replace('(Low Inst, High Soc)', '').str.replace('(High Inst, High Soc)', '').str.replace('(Gradual Development)', '').str.replace('(Compressed Modernization)', '').str.strip()

sns.boxplot(data=df, y='Group_Short', x='Top10_Pct', ax=ax, palette='Set2')
ax.set_xlabel('Top 10% Income Share (%)', fontsize=12)
ax.set_ylabel('Country Group', fontsize=12)
ax.set_title('Wealth Inequality Distribution by Group', fontsize=14, fontweight='bold')
ax.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig(output_dir / '03_inequality_distribution.png', dpi=150, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: 03_inequality_distribution.png")

# VIZ 4: Summary Comparison - All Countries
print("\n4. Creating comprehensive comparison...")
fig, ax = plt.subplots(figsize=(14, 10))

# Sort by inequality
df_sorted = df.sort_values('Top10_Pct', ascending=True)

# Color by group
group_colors = {
    'High Cost Cap (Low Inst, Low Soc)': '#e74c3c',
    'Traditional (Low Inst, High Soc)': '#f39c12',
    'Nordic Paradox (Gradual Development)': '#2ecc71',
    'Developmental Strain (Compressed Modernization)': '#3498db',
    'Ideal (High Inst, High Soc)': '#9b59b6'
}
colors = [group_colors.get(g, '#95a5a6') for g in df_sorted['Group']]

ax.barh(range(len(df_sorted)), df_sorted['Top10_Pct'].values, color=colors)
ax.set_yticks(range(len(df_sorted)))
ax.set_yticklabels(df_sorted['Country'].values, fontsize=8)
ax.set_xlabel('Top 10% Income Share (%)', fontsize=12)
ax.set_title('All Countries Ranked by Inequality\n(Color = Country Group)', fontsize=14, fontweight='bold')
ax.grid(axis='x', alpha=0.3)

# Add legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=color, label=group[:20]+'...') 
                  for group, color in group_colors.items()]
ax.legend(handles=legend_elements, loc='lower right', fontsize=8)

plt.tight_layout()
plt.savefig(output_dir / '04_all_countries_ranked.png', dpi=150, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: 04_all_countries_ranked.png")

print("\n" + "="*70)
print("✅ ALL VISUALIZATIONS CREATED")
print("="*70)
print(f"Location: {output_dir}")
print("\nGenerated files:")
print("  - 01_inequality_by_group.png (group averages)")
print("  - 02_country_ranking.png (top/bottom 10)")
print("  - 03_inequality_distribution.png (box plots)")
print("  - 04_all_countries_ranked.png (complete ranking)")
print("="*70)
