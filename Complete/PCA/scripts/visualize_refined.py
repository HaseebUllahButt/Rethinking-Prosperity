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
SUPPLEMENTARY_DIR = OUTPUT_DIR / 'supplementary'

CLASSIFICATIONS_DIR.mkdir(parents=True, exist_ok=True)
SUPPLEMENTARY_DIR.mkdir(parents=True, exist_ok=True)

CLASSIFICATION_PATH = CLASSIFICATIONS_DIR / 'global_classification_refined.csv'
STRAIN_PATH = DATA_DIR / 'developmental_strain.csv'
REFINED_PLOT_PATH = SUPPLEMENTARY_DIR / 'refined_classification_5cat.png'
FERTILITY_WORKHOURS_PATH = SUPPLEMENTARY_DIR / 'fertility_vs_workhours.png'


def _assert_file(path: Path, label: str) -> None:
    if not path.exists():
        raise FileNotFoundError(
            f"Expected {label} at {path} – confirm upstream PCA scripts completed successfully"
        )

print("Creating visualizations for refined 5-category classification...")

# Load refined classifications
_assert_file(CLASSIFICATION_PATH, 'refined classification table')
df = pd.read_csv(CLASSIFICATION_PATH)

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

for iso in key_countries:
    row = df[df['ISO3'] == iso]
    if not row.empty:
        ax1.annotate(
            iso,
            (row['Institutional_Support_Index'].values[0], row['Societal_Buffer_Index'].values[0]),
            fontsize=10,
            fontweight='bold',
            xytext=(5, 5),
            textcoords='offset points',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8),
        )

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

try:
    _assert_file(STRAIN_PATH, 'developmental strain dataset')
    strain_data = pd.read_csv(STRAIN_PATH)
    paradox_countries = paradox_countries.merge(strain_data, on='ISO3', how='left', suffixes=('', '_strain'))

    # Prefer the freshly merged strain metrics whenever present
    for column in ('Fertility_Rate', 'Work_Hours_Annual'):
        aux_column = f"{column}_strain"
        if aux_column in paradox_countries.columns:
            if column in paradox_countries.columns:
                paradox_countries[column] = paradox_countries[column].fillna(paradox_countries[aux_column])
            else:
                paradox_countries[column] = paradox_countries[aux_column]
            paradox_countries.drop(columns=[aux_column], inplace=True)

    # Recalculate strain index, fall back gracefully if statistics are missing
    has_fert = paradox_countries['Fertility_Rate'].notna()
    has_hours = paradox_countries['Work_Hours_Annual'].notna()
    has_suicide = paradox_countries['Suicide_Rate'].notna()

    if has_fert.sum() > 1:
        fert_mean = paradox_countries.loc[has_fert, 'Fertility_Rate'].mean()
        fert_std = paradox_countries.loc[has_fert, 'Fertility_Rate'].std()
        paradox_countries.loc[has_fert, 'Fertility_Z'] = -(paradox_countries.loc[has_fert, 'Fertility_Rate'] - fert_mean) / fert_std
    else:
        paradox_countries['Fertility_Z'] = 0

    if has_hours.sum() > 1:
        hours_mean = paradox_countries.loc[has_hours, 'Work_Hours_Annual'].mean()
        hours_std = paradox_countries.loc[has_hours, 'Work_Hours_Annual'].std()
        paradox_countries.loc[has_hours, 'Hours_Z'] = (paradox_countries.loc[has_hours, 'Work_Hours_Annual'] - hours_mean) / hours_std
    else:
        paradox_countries['Hours_Z'] = 0

    if has_suicide.sum() > 1:
        suicide_mean = paradox_countries.loc[has_suicide, 'Suicide_Rate'].mean()
        suicide_std = paradox_countries.loc[has_suicide, 'Suicide_Rate'].std()
        paradox_countries.loc[has_suicide, 'Suicide_Z'] = (paradox_countries.loc[has_suicide, 'Suicide_Rate'] - suicide_mean) / suicide_std
    else:
        paradox_countries['Suicide_Z'] = 0

    paradox_countries['Strain_Index'] = (
        0.50 * paradox_countries['Fertility_Z'].fillna(0)
        + 0.30 * paradox_countries['Suicide_Z'].fillna(0)
        + 0.20 * paradox_countries['Hours_Z'].fillna(0)
    )

    usable = paradox_countries[paradox_countries['Strain_Index'].notna()].sort_values('Strain_Index', ascending=False)

    if usable.empty:
        ax2.text(
            0.5,
            0.5,
            'Insufficient data for strain plot',
            ha='center',
            va='center',
            transform=ax2.transAxes,
            fontsize=14,
        )
    else:
        colors_list = [colors.get(group, '#7f8c8d') for group in usable['Group']]

        y_pos = np.arange(len(usable))
        ax2.barh(
            y_pos,
            usable['Strain_Index'],
            color=colors_list,
            alpha=0.8,
            edgecolor='white',
            linewidth=1.5,
        )
        ax2.set_yticks(y_pos)
        ax2.set_yticklabels(usable['ISO3'], fontsize=9)
        ax2.invert_yaxis()
        ax2.set_xlabel('Developmental Strain Index →', fontsize=12, fontweight='bold')
        ax2.set_title(
            'Developmental Strain Index\n(splits former "Paradox" category)',
            fontsize=14,
            fontweight='bold',
            pad=15,
        )
        ax2.axvline(
            x=usable['Strain_Index'].median(),
            color='red',
            linestyle='--',
            linewidth=2,
            label='Median (split point)',
        )
        ax2.legend()
        ax2.grid(True, alpha=0.3, axis='x')

        # Annotate the highest-strain country for quick reference
        highest = usable.iloc[0]
        highest_y = 0
        ax2.annotate(
            f"Highest: {highest['ISO3']}\nTFR={highest['Fertility_Rate']:.2f}",
            xy=(highest['Strain_Index'], highest_y),
            xytext=(highest['Strain_Index'] + 0.3, highest_y),
            fontsize=8,
            bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7),
        )
except Exception as e:
    ax2.text(
        0.5,
        0.5,
        f'Could not load strain data:\n{str(e)}',
        ha='center',
        va='center',
        transform=ax2.transAxes,
        fontsize=12,
    )

plt.tight_layout()
plt.savefig(REFINED_PLOT_PATH, dpi=300, bbox_inches='tight')
print(f"✅ Saved: {REFINED_PLOT_PATH.relative_to(PCA_DIR.parent)}")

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
plt.savefig(FERTILITY_WORKHOURS_PATH, dpi=300, bbox_inches='tight')
print(f"✅ Saved: {FERTILITY_WORKHOURS_PATH.relative_to(PCA_DIR.parent)}")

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

print("\n✅ All visualizations saved to:")
print(f"- {REFINED_PLOT_PATH.relative_to(PCA_DIR.parent)}")
print(f"- {FERTILITY_WORKHOURS_PATH.relative_to(PCA_DIR.parent)}")
