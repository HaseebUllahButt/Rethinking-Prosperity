from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
PCA_DIR = SCRIPT_DIR.parent
DATA_DIR = PCA_DIR / 'data'
OUTPUT_DIR = PCA_DIR / 'outputs'
CLASSIFICATIONS_DIR = OUTPUT_DIR / 'classifications'
VISUALIZATIONS_DIR = OUTPUT_DIR / 'visualizations'
SUPPLEMENTARY_DIR = OUTPUT_DIR / 'supplementary'

for directory in (OUTPUT_DIR, CLASSIFICATIONS_DIR, VISUALIZATIONS_DIR, SUPPLEMENTARY_DIR):
    directory.mkdir(parents=True, exist_ok=True)

CLASSIFICATION_PATH = CLASSIFICATIONS_DIR / 'global_classification_refined.csv'
STRAIN_PATH = DATA_DIR / 'developmental_strain.csv'
CLEAN_MAP_PATH = VISUALIZATIONS_DIR / 'clean_classification_map.png'
FERTILITY_COMPARISON_PATH = SUPPLEMENTARY_DIR / 'fertility_comparison.png'
CATEGORY_DISTRIBUTION_PATH = VISUALIZATIONS_DIR / 'category_distribution.png'


def _assert_file(path: Path, label: str) -> None:
    if not path.exists():
        raise FileNotFoundError(
            f"Expected {label} at {path} – run the prior PCA steps first"
        )

print("Creating clearer visualizations...")

# Load data
_assert_file(CLASSIFICATION_PATH, 'refined classification table')
df = pd.read_csv(CLASSIFICATION_PATH)

# Simplify category names
df['Group_Short'] = df['Group'].replace({
    'High Cost Cap (Low Inst, Low Soc)': 'High Cost Capitalism',
    'Traditional (Low Inst, High Soc)': 'Traditional',
    'Developmental Strain (Compressed Modernization)': 'Developmental Strain',
    'Nordic Paradox (Gradual Development)': 'Nordic Paradox',
    'Ideal (High Inst, High Soc)': 'Ideal'
})

# Define clear colors
colors = {
    'High Cost Capitalism': '#e74c3c',
    'Traditional': '#f39c12', 
    'Developmental Strain': '#9b59b6',
    'Nordic Paradox': '#3498db',
    'Ideal': '#2ecc71'
}

# === PLOT 1: Simple Quadrant Plot with Only Key Countries ===
fig, ax = plt.subplots(figsize=(14, 10))

# Plot all countries as small dots
for group, color in colors.items():
    mask = df['Group_Short'] == group
    ax.scatter(df.loc[mask, 'Institutional_Support_Index'], 
              df.loc[mask, 'Societal_Buffer_Index'],
              c=color, s=50, alpha=0.4, edgecolors='none')

# Highlight and label ONLY key countries
key_countries = {
    'JPN': 'Developmental\nStrain',
    'KOR': 'Developmental\nStrain',
    'ITA': 'Developmental\nStrain',
    'SWE': 'Nordic\nParadox',
    'DEU': 'Nordic\nParadox',
    'USA': 'High Cost\nCapitalism',
    'GBR': 'High Cost\nCapitalism',
    'CAN': 'High Cost\nCapitalism',
    'IND': 'Traditional',
    'PAK': 'Traditional'
}

for iso, category_label in key_countries.items():
    row = df[df['ISO3'] == iso]
    if not row.empty:
        group = row['Group_Short'].values[0]
        x = row['Institutional_Support_Index'].values[0]
        y = row['Societal_Buffer_Index'].values[0]
        
        # Larger marker
        ax.scatter(x, y, c=colors[group], s=300, alpha=1, 
                  edgecolors='white', linewidth=3, zorder=100)
        
        # Clean label
    ax.annotate(iso, (x, y), fontsize=14, fontweight='bold',
           ha='center', va='center', color='black', zorder=101)

# Quadrant lines
inst_threshold = df['Institutional_Support_Index'].quantile(0.70)
soc_median = df['Societal_Buffer_Index'].median()
ax.axvline(x=inst_threshold, color='black', linestyle='--', alpha=0.6, linewidth=2)
ax.axhline(y=soc_median, color='black', linestyle='--', alpha=0.6, linewidth=2)

