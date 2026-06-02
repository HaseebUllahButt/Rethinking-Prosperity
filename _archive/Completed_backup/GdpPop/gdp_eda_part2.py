"""
GDP EDA Part 2: Historical Trends, Growth Rates, and Major Economy Analysis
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

OUTPUT_DIR = Path('eda_outputs')

print("\n" + "="*80)
print("GDP EDA PART 2: TRENDS & GROWTH ANALYSIS")
print("="*80)

# Load data
df = pd.read_csv('../../data/raw/gdp-per-capita-maddison-project-database.csv')
df = df.rename(columns={
    'Entity': 'Country',
    'Code': 'ISO3',
    'Year': 'Year',
    'GDP per capita': 'GDP_Per_Capita'
})
df = df[df['ISO3'].notna()].copy()

# ========================================================================
# ANALYSIS 4: Major Economies - Historical Trends (1950-2020)
# ========================================================================
print("\nANALYSIS 4: MAJOR ECONOMIES HISTORICAL TRENDS")
print("="*80)

major_economies = ['USA', 'CHN', 'JPN', 'DEU', 'GBR', 'IND', 'FRA', 'ITA', 'BRA', 'CAN', 'KOR', 'RUS']
trend_data = df[(df['ISO3'].isin(major_economies)) & (df['Year'] >= 1950) & (df['Year'] <= 2020)].copy()

# Visualize
fig, ax = plt.subplots(figsize=(18, 10))

colors_major = {
    'USA': '#1f77b4', 'CHN': '#ff7f0e', 'JPN': '#2ca02c', 'DEU': '#d62728',
    'GBR': '#9467bd', 'IND': '#8c564b', 'FRA': '#e377c2', 'ITA': '#7f7f7f',
    'BRA': '#bcbd22', 'CAN': '#17becf', 'KOR': '#ff9896', 'RUS': '#aec7e8'
}

for iso in major_economies:
    country_data = trend_data[trend_data['ISO3'] == iso].sort_values('Year')
    if len(country_data) > 0:
        country_name =  country_data['Country'].iloc[0]
        ax.plot(country_data['Year'], country_data['GDP_Per_Capita'], 
               label=country_name, linewidth=2.5, color=colors_major.get(iso, '#333333'))

ax.set_xlabel('Year', fontweight='bold', fontsize=13)
ax.set_ylabel('GDP Per Capita (USD)', fontweight='bold', fontsize=13)
ax.set_title('Major Economies: GDP Per Capita Trends (1950-2020)', fontweight='bold', fontsize=16, pad=20)
ax.legend(loc='upper left', fontsize=10, ncol=2)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / '4_major_economies_trends.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved: {OUTPUT_DIR / '4_major_economies_trends.png'}")
plt.close()

# ========================================================================
# ANALYSIS 5: Growth Rates (2000-2020)
# ========================================================================
print("\nANALYSIS 5: GROWTH RATES (2000-2020)")
print("="*80)

# Calculate growth rates
growth_data = df[(df['Year'].isin([2000, 2020]))].copy()
growth_pivot = growth_data.pivot(index='ISO3', columns='Year', values='GDP_Per_Capita')
growth_pivot = growth_pivot.dropna()

growth_pivot['Growth_Pct'] = ((growth_pivot[2020] - growth_pivot[2000]) / growth_pivot[2000]) * 100
growth_pivot['CAGR'] = (((growth_pivot[2020] / growth_pivot[2000]) ** (1/20)) - 1) * 100

# Get country names
country_names = df[['ISO3', 'Country']].drop_duplicates().set_index('ISO3')
growth_pivot = growth_pivot.join(country_names)

# Top growth
top_growth = growth_pivot.nlargest(20, 'CAGR')[['Country', 'CAGR', 'Growth_Pct']]
print("\nTop 20 Countries by Growth Rate (CAGR 2000-2020):")
print(top_growth.to_string(index=False))

# Visualize
fig, ax = plt.subplots(figsize=(14, 10))
bars = ax.barh(range(len(top_growth)), top_growth['CAGR'], alpha=0.8, 
              color=sns.color_palette("viridis", len(top_growth)), edgecolor='white', linewidth=2)

ax.set_yticks(range(len(top_growth)))
ax.set_yticklabels(top_growth['Country'], fontsize=11)
ax.set_xlabel('Compound Annual Growth Rate (%) 2000-2020', fontweight='bold', fontsize=12)
ax.set_title('Top 20 Countries by GDP Per Capita Growth Rate (2000-2020)', fontweight='bold', fontsize=15, pad=15)
ax.invert_yaxis()
ax.grid(True, alpha=0.3, axis='x')

# Add percentage labels
for i, (bar, val) in enumerate(zip(bars, top_growth['CAGR'])):
    ax.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height()/2,
           f'{val:.1f}%', va='center', fontweight='bold', fontsize=9)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / '5_growth_rates_2000_2020.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Saved: {OUTPUT_DIR / '5_growth_rates_2000_2020.png'}")
plt.close()

# ========================================================================
# ANALYSIS 6: Regional Trends Over Time
# ========================================================================
print("\nANALYSIS 6: REGIONAL TRENDS (1950-2020)")
print("="*80)

# Add regions
region_map = {
    'Asia': ['CHN', 'IND', 'JPN', 'KOR', 'IDN', 'THA', 'VNM', 'PHL', 'MYS', 'SGP', 'PAK', 'BGD'],
    'Europe': ['DEU', 'GBR', 'FRA', 'ITA', 'ESP', 'POL', 'NLD', 'SWE', 'CHE', 'NOR'],
    'North America': ['USA', 'CAN', 'MEX'],
    'South America': ['BRA', 'ARG', 'CHL', 'COL'],
    'Africa': ['ZAF', 'EGY', 'NGA', 'KEN', 'ETH'],
    'Middle East': ['SAU', 'TUR', 'IRN', 'ARE', 'ISR'],
    'Oceania': ['AUS', 'NZL']
}

def get_region(iso3):
    for region, countries in region_map.items():
        if iso3 in countries:
            return region
    return 'Other'

trend_regional = df[(df['Year'] >= 1950) & (df['Year'] <= 2020)].copy()
trend_regional['Region'] = trend_regional['ISO3'].apply(get_region)
trend_regional = trend_regional[trend_regional['Region'] != 'Other']

regional_avg = trend_regional.groupby(['Region', 'Year'])['GDP_Per_Capita'].mean().reset_index()

# Visualize
fig, ax = plt.subplots(figsize=(18, 10))

colors_reg = {'Asia': '#e74c3c', 'Europe': '#3498db', 'North America': '#2ecc71', 
              'South America': '#f39c12', 'Africa': '#9b59b6', 'Middle East': '#1abc9c', 'Oceania': '#34495e'}

for region in regional_avg['Region'].unique():
    region_data = regional_avg[regional_avg['Region'] == region]
    ax.plot(region_data['Year'], region_data['GDP_Per_Capita'], 
           label=region, linewidth=3, color=colors_reg.get(region, '#333333'))

ax.set_xlabel('Year', fontweight='bold', fontsize=13)
ax.set_ylabel('Average GDP Per Capita (USD)', fontweight='bold', fontsize=13)
ax.set_title('Regional GDP Per Capita Trends (1950-2020)', fontweight='bold', fontsize=16, pad=20)
ax.legend(loc='upper left', fontsize=11)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / '6_regional_trends.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved: {OUTPUT_DIR / '6_regional_trends.png'}")
plt.close()

# ========================================================================
# ANALYSIS 7: Asia vs Europe Comparison
# ========================================================================
print("\nANALYSIS 7: ASIA vs EUROPE MAJOR ECONOMIES")
print("="*80)

asian_majors = ['CHN', 'JPN', 'IND', 'KOR', 'IDN']
european_majors = ['DEU', 'GBR', 'FRA', 'ITA', 'ESP']

comparison = df[(df['ISO3'].isin(asian_majors + european_majors)) & 
               (df['Year'] >= 1980) & (df['Year'] <= 2020)].copy()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))

# Asia
for iso in asian_majors:
    country_data = comparison[comparison['ISO3'] == iso].sort_values('Year')
    if len(country_data) > 0:
        ax1.plot(country_data['Year'], country_data['GDP_Per_Capita'], 
                label=country_data['Country'].iloc[0], linewidth=2.5)

ax1.set_title('Asian Major Economies (1980-2020)', fontweight='bold', fontsize=14)
ax1.set_xlabel('Year', fontweight='bold')
ax1.set_ylabel('GDP Per Capita (USD)', fontweight='bold')
ax1.legend(fontsize=10)
ax1.grid(True, alpha=0.3)

# Europe
for iso in european_majors:
    country_data = comparison[comparison['ISO3'] == iso].sort_values('Year')
    if len(country_data) > 0:
        ax2.plot(country_data['Year'], country_data['GDP_Per_Capita'], 
                label=country_data['Country'].iloc[0], linewidth=2.5)

ax2.set_title('European Major Economies (1980-2020)', fontweight='bold', fontsize=14)
ax2.set_xlabel('Year', fontweight='bold')
ax2.set_ylabel('GDP Per Capita (USD)', fontweight='bold')
ax2.legend(fontsize=10)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / '7_asia_vs_europe.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved: {OUTPUT_DIR / '7_asia_vs_europe.png'}")
plt.close()

print("\n" + "="*80)
print("✅ COMPREHENSIVE GDP EDA COMPLETE!")
print(f"   7 visualizations saved in {OUTPUT_DIR}/")
print("="*80)
print("\nGenerated Files:")
for i in range(1, 8):
    png_files = list(OUTPUT_DIR.glob(f'{i}_*.png'))
    for f in png_files:
        print(f"  {i}. {f.name}")
