import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

print("Creating visualizations for refined 5-category classification...")

# Load refined classifications
df = pd.read_csv('data/global_classification_refined.csv')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (16, 10)
plt.rcParams['font.size'] = 11

# Create color palette for 5 categories
colors = {
    'High Cost Cap (Low Inst, Low Soc)': '#e74c3c',  # Red
    'Traditional (Low Inst, High Soc)': '#f39c12',  # Orange
    'Developmental Strain (Compressed Modernization)': '#9b59b6',  # Purple
    'Nordic Paradox (Gradual Development)': '#3498db',  # Blue
    'Ideal (High Inst, High Soc)': '#2ecc71'  # Green
}

# --- MAIN PLOT: 2D Scatter with 5 Categories ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 9))

# Plot 1: Main classification scatter
for group, color in colors.items():
    mask = df['Group'] == group
    ax1.scatter(df.loc[mask, 'Institutional_Support_Index'], 
               df.loc[mask, 'Societal_Buffer_Index'],
               c=color, label=group, alpha=0.7, s=100, edgecolors='white', linewidth=1.5)

# Label key countries
key_countries = ['USA', 'GBR', 'CAN', 'AUS', 'JPN', 'KOR', 'SWE', 'DEU', 
                 'IND', 'CHN', 'ITA', 'ESP', 'FRA']
