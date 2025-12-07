#!/usr/bin/env python3
"""
Data Coverage Analysis for Societal Buffer Countries
Identifies countries with insufficient data across all datasets
"""

import pandas as pd
from pathlib import Path

DATA_DIR = Path("societal_buffer")

# Expected 36 countries
EXPECTED_COUNTRIES = [
    'Bangladesh', 'India', 'Pakistan', 'Sri Lanka',  # South Asia
    'Cambodia', 'Philippines',  # Southeast Asia
    'Angola', 'Botswana', 'Cameroon', 'Comoros', 'Eswatini', 'Ghana',  # Sub-Saharan Africa
    'Kenya', 'Mauritania', 'Namibia', 'Nigeria', 'Zimbabwe',
    'Belize', 'Ecuador', 'Grenada', 'Guatemala', 'Guyana', 'Haiti',  # Latin America
    'Honduras', 'Jamaica', 'Nicaragua', 'Paraguay', 'Suriname',
    'Morocco',  # North Africa
    'Bosnia and Herzegovina', 'Georgia', 'Montenegro',  # Europe & Central Asia
    'Fiji', 'Mongolia', 'Papua New Guinea', 'Samoa'  # East Asia & Pacific
]

print("=" * 70)
print("DATA COVERAGE ANALYSIS FOR SOCIETAL BUFFER COUNTRIES")
print("=" * 70)

# Load all datasets
datasets = {}
try:
    datasets['Maddison GDP'] = pd.read_csv(DATA_DIR / "maddison_gdp_clean.csv")
    datasets['Maddison Population'] = pd.read_csv(DATA_DIR / "maddison_population_clean.csv")
    datasets['WDI Indicators'] = pd.read_csv(DATA_DIR / "wdi_indicators_wide_clean.csv")
    datasets['WPP Demographics'] = pd.read_csv(DATA_DIR / "wpp_demographics_clean.csv")
    datasets['WHO Suicide'] = pd.read_csv(DATA_DIR / "who_suicide_clean.csv")
    datasets['WUP Urbanization'] = pd.read_csv(DATA_DIR / "wup_urbanization_clean.csv")
    datasets['OECD Wellbeing'] = pd.read_csv(DATA_DIR / "oecd_wellbeing_clean.csv")
except FileNotFoundError as e:
    print(f"Warning: {e}")

print(f"\n✓ Loaded {len(datasets)} datasets")

# ============================================================
# 1. COUNTRY PRESENCE IN EACH DATASET
# ============================================================
print("\n" + "=" * 70)
print("1. COUNTRY PRESENCE BY DATASET")
print("=" * 70)

coverage_matrix = {}

for name, df in datasets.items():
    if 'Country' in df.columns:
        countries_in_data = set(df['Country'].unique())
        coverage_matrix[name] = {
            country: country in countries_in_data 
            for country in EXPECTED_COUNTRIES
        }
        
        present = sum(1 for c in EXPECTED_COUNTRIES if c in countries_in_data)
        missing = [c for c in EXPECTED_COUNTRIES if c not in countries_in_data]
        
        print(f"\n{name}: {present}/36 countries ({present/36*100:.1f}%)")
        if missing:
            print(f"  Missing ({len(missing)}): {', '.join(missing)}")

# ============================================================
# 2. COUNTRIES WITH LOW COVERAGE (< 50% of datasets)
# ============================================================
print("\n" + "=" * 70)
print("2. COUNTRIES WITH LOW DATASET COVERAGE")
print("=" * 70)

country_coverage = {}
for country in EXPECTED_COUNTRIES:
    datasets_present = sum(1 for name in coverage_matrix if coverage_matrix[name].get(country, False))
    country_coverage[country] = {
        'datasets_present': datasets_present,
        'total_datasets': len(coverage_matrix),
        'coverage_pct': datasets_present / len(coverage_matrix) * 100
    }

# Sort by coverage
sorted_coverage = sorted(country_coverage.items(), key=lambda x: x[1]['coverage_pct'])

print("\nCountries ranked by dataset coverage (lowest first):\n")
print(f"{'Country':<30} {'Datasets':<12} {'Coverage':<10}")
print("-" * 52)

for country, info in sorted_coverage:
    pct = info['coverage_pct']
    status = "⚠️ LOW" if pct < 60 else "✓ OK" if pct < 85 else "✓ GOOD"
    print(f"{country:<30} {info['datasets_present']}/{info['total_datasets']:<10} {pct:>5.1f}%  {status}")

# ============================================================
# 3. DETAILED ANALYSIS: KEY VARIABLES COVERAGE
# ============================================================
print("\n" + "=" * 70)
print("3. KEY VARIABLE COVERAGE BY COUNTRY")
print("=" * 70)

# Check key variables in each dataset
key_variables = {
    'GDP per capita (Maddison)': ('Maddison GDP', 'GDP_per_capita'),
    'Population (Maddison)': ('Maddison Population', 'Population'),
    'Life Expectancy (WDI)': ('WDI Indicators', 'Life_expectancy'),
    'Electricity Access (WDI)': ('WDI Indicators', 'Electricity_access'),
    'Urbanization (WDI)': ('WDI Indicators', 'Urban_population_pct'),
}