# Quadrant labels
ax.text(9, -8.5, 'High Inst\nLow Social', fontsize=11, ha='center', 
       bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
ax.text(-8, -8.5, 'Low Inst\nLow Social', fontsize=11, ha='center',
       bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
ax.text(-8, 4, 'Low Inst\nHigh Social', fontsize=11, ha='center',
       bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

ax.set_xlabel('Institutional Support Index →', fontsize=15, fontweight='bold')
ax.set_ylabel('Societal Buffer Index →', fontsize=15, fontweight='bold')
ax.set_title('Global Welfare State Typology (5 Categories)\nKey Countries Highlighted', 
            fontsize=17, fontweight='bold', pad=20)

# Clean legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=color, label=group) 
                  for group, color in colors.items()]
ax.legend(handles=legend_elements, loc='lower left', fontsize=11, framealpha=0.95)

ax.grid(True, alpha=0.2)
ax.set_xlim(-11, 11)
ax.set_ylim(-10, 5)

plt.tight_layout()
plt.savefig(CLEAN_MAP_PATH, dpi=300, bbox_inches='tight')
print(f"✅ Saved: {CLEAN_MAP_PATH.relative_to(PCA_DIR.parent)}")

# === PLOT 2: Developmental Strain vs Nordic - Simple Comparison ===
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Get paradox countries with fertility data
paradox = df[df['Group_Short'].isin(['Developmental Strain', 'Nordic Paradox'])].copy()
_assert_file(STRAIN_PATH, 'developmental strain dataset')
strain_data = pd.read_csv(STRAIN_PATH)
paradox = paradox.merge(strain_data, on='ISO3', how='left', suffixes=('', '_strain'))

for column in ('Fertility_Rate', 'Work_Hours_Annual'):
    aux_column = f"{column}_strain"
    if aux_column in paradox.columns:
        if column in paradox.columns:
            paradox[column] = paradox[column].fillna(paradox[aux_column])
        else:
            paradox[column] = paradox[aux_column]
        paradox.drop(columns=[aux_column], inplace=True)
paradox = paradox[paradox['Fertility_Rate'].notna()].sort_values('Fertility_Rate')

# Split by category
strain_countries = paradox[paradox['Group_Short'] == 'Developmental Strain']
nordic_countries = paradox[paradox['Group_Short'] == 'Nordic Paradox']

# Plot 1: Fertility comparison
y_pos_strain = np.arange(len(strain_countries))
y_pos_nordic = np.arange(len(nordic_countries))

ax1.barh(y_pos_strain, strain_countries['Fertility_Rate'], 
        color=colors['Developmental Strain'], alpha=0.8, label='Developmental Strain')
ax1.set_yticks(y_pos_strain)
ax1.set_yticklabels(strain_countries['ISO3'], fontsize=10)
ax1.axvline(x=1.4, color='red', linestyle='--', linewidth=2, label='Crisis Threshold (1.4)')
ax1.set_xlabel('Fertility Rate (births per woman)', fontsize=12, fontweight='bold')
ax1.set_title('Developmental Strain Countries\n(Fertility Collapse)', fontsize=13, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3, axis='x')

ax2.barh(y_pos_nordic, nordic_countries['Fertility_Rate'], 
        color=colors['Nordic Paradox'], alpha=0.8)
ax2.set_yticks(y_pos_nordic)
ax2.set_yticklabels(nordic_countries['ISO3'], fontsize=10)
ax2.axvline(x=1.4, color='red', linestyle='--', linewidth=2, label='Crisis Threshold (1.4)')
ax2.set_xlabel('Fertility Rate (births per woman)', fontsize=12, fontweight='bold')
ax2.set_title('Nordic Paradox Countries\n(Sustainable Fertility)', fontsize=13, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3, axis='x')
ax2.set_xlim(ax1.get_xlim())

plt.tight_layout()
plt.savefig(FERTILITY_COMPARISON_PATH, dpi=300, bbox_inches='tight')
print(f"✅ Saved: {FERTILITY_COMPARISON_PATH.relative_to(PCA_DIR.parent)}")

# === PLOT 3: Simple Category Breakdown ===
fig, ax = plt.subplots(figsize=(12, 8))

category_counts = df['Group_Short'].value_counts()
colors_list = [colors[cat] for cat in category_counts.index]

bars = ax.barh(category_counts.index, category_counts.values, color=colors_list, alpha=0.8, edgecolor='white', linewidth=2)

# Add count labels
for i, (cat, count) in enumerate(category_counts.items()):
    ax.text(count + 1, i, f'{count} countries', fontsize=12, va='center', fontweight='bold')

ax.set_xlabel('Number of Countries', fontsize=14, fontweight='bold')
ax.set_title('Distribution of Countries Across 5 Welfare Categories', fontsize=16, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig(CATEGORY_DISTRIBUTION_PATH, dpi=300, bbox_inches='tight')
print(f"✅ Saved: {CATEGORY_DISTRIBUTION_PATH.relative_to(PCA_DIR.parent)}")

print("\n✅ All clean visualizations saved to:")
print(f"1. {CLEAN_MAP_PATH.relative_to(PCA_DIR.parent)} - Main quadrant plot (only key countries labeled)")
print(f"2. {FERTILITY_COMPARISON_PATH.relative_to(PCA_DIR.parent)} - Developmental Strain vs Nordic fertility rates")
print(f"3. {CATEGORY_DISTRIBUTION_PATH.relative_to(PCA_DIR.parent)} - Simple bar chart of category sizes")