texts = []
for iso in key_countries:
    row = df[df['ISO3'] == iso]
    if not row.empty:
        # Use simpler annotation preventing overlap
        ax1.annotate(iso, 
                    (row['Institutional_Support_Index'].values[0], 
                     row['Societal_Buffer_Index'].values[0]),
                    fontsize=10, fontweight='bold',
                    xytext=(5, 5), textcoords='offset points',
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

# Add quadrant lines
inst_threshold = df['Institutional_Support_Index'].quantile(0.70)
soc_median = df['Societal_Buffer_Index'].median()
ax1.axvline(x=inst_threshold, color='gray', linestyle='--', alpha=0.5, linewidth=2)
ax1.axhline(y=soc_median, color='gray', linestyle='--', alpha=0.5, linewidth=2)

ax1.set_xlabel('Institutional Support Index →', fontsize=14, fontweight='bold')
ax1.set_ylabel('Societal Buffer Index →', fontsize=14, fontweight='bold')
ax1.set_title('5-Category Global Welfare Typology\n(Refined with Developmental Strain)', 
             fontsize=16, fontweight='bold', pad=20)
ax1.legend(loc='best', fontsize=10, framealpha=0.95)
ax1.grid(True, alpha=0.3)

# Plot 2: Strain Index for former Paradox countries
paradox_countries = df[df['Group'].str.contains('Paradox|Strain')].copy()

# Load strain indicators
try:
    strain_data = pd.read_csv('data/developmental_strain.csv')
    paradox_countries = paradox_countries.merge(strain_data, on='ISO3', how='left')
    
    # Recalculate strain index 
    has_fert = paradox_countries['Fertility_Rate'].notna()
    if has_fert.sum() > 1:
        fert_mean = paradox_countries.loc[has_fert, 'Fertility_Rate'].mean()
        fert_std = paradox_countries.loc[has_fert, 'Fertility_Rate'].std()
        paradox_countries.loc[has_fert, 'Strain_Index'] = -(paradox_countries.loc[has_fert, 'Fertility_Rate'] - fert_mean) / fert_std
        
        paradox_countries = paradox_countries[paradox_countries['Strain_Index'].notna()].sort_values('Strain_Index', ascending=True)
        
        # Color by new group
        colors_list = [colors[g] for g in paradox_countries['Group']]
        
        y_pos = np.arange(len(paradox_countries))
        ax2.barh(y_pos, paradox_countries['Strain_Index'], color=colors_list, alpha=0.8, edgecolors='white', linewidth=1.5)
        ax2.set_yticks(y_pos)
        ax2.set_yticklabels(paradox_countries['ISO3'], fontsize=9)
        ax2.set_xlabel('Developmental Strain Index →', fontsize=12, fontweight='bold')
        ax2.set_title('Developmental Strain Index\n(splits former "Paradox" category)', 
                     fontsize=14, fontweight='bold', pad=15)
        ax2.axvline(x=paradox_countries['Strain_Index'].median(), color='red', 
                   linestyle='--', linewidth=2, label='Median (split point)')
        ax2.legend()
        ax2.grid(True, alpha=0.3, axis='x')
        
        # Add annotation for highest
        highest = paradox_countries.iloc[-1]
        ax2.annotate(f"Highest: {highest['ISO3']}\nTFR={highest['Fertility_Rate']:.2f}", 
                    xy=(highest['Strain_Index'], len(paradox_countries)-1),
                    xytext=(highest['Strain_Index']+0.3, len(paradox_countries)-1),
                    fontsize=8, bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    else:
        ax2.text(0.5, 0.5, 'Insufficient data for strain plot', 
                ha='center', va='center', transform=ax2.transAxes, fontsize=14)
except Exception as e:
    ax2.text(0.5, 0.5, f'Could not load strain data:\n{str(e)}', 
            ha='center', va='center', transform=ax2.transAxes, fontsize=12)

plt.tight_layout()
import os
os.makedirs('outputs/supplementary', exist_ok=True)
plt.savefig('outputs/supplementary/refined_classification_5cat.png', dpi=300, bbox_inches='tight')
print("✅ Saved: outputs/supplementary/refined_classification_5cat.png")

# --- SUPPLEMENTARY: Fertility vs Work Hours scatter ---
fig2, ax = plt.subplots(figsize=(12, 8))

# Only plot countries with both data
has_both = df['Fertility_Rate'].notna() & df['Work_Hours_Annual'].notna()
plot_df = df[has_both].copy()

for group, color in colors.items():
    mask = plot_df['Group'] == group
    ax.scatter(plot_df.loc[mask, 'Fertility_Rate'],
              plot_df.loc[mask, 'Work_Hours_Annual'],
              c=color, label=group, alpha=0.7, s=120, edgecolors='white', linewidth=1.5)

# Label key countries
for iso in ['JPN', 'KOR', 'SWE', 'DEU', 'USA', 'ITA', 'ESP', 'GBR']:
    row = plot_df[plot_df['ISO3'] == iso]
    if not row.empty:
        ax.annotate(iso,
                   (row['Fertility_Rate'].values[0], row['Work_Hours_Annual'].values[0]),
                   fontsize=10, fontweight='bold',
                   bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

# Add reference lines
ax.axvline(x=1.4, color='red', linestyle='--', alpha=0.5, linewidth=2, label='Fertility Crisis Threshold (1.4)')
ax.axhline(y=1600, color='orange', linestyle='--', alpha=0.5, linewidth=2, label='High Work Hours (1,600)')

ax.set_xlabel('Fertility Rate (births per woman) →', fontsize=13, fontweight='bold')
ax.set_ylabel('Average Annual Work Hours →', fontsize=13, fontweight='bold')
ax.set_title('Developmental Strain: Fertility Collapse + Overwork Culture\n(Korea/Japan vs Nordic countries)', 
            fontsize=15, fontweight='bold', pad=20)
ax.legend(loc='best', fontsize=9, framealpha=0.95)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('PCA/output/fertility_vs_workhours.png', dpi=300, bbox_inches='tight')
print("✅ Saved: PCA/output/fertility_vs_workhours.png")

# --- SUMMARY TABLE for presentation ---
print("\n" + "="*80)
print("CATEGORY SUMMARY FOR PRESENTATION:")
print("="*80)

summary = df.groupby('Group').agg({
    'ISO3': 'count',
    'Institutional_Support_Index': 'mean',
    'Societal_Buffer_Index': 'mean',
    'Fertility_Rate': 'mean',
    'Suicide_Rate': 'mean'
}).round(2)

summary.columns = ['N Countries', 'Avg Inst Index', 'Avg Soc Index', 'Avg Fertility', 'Avg Suicide']
print(summary.to_string())

print("\n✅ All visualizations saved to PCA/output/")