print("\nData points per country for key variables:\n")
print(f"{'Country':<25} {'GDP':<8} {'Pop':<8} {'LifeExp':<8} {'Elec':<8} {'Urban':<8} {'Total':<8}")
print("-" * 73)

country_data_points = {}

for country in EXPECTED_COUNTRIES:
    data_points = {}
    total = 0
    
    # GDP per capita
    if 'Maddison GDP' in datasets:
        df = datasets['Maddison GDP']
        count = df[(df['Country'] == country) & (df['GDP_per_capita'].notna())].shape[0]
        data_points['GDP'] = count
        total += count
    
    # Population
    if 'Maddison Population' in datasets:
        df = datasets['Maddison Population']
        count = df[(df['Country'] == country) & (df['Population'].notna())].shape[0]
        data_points['Pop'] = count
        total += count
    
    # WDI variables
    if 'WDI Indicators' in datasets:
        df = datasets['WDI Indicators']
        country_df = df[df['Country'] == country]
        
        if 'Life_expectancy' in df.columns:
            data_points['LifeExp'] = country_df['Life_expectancy'].notna().sum()
            total += data_points['LifeExp']
        
        if 'Electricity_access' in df.columns:
            data_points['Elec'] = country_df['Electricity_access'].notna().sum()
            total += data_points['Elec']
            
        if 'Urban_population_pct' in df.columns:
            data_points['Urban'] = country_df['Urban_population_pct'].notna().sum()
            total += data_points['Urban']
    
    data_points['Total'] = total
    country_data_points[country] = data_points
    
    # Print row
    gdp = data_points.get('GDP', 0)
    pop = data_points.get('Pop', 0)
    life = data_points.get('LifeExp', 0)
    elec = data_points.get('Elec', 0)
    urban = data_points.get('Urban', 0)
    
    # Flag countries with low data
    flag = "⚠️" if gdp == 0 or life == 0 else ""
    print(f"{country:<25} {gdp:<8} {pop:<8} {life:<8} {elec:<8} {urban:<8} {total:<8} {flag}")

# ============================================================
# 4. IDENTIFY PROBLEMATIC COUNTRIES
# ============================================================
print("\n" + "=" * 70)
print("4. PROBLEMATIC COUNTRIES (Missing Critical Data)")
print("=" * 70)

print("\n🔴 Countries MISSING GDP data (Maddison):")
missing_gdp = [c for c, d in country_data_points.items() if d.get('GDP', 0) == 0]
if missing_gdp:
    for c in missing_gdp:
        print(f"   • {c}")
else:
    print("   None")

print("\n🔴 Countries MISSING Life Expectancy data (WDI):")
missing_life = [c for c, d in country_data_points.items() if d.get('LifeExp', 0) == 0]
if missing_life:
    for c in missing_life:
        print(f"   • {c}")
else:
    print("   None")

print("\n🟡 Countries with LIMITED GDP data (<30 years):")
limited_gdp = [c for c, d in country_data_points.items() if 0 < d.get('GDP', 0) < 30]
if limited_gdp:
    for c in limited_gdp:
        print(f"   • {c} ({country_data_points[c]['GDP']} years)")
else:
    print("   None")

print("\n🟡 Countries with LIMITED Electricity data (<20 years):")
limited_elec = [c for c, d in country_data_points.items() if d.get('Elec', 0) < 20]
if limited_elec:
    for c in limited_elec:
        print(f"   • {c} ({country_data_points[c].get('Elec', 0)} years)")
else:
    print("   None")

# ============================================================
# 5. SUMMARY RECOMMENDATIONS
# ============================================================
print("\n" + "=" * 70)
print("5. SUMMARY & RECOMMENDATIONS")
print("=" * 70)

# Calculate overall stats
total_expected = len(EXPECTED_COUNTRIES)
fully_covered = sum(1 for c, info in country_coverage.items() if info['coverage_pct'] >= 85)
partially_covered = sum(1 for c, info in country_coverage.items() if 50 <= info['coverage_pct'] < 85)
poorly_covered = sum(1 for c, info in country_coverage.items() if info['coverage_pct'] < 50)

print(f"""
Dataset Coverage Summary:
  • Fully covered (≥85%): {fully_covered} countries
  • Partially covered (50-84%): {partially_covered} countries  
  • Poorly covered (<50%): {poorly_covered} countries

Critical Data Gaps:
  • Missing GDP data: {len(missing_gdp)} countries
  • Missing Life Expectancy: {len(missing_life)} countries

Recommendations:
""")

if missing_gdp:
    print(f"  1. CRITICAL: {len(missing_gdp)} countries lack GDP data:")
    print(f"     {', '.join(missing_gdp)}")
    print("     → Consider using alternative GDP sources or excluding from GDP analysis")

if limited_elec:
    print(f"\n  2. WARNING: {len(limited_elec)} countries have sparse electricity data")
    print("     → Infrastructure analysis may be unreliable for these countries")

# Countries to potentially exclude
exclude_candidates = set(missing_gdp) | set(missing_life)
if exclude_candidates:
    print(f"\n  3. CONSIDER EXCLUDING from core analysis:")
    for c in sorted(exclude_candidates):
        print(f"     • {c}")

print("\n" + "=" * 70)
print("Analysis complete!")
print("=" * 70)
