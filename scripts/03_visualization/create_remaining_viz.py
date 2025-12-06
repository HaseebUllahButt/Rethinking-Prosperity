import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

print("Creating complete set of clean visualizations...")

# Load data
df = pd.read_csv('PCA/output/global_classification_refined.csv')
strain_data = pd.read_csv('PCA/output/developmental_strain.csv')

# Merge fertility data
df = df.merge(strain_data[['ISO3', 'Fertility_Rate', 'Work_Hours_Annual']], on='ISO3', how='left', suffixes=('', '_new'))
if 'Fertility_Rate_new' in df.columns:
    df['Fertility_Rate'] = df['Fertility_Rate_new'].fillna(df.get('Fertility_Rate', np.nan))
    df.drop('Fertility_Rate_new', axis=1, inplace=True)

# Simplify names
df['Group_Short'] = df['Group'].replace({
    'High Cost Cap (Low Inst, Low Soc)': 'High Cost Capitalism',
    'Traditional (Low Inst, High Soc)': 'Traditional',
    'Developmental Strain (Compressed Modernization)': 'Developmental Strain',
    'Nordic Paradox (Gradual Development)': 'Nordic Paradox',
    'Ideal (High Inst, High Soc)': 'Ideal'
})

colors = {
    'High Cost Capitalism': '#e74c3c',
    'Traditional': '#f39c12', 
    'Developmental Strain': '#9b59b6',
    'Nordic Paradox': '#3498db',
    'Ideal': '#2ecc71'
}

# === PLOT 2: Fertility Comparison ===
print("\nCreating fertility comparison...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Get countries with fertility data
strain_countries = df[(df['Group_Short'] == 'Developmental Strain') & 
                      df['Fertility_Rate'].notna()].sort_values('Fertility_Rate').head(15)
nordic_countries = df[(df['Group_Short'] == 'Nordic Paradox') & 
                     df['Fertility_Rate'].notna()].sort_values('Fertility_Rate').head(15)

if len(strain_countries) > 0:
    y_pos = np.arange(len(strain_countries))
    ax1.barh(y_pos, strain_countries['Fertility_Rate'], 
            color=colors['Developmental Strain'], alpha=0.8)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(strain_countries['ISO3'], fontsize=10)
    ax1.axvline(x=1.4, color='red', linestyle='--', linewidth=2, label='Crisis Threshold (1.4)')
    ax1.set_xlabel('Fertility Rate (births per woman)', fontsize=12, fontweight='bold')
    ax1.set_title('Developmental Strain Countries\n(Fertility Collapse)', fontsize=13, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3, axis='x')
    ax1.set_xlim(0, 3)

if len(nordic_countries) > 0:
    y_pos = np.arange(len(nordic_countries))
    ax2.barh(y_pos, nordic_countries['Fertility_Rate'], 
            color=colors['Nordic Paradox'], alpha=0.8)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(nordic_countries['ISO3'], fontsize=10)
    ax2.axvline(x=1.4, color='red', linestyle='--', linewidth=2, label='Crisis Threshold (1.4)')
    ax2.set_xlabel('Fertility Rate (births per woman)', fontsize=12, fontweight='bold')
    ax2.set_title('Nordic Paradox Countries\n(Sustainable Fertility)', fontsize=13, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3, axis='x')
    ax2.set_xlim(0, 3)

plt.tight_layout()
plt.savefig('PCA/output/fertility_comparison.png', dpi=300, bbox_inches='tight')
print("✅ Saved: fertility_comparison.png")
plt.close()

# === PLOT 3: Category Distribution ===
print("\nCreating category distribution...")
fig, ax = plt.subplots(figsize=(12, 7))

category_counts = df['Group_Short'].value_counts()
colors_list = [colors[cat] for cat in category_counts.index]

bars = ax.barh(category_counts.index, category_counts.values, color=colors_list, 
              alpha=0.8, edgecolor='white', linewidth=2)

# Add count labels
for i, (cat, count) in enumerate(category_counts.items()):
    ax.text(count + 1, i, f'{count} countries', fontsize=12, va='center', fontweight='bold')

ax.set_xlabel('Number of Countries', fontsize=14, fontweight='bold')
ax.set_title('Distribution of Countries Across 5 Welfare Categories', fontsize=16, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig('PCA/output/category_distribution.png', dpi=300, bbox_inches='tight')
print("✅ Saved: category_distribution.png")
plt.close()

print("\n" + "="*70)
print("✅ ALL VISUALIZATIONS COMPLETE")
print("="*70)
print("\nFiles created in PCA/output/:")
print("1. clean_classification_map.png - Main quadrant plot")
print("2. fertility_comparison.png - Strain vs Nordic fertility")  
print("3. category_distribution.png - Bar chart of category sizes")
