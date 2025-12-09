"""
Comprehensive GDP Per Capita EDA using Maddison Project Database
Analyzes GDP per capita by region, trends over time, top countries, and growth rates
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (16, 10)
plt.rcParams['font.size'] = 11

# Create output directory
OUTPUT_DIR = Path('outputs')
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("="*80)
print("COMPREHENSIVE GDP PER CAPITA EXPLORATORY DATA ANALYSIS")
print("="*80)

# Load Maddison GDP per capita data
print("\nLoading Maddison GDP per capita data...")
df = pd.read_csv('../data/raw/gdp-per-capita-maddison-project-database.csv')

# Clean column names
df = df.rename(columns={
    'Entity': 'Country',
    'Code': 'ISO3',
    'Year': 'Year',
    'GDP per capita': 'GDP_Per_Capita'
})

# Filter to countries with ISO codes
df = df[df['ISO3'].notna()].copy()

# Add regions
region_map = {
    'Asia': ['CHN', 'IND', 'JPN', 'KOR', 'IDN', 'THA', 'VNM', 'PHL', 'MYS', 'SGP', 'PAK', 'BGD', 'MMR', 'KHM', 'LKA', 'NPL', 'AFG', 'BTN'],
    'Europe': ['DEU', 'GBR', 'FRA', 'ITA', 'ESP', 'POL', 'ROU', 'NLD', 'BEL', 'GRC', 'CZE', 'PRT', 'SWE', 'HUN', 'AUT', 'BGR', 'DNK', 'FIN', 'SVK', 'IRL', 'HRV', 'LTU', 'SVN', 'LVA', 'EST', 'CYP', 'LUX', 'MLT', 'NOR', 'CHE', 'UKR', 'BLR', 'SRB', 'ALB'],
    'North America': ['USA', 'CAN', 'MEX'],
    'South America': ['BRA', 'ARG', 'COL', 'CHL', 'PER', 'VEN', 'ECU', 'BOL', 'PRY', 'URY'],
    'Africa': ['NGA', 'ZAF', 'EGY', 'ETH', 'KEN', 'TZA', 'UGA', 'DZA', 'MAR', 'GHA', 'AGO', 'CMR', 'CIV', 'SDN', 'TUN', 'ZMB'],
    'Middle East': ['SAU', 'TUR', 'IRN', 'IRQ', 'ARE', 'ISR', 'QAT', 'KWT', 'OMN', 'JOR', 'LBN', 'BHR', 'YEM'],
    'Oceania': ['AUS', 'NZL', 'PNG', 'FJI']
}

def get_region(iso3):
    for region, countries in region_map.items():
        if iso3 in countries:
            return region
    return 'Other'

df['Region'] = df['ISO3'].apply(get_region)
df = df[df['Region'] != 'Other'].copy()

print(f"✅ Loaded {len(df)} rows, {len(df['ISO3'].unique())} countries")
print(f"   Years: {df['Year'].min()} - {df['Year'].max()}")
print(f"   Regions: {sorted(df['Region'].unique())}")

# ========================================================================
# AN1: Top Countries - Latest Year (2020)
# ========================================================================
print("\n" + "="*80)
print("ANALYSIS 1: TOP COUNTRIES BY GDP PER CAPITA (2020)")
print("="*80)

latest = df[df['Year'] == 2020].dropna(subset=['GDP_Per_Capita']).copy()

top_30 = latest.nlargest(30, 'GDP_Per_Capita')[['Country', 'Region', 'GDP_Per_Capita']]
top_30 = top_30.sort_values('GDP_Per_Capita', ascending=True) # Sort for barh

print(top_30[['Country', 'GDP_Per_Capita']].tail(10).to_string(index=False))

# Visualize
fig, ax = plt.subplots(figsize=(14, 12))
colors = {'Asia': '#e74c3c', 'Europe': '#3498db', 'North America': '#2ecc71', 
          'South America': '#f39c12', 'Africa': '#9b59b6', 'Middle East': '#1abc9c', 'Oceania': '#34495e'}

top_colors = [colors.get(r, '#95a5a6') for r in top_30['Region']]
bars = ax.barh(range(len(top_30)), top_30['GDP_Per_Capita'], color=top_colors, alpha=0.8, edgecolor='white', linewidth=2)

ax.set_yticks(range(len(top_30)))
ax.set_yticklabels(top_30['Country'], fontsize=11)
ax.set_xlabel('GDP Per Capita (USD)', fontweight='bold', fontsize=13)
ax.set_title('Top 30 Countries by GDP Per Capita (2020 - Maddison Project)', fontweight='bold', fontsize=15, pad=15)
ax.grid(True, alpha=0.3, axis='x')

# Add legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=color, label=region) for region, color in colors.items()]
ax.legend(handles=legend_elements, loc='lower right', fontsize=9)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / '1_top_countries_gdp_percap.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Saved: {OUTPUT_DIR / '1_top_countries_gdp_percap.png'}")
plt.close()

# ========================================================================
# ANALYSIS 2: Regional Rankings
# ========================================================================
print("\n" + "="*80)
print("ANALYSIS 2: GDP PER CAPITA BY REGION")
print("="*80)

regional_avg = latest.groupby('Region')['GDP_Per_Capita'].mean().sort_values(ascending=False)
regional_median = latest.groupby('Region')['GDP_Per_Capita'].median().sort_values(ascending=False)

print("\nAverage GDP Per Capita by Region (2020):")
print(regional_avg.to_string())

print("\nMedian GDP Per Capita by Region (2020):")
print(regional_median.to_string())

# Visualize
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))

# Average
colors_list = [colors.get(r, '#95a5a6') for r in regional_avg.index]
bars1 = ax1.bar(range(len(regional_avg)), regional_avg.values, color=colors_list, alpha=0.8, edgecolor='white', linewidth=2)
ax1.set_xticks(range(len(regional_avg)))
ax1.set_xticklabels(regional_avg.index, rotation=45, ha='right')
ax1.set_ylabel('Average GDP Per Capita (USD)', fontweight='bold')
ax1.set_title('Average GDP Per Capita by Region (2020)', fontweight='bold', fontsize=14)
ax1.grid(True, alpha=0.3, axis='y')

for bar, val in zip(bars1, regional_avg.values):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000,
            f'${val:,.0f}', ha='center', va='bottom', fontweight='bold', fontsize=9)

# Median
colors_list2 = [colors.get(r, '#95a5a6') for r in regional_median.index]
bars2 = ax2.bar(range(len(regional_median)), regional_median.values, color=colors_list2, alpha=0.8, edgecolor='white', linewidth=2)
ax2.set_xticks(range(len(regional_median)))
ax2.set_xticklabels(regional_median.index, rotation=45, ha='right')
ax2.set_ylabel('Median GDP Per Capita (USD)', fontweight='bold')
ax2.set_title('Median GDP Per Capita by Region (2020)', fontweight='bold', fontsize=14)
ax2.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig(OUTPUT_DIR / '2_regional_gdp_percap.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Saved: {OUTPUT_DIR / '2_regional_gdp_percap.png'}")
plt.close()

# ========================================================================
# ANALYSIS 3: Richest Country in Each Region
# ========================================================================
print("\n" + "="*80)
print("ANALYSIS 3: RICHEST COUNTRY IN EACH REGION (2020)")
print("="*80)

richest = latest.loc[latest.groupby('Region')['GDP_Per_Capita'].idxmax()]
richest = richest[['Region', 'Country', 'GDP_Per_Capita']].sort_values('GDP_Per_Capita', ascending=False)

print(richest.to_string(index=False))

# Visualize
fig, ax = plt.subplots(figsize=(12, 8))
colors_list = [colors.get(r, '#95a5a6') for r in richest['Region']]
bars = ax.barh(range(len(richest)), richest['GDP_Per_Capita'], color=colors_list, alpha=0.8, edgecolor='white', linewidth=2)

ax.set_yticks(range(len(richest)))
ax.set_yticklabels([f"{row['Country']} ({row['Region']})" for _, row in richest.iterrows()], fontsize=11)
ax.set_xlabel('GDP Per Capita (USD)', fontweight='bold', fontsize=12)
ax.set_title('Richest Country in Each Region by GDP Per Capita (2020)', fontweight='bold', fontsize=14, pad=15)
ax.invert_yaxis()
ax.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig(OUTPUT_DIR / '3_richest_per_region.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Saved: {OUTPUT_DIR / '3_richest_per_region.png'}")
plt.close()

print("\n" + "="*80)
print("✅ EDA PART 1 COMPLETE")
print(f"   Check {OUTPUT_DIR}/ for visualizations")
print("="*80)
