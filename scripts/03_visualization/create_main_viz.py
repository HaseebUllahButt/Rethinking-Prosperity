import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import sys
import os

# Add parent directory to path for imports if needed
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("Creating clean 4-category visualization...")

# Load data (use old paths for now - will update later)
df = pd.read_csv('../../data/processed/global_classification.csv')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 11

# 4 CATEGORIES ONLY - NO STRAIN SPLIT
colors = {
    'High Cost Cap (Low Inst, Low Soc)': '#e74c3c',
    'Traditional (Low Inst, High Soc)': '#f39c12', 
    'Paradox (High Inst, Low Soc)': '#3498db',
    'Ideal (High Inst, High Soc)': '#2ecc71'
}

# Main plot
fig, ax = plt.subplots(figsize=(14, 10))

# Plot all countries assmall dots
for group, color in colors.items():
    mask = df['Group'] == group
    ax.scatter(df.loc[mask, 'Institutional_Support_Index'], 
              df.loc[mask, 'Societal_Buffer_Index'],
              c=color, s=50, alpha=0.4, edgecolors='none', label=group)

# Highlight key countries - ALL critical to analysis
key_countries = {
    # East Asian compressed modernization
    'JPN': 'Japan',
    'KOR': 'South Korea',
    'CHN': 'China',
    
    # Mediterranean/Eastern Europe
    'ITA': 'Italy',
    'ESP': 'Spain',
    'POL': 'Poland',
    'GRC': 'Greece',
    
    # Nordic countries (ALL)
    'SWE': 'Sweden',
    'NOR': 'Norway',
    'DNK': 'Denmark',
    'FIN': 'Finland',
    'ISL': 'Iceland',
    
    # Western Europe
    'DEU': 'Germany',
    'FRA': 'France',
    'GBR': 'UK',
    'NLD': 'Netherlands',
    'BEL': 'Belgium',
    'CHE': 'Switzerland',
    
    # Anglosphere
    'USA': 'USA',
    'CAN': 'Canada',
    'AUS': 'Australia',
    'NZL': 'New Zealand',
    
    # Traditional/South Asia
    'IND': 'India',
    'PAK': 'Pakistan',
    'BGD': 'Bangladesh',
    
    # Other important
    'BRA': 'Brazil',
    'RUS': 'Russia',
    'TUR': 'Turkey',
    'MEX': 'Mexico'
}

for iso in key_countries.keys():
    row = df[df['ISO3'] == iso]
    if not row.empty:
        group = row['Group'].values[0]
        x = row['Institutional_Support_Index'].values[0]
        y = row['Societal_Buffer_Index'].values[0]
        
        # Larger marker
        ax.scatter(x, y, c=colors[group], s=300, alpha=1, 
                  edgecolors='white', linewidth=3, zorder=100)
        
        # BLACK text for visibility
        ax.annotate(iso, (x, y), fontsize=11, fontweight='bold',
                   ha='center', va='center', color='black', zorder=101)

# Quadrant lines
inst_threshold = df['Institutional_Support_Index'].quantile(0.70)
soc_median = df['Societal_Buffer_Index'].median()
ax.axvline(x=inst_threshold, color='black', linestyle='--', alpha=0.6, linewidth=2)
ax.axhline(y=soc_median, color='black', linestyle='--', alpha=0.6, linewidth=2)

# Labels
ax.set_xlabel('Institutional Support Index →', fontsize=15, fontweight='bold')
ax.set_ylabel('Societal Buffer Index →', fontsize=15, fontweight='bold')
ax.set_title('Global Welfare State Typology\n4-Category Classification', 
            fontsize=17, fontweight='bold', pad=20)

ax.legend(loc='lower left', fontsize=11, framealpha=0.95)
ax.grid(True, alpha=0.2)

plt.tight_layout()
plt.savefig('../../outputs/visualizations/country_grouping.png', dpi=300, bbox_inches='tight')
print("✅ Saved: outputs/visualizations/country_grouping.png")

# Save classification CSVs
df[['ISO3', 'Group', 'Institutional_Support_Index', 'Societal_Buffer_Index']].to_csv(
    '../../outputs/classifications/global_classification.csv', index=False)
df[['ISO3', 'Group']].to_csv(
    '../../outputs/classifications/country_classification.csv', index=False)

print("✅ Saved: outputs/classifications/global_classification.csv")
print("✅ Saved: outputs/classifications/country_classification.csv")
print("\n✅ Visualization complete! 4-category classification only.")
