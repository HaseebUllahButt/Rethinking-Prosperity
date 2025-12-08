"""
Comprehensive GDP Exploratory Data Analysis
Uses Maddison Project GDP per capita data + Population data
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

# Resolve key directories relative to this script so it works no matter where it is launched
SCRIPT_DIR = Path(__file__).resolve().parent
GDP_DIR = SCRIPT_DIR.parent
PROJECT_ROOT = GDP_DIR.parent
DATA_DIR = PROJECT_ROOT / 'data'

# Create output directory inside the GDP module
OUTPUT_DIR = GDP_DIR / 'outputs'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("="*80)
print("COMPREHENSIVE GDP EXPLORATORY DATA ANALYSIS")
print("="*80)

# Load Maddison GDP per capita data
print("\nLoading Maddison GDP per capita data...")
gdp_percap_path = DATA_DIR / 'raw' / 'gdp-per-capita-maddison-project-database.csv'
gdp_percap = pd.read_csv(gdp_percap_path)
print(f"✅ Loaded GDP data: {gdp_percap.shape}")
print(f"   Columns: {list(gdp_percap.columns)}")

# Load population data  
print("\nLoading population data...")
pop_path = DATA_DIR / 'processed' / 'pop_long.csv'
pop = pd.read_csv(pop_path)
print(f"✅ Loaded population data: {pop.shape}")
print(f"   Columns: {list(pop.columns)}")

# Clean up Maddison data
print("\nProcessing data...")
# Maddison has: Entity, Code, Year, GDP per capita
gdp_percap = gdp_percap.rename(columns={
    'Entity': 'Country',
    'Code': 'ISO3',
    'Year': 'Year',
    'GDP per capita': 'GDP_Per_Capita'
})

# Filter to countries with ISO codes
gdp_percap = gdp_percap[gdp_percap['ISO3'].notna()].copy()

# Merge with population to calculate total GDP
print("Merging GDP per capita with population...")

# pop_long should already be in long format with geo (ISO3), Year, Population
# Rename columns to match
pop = pop.rename(columns={'geo': 'ISO3'})
pop['ISO3'] = pop['ISO3'].str.upper()

# Ensure Year is numeric
pop['Year'] = pd.to_numeric(pop['Year'], errors='coerce')
pop['Population'] = pd.to_numeric(pop['Population'], errors='coerce')
    
# Merge
gdp_full = gdp_percap.merge(pop[['ISO3', 'Year', 'Population']], on=['ISO3', 'Year'], how='inner')

# Calculate total GDP
gdp_full['GDP_Total'] = gdp_full['GDP_Per_Capita'] * gdp_full['Population']

# Add regions
region_map = {
    'Asia': ['CHN', 'IND', 'JPN', 'KOR', 'IDN', 'THA', 'VNM', 'PHL', 'MYS', 'SGP', 'PAK', 'BGD', 'MMR', 'KHM', 'LKA', 'NPL'],
    'Europe': ['DEU', 'GBR', 'FRA', 'ITA', 'ESP', 'POL', 'ROU', 'NLD', 'BEL', 'GRC', 'CZE', 'PRT', 'SWE', 'HUN', 'AUT', 'BGR', 'DNK', 'FIN', 'SVK', 'IRL', 'HRV', 'LTU', 'SVN', 'LVA', 'EST', 'CYP', 'LUX', 'MLT', 'NOR', 'CHE', 'UKR', 'BLR'],
    'North America': ['USA', 'CAN', 'MEX'],
    'South America': ['BRA', 'ARG', 'COL', 'CHL', 'PER', 'VEN', 'ECU', 'BOL', 'PRY', 'URY'],
    'Africa': ['NGA', 'ZAF', 'EGY', 'ETH', 'KEN', 'TZA', 'UGA', 'DZA', 'MAR', 'GHA', 'AGO', 'CMR', 'CIV', 'SDN'],
    'Middle East': ['SAU', 'TUR', 'IRN', 'IRQ', 'ARE', 'ISR', 'QAT', 'KWT', 'OMN', 'JOR', 'LBN', 'BHR'],
    'Oceania': ['AUS', 'NZL', 'PNG', 'FJI']
}

def get_region(iso3):
    for region, countries in region_map.items():
        if iso3 in countries:
            return region
    return 'Other'

gdp_full['Region'] = gdp_full['ISO3'].apply(get_region)
gdp_full = gdp_full[gdp_full['Region'] != 'Other'].copy()

print(f"\n✅ Final dataset: {len(gdp_full)} rows, {len(gdp_full['ISO3'].unique())} countries")
print(f"   Years: {gdp_full['Year'].min()} - {gdp_full['Year'].max()}")
print(f"   Regions: {sorted(gdp_full['Region'].unique())}")

# ========================================================================
# ANALYSIS 1: Top Countries - Latest Year
# ========================================================================
print("\n" + "="*80)
print("ANALYSIS 1: TOP COUNTRIES (2020)")
print("="*80)

latest_year = 2020  # Use 2020 as latest with good data coverage
gdp_latest = gdp_full[gdp_full['Year'] == latest_year].copy()
gdp_latest = gdp_latest.dropna(subset=['GDP_Total', 'GDP_Per_Capita'])

# Top 20 by total GDP
top_20_gdp = gdp_latest.nlargest(20, 'GDP_Total')[['Country', 'Region', 'GDP_Total', 'GDP_Per_Capita', 'Population']]
top_20_gdp['GDP_Trillion'] = top_20_gdp['GDP_Total'] / 1e12

print("\nTop 20 Countries by Total GDP:")
print(top_20_gdp[['Country', 'Region', 'GDP_Trillion', 'GDP_Per_Capita']].to_string(index=False))

# Top 20 by GDP per capita
top_20_percap = gdp_latest.nlargest(20, 'GDP_Per_Capita')[['Country', 'Region', 'GDP_Per_Capita', 'GDP_Total']]

print("\n\nTop 20 Countries by GDP Per Capita:")
print(top_20_percap.to_string(index=False))

# Visualize
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))

colors = {'Asia': '#e74c3c', 'Europe': '#3498db', 'North America': '#2ecc71', 
          'South America': '#f39c12', 'Africa': '#9b59b6', 'Middle East': '#1abc9c', 'Oceania': '#34495e'}

# Top 20 Total GDP
top_colors = [colors.get(r, '#95a5a6') for r in top_20_gdp['Region']]
ax1.barh(range(len(top_20_gdp)), top_20_gdp['GDP_Trillion'], color=top_colors, alpha=0.8, edgecolor='white', linewidth=0.5)
ax1.set_yticks(range(len(top_20_gdp)))
ax1.set_yticklabels(top_20_gdp['Country'], fontsize=11)
ax1.set_xlabel('GDP (Trillion USD)', fontweight='bold', fontsize=13)
ax1.set_title(f'Top 20 Countries by Total GDP ({latest_year})', fontweight='bold', fontsize=15, pad=15)
ax1.invert_yaxis()
ax1.grid(True, alpha=0.3, axis='x')

# Top 20 Per Capita
percap_colors = [colors.get(r, '#95a5a6') for r in top_20_percap['Region']]
ax2.barh(range(len(top_20_percap)), top_20_percap['GDP_Per_Capita'], color=percap_colors, alpha=0.8, edgecolor='white', linewidth=2)
ax2.set_yticks(range(len(top_20_percap)))
ax2.set_yticklabels(top_20_percap['Country'], fontsize=11)
ax2.set_xlabel('GDP Per Capita (USD)', fontweight='bold', fontsize=13)
ax2.set_title(f'Top 20 Countries by GDP Per Capita ({latest_year})', fontweight='bold', fontsize=15, pad=15)
ax2.invert_yaxis()
ax2.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'top_countries_gdp.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Saved: {OUTPUT_DIR / 'top_countries_gdp.png'}")
plt.close()

# ========================================================================
# ANALYSIS 2: Regional Analysis
# ========================================================================
print("\n" + "="*80)
print("ANALYSIS 2: GDP BY REGION (2020)")
print("="*80)

regional_gdp = gdp_latest.groupby('Region')['GDP_Total'].sum().sort_values(ascending=False)
regional_gdp_t = regional_gdp / 1e12

regional_percap = (
    gdp_latest.groupby('Region')[['GDP_Total', 'Population']]
    .sum()
    .assign(GDP_Per_Capita=lambda df: df['GDP_Total'] / df['Population'])
    ['GDP_Per_Capita']
    .sort_values(ascending=False)
)

print("\nTotal GDP by Region (Trillion USD):")
print(regional_gdp_t.to_string())

print("\n\nAverage GDP Per Capita by Region:")
print(regional_percap.to_string())

# Visualize
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))

# Total GDP
colors_list = [colors.get(r, '#95a5a6') for r in regional_gdp_t.index]
bars = ax1.bar(range(len(regional_gdp_t)), regional_gdp_t.values, color=colors_list, alpha=0.8, edgecolor='white', linewidth=2)
ax1.set_xticks(range(len(regional_gdp_t)))
ax1.set_xticklabels(regional_gdp_t.index, rotation=45, ha='right')
ax1.set_ylabel('Total GDP (Trillion USD)', fontweight='bold', fontsize=12)
ax1.set_title(f'Total GDP by Region ({latest_year})', fontweight='bold', fontsize=14, pad=15)
ax1.grid(True, alpha=0.3, axis='y')

for bar, val in zip(bars, regional_gdp_t.values):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f'${val:.1f}T', ha='center', va='bottom', fontweight='bold', fontsize=10)

# Per Capita
colors_list2 = [colors.get(r, '#95a5a6') for r in regional_percap.index]
bars2 = ax2.bar(range(len(regional_percap)), regional_percap.values, color=colors_list2, alpha=0.8, edgecolor='white', linewidth=2)
ax2.set_xticks(range(len(regional_percap)))
ax2.set_xticklabels(regional_percap.index, rotation=45, ha='right')
ax2.set_ylabel('GDP Per Capita (USD)', fontweight='bold', fontsize=12)
ax2.set_title(f'Average GDP Per Capita by Region ({latest_year})', fontweight='bold', fontsize=14, pad=15)
ax2.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'regional_gdp.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Saved: {OUTPUT_DIR / 'regional_gdp.png'}")
plt.close()

print("\n" + "="*80)
print("✅ EDA PART 1 COMPLETE - Check eda_outputs/ for visualizations")
print("="*80)
