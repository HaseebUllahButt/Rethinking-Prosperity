#!/usr/bin/env python3
"""
Filter all cleaned datasets to include only Societal Buffer Countries (36 countries)
Output: /societal_buffer_v2/
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

INPUT_DIR = Path("cleaned_datasetsv2")
OUTPUT_DIR = Path("societal_buffer_v2")
OUTPUT_DIR.mkdir(exist_ok=True)

# ============================================================================
# SOCIETAL BUFFER COUNTRIES (36 countries)
# ============================================================================
SOCIETAL_BUFFER_COUNTRIES = {
    # South Asia (4)
    'Bangladesh', 'India', 'Pakistan', 'Sri Lanka',
    # Southeast Asia (2)
    'Cambodia', 'Philippines',
    # Sub-Saharan Africa (13)
    'Angola', 'Botswana', 'Cameroon', 'Comoros', 'Eswatini', 'Ghana',
    'Kenya', 'Mauritania', 'Namibia', 'Nigeria', 'Zimbabwe',
    # Latin America & Caribbean (11)
    'Belize', 'Ecuador', 'Grenada', 'Guatemala', 'Guyana', 'Haiti',
    'Honduras', 'Jamaica', 'Nicaragua', 'Paraguay', 'Suriname',
    # North Africa & Middle East (1)
    'Morocco',
    # Europe & Central Asia (3)
    'Bosnia and Herzegovina', 'Georgia', 'Montenegro',
    # East Asia & Pacific (4)
    'Fiji', 'Mongolia', 'Papua New Guinea', 'Samoa'
}

# Alternative country names/codes mapping
COUNTRY_NAME_VARIANTS = {
    # Standard name: [variants]
    'Bangladesh': ['Bangladesh', 'BGD'],
    'India': ['India', 'IND'],
    'Pakistan': ['Pakistan', 'PAK'],
    'Sri Lanka': ['Sri Lanka', 'LKA'],
    'Cambodia': ['Cambodia', 'KHM'],
    'Philippines': ['Philippines', 'PHL'],
    'Angola': ['Angola', 'AGO'],
    'Botswana': ['Botswana', 'BWA'],
    'Cameroon': ['Cameroon', 'CMR'],
    'Comoros': ['Comoros', 'COM'],
    'Eswatini': ['Eswatini', 'Swaziland', 'SWZ'],
    'Ghana': ['Ghana', 'GHA'],
    'Kenya': ['Kenya', 'KEN'],
    'Mauritania': ['Mauritania', 'MRT'],
    'Namibia': ['Namibia', 'NAM'],
    'Nigeria': ['Nigeria', 'NGA'],
    'Zimbabwe': ['Zimbabwe', 'ZWE'],
    'Belize': ['Belize', 'BLZ'],
    'Ecuador': ['Ecuador', 'ECU'],
    'Grenada': ['Grenada', 'GRD'],
    'Guatemala': ['Guatemala', 'GTM'],
    'Guyana': ['Guyana', 'GUY'],
    'Haiti': ['Haiti', 'HTI'],
    'Honduras': ['Honduras', 'HND'],
    'Jamaica': ['Jamaica', 'JAM'],
    'Nicaragua': ['Nicaragua', 'NIC'],
    'Paraguay': ['Paraguay', 'PRY'],
    'Suriname': ['Suriname', 'SUR'],
    'Morocco': ['Morocco', 'MAR'],
    'Bosnia and Herzegovina': ['Bosnia and Herzegovina', 'Bosnia & Herzegovina', 'BIH'],
    'Georgia': ['Georgia', 'GEO'],
    'Montenegro': ['Montenegro', 'MNE'],
    'Fiji': ['Fiji', 'FJI'],
    'Mongolia': ['Mongolia', 'MNG'],
    'Papua New Guinea': ['Papua New Guinea', 'PNG'],
    'Samoa': ['Samoa', 'WSM'],
}

# Create lookup sets
ALL_COUNTRY_VARIANTS = set()
for variants in COUNTRY_NAME_VARIANTS.values():
    ALL_COUNTRY_VARIANTS.update(variants)

# ISO3 codes
ISO3_CODES = {'BGD', 'IND', 'PAK', 'LKA', 'KHM', 'PHL', 'AGO', 'BWA', 'CMR', 'COM', 
              'SWZ', 'GHA', 'KEN', 'MRT', 'NAM', 'NGA', 'ZWE', 'BLZ', 'ECU', 'GRD',
              'GTM', 'GUY', 'HTI', 'HND', 'JAM', 'NIC', 'PRY', 'SUR', 'MAR', 'BIH',
              'GEO', 'MNE', 'FJI', 'MNG', 'PNG', 'WSM'}

# ISO2 codes  
ISO2_CODES = {'BD', 'IN', 'PK', 'LK', 'KH', 'PH', 'AO', 'BW', 'CM', 'KM',
              'SZ', 'GH', 'KE', 'MR', 'NA', 'NG', 'ZW', 'BZ', 'EC', 'GD',
              'GT', 'GY', 'HT', 'HN', 'JM', 'NI', 'PY', 'SR', 'MA', 'BA',
              'GE', 'ME', 'FJ', 'MN', 'PG', 'WS'}

print("=" * 80)
print("FILTERING DATASETS TO SOCIETAL BUFFER COUNTRIES (36)")
print("=" * 80)
print(f"\nTarget countries: {len(SOCIETAL_BUFFER_COUNTRIES)}")

def filter_by_country(df, country_cols=None):
    """
    Filter dataframe to include only societal buffer countries.
    Tries multiple column names and value formats.
    """
    if country_cols is None:
        # Try common country column names
        possible_cols = ['Country_Name', 'Country', 'Entity', 'Location', 'name', 
                        'Country_Code', 'Code', 'ISO3_code', 'ISO3_Code', 'geo',
                        'ISO2_code', 'ISO2_Code', 'REF_AREA', 'Reference_area']
        country_cols = [c for c in possible_cols if c in df.columns]
    
    if not country_cols:
        return df, 0, "No country column found"
    
    original_rows = len(df)
    
    # Try each column
    for col in country_cols:
        unique_vals = set(df[col].dropna().unique())
        
        # Check if it's country names
        name_matches = unique_vals & ALL_COUNTRY_VARIANTS
        if name_matches:
            filtered = df[df[col].isin(ALL_COUNTRY_VARIANTS)]
            if len(filtered) > 0:
                return filtered, len(filtered), f"Filtered by {col} (names)"
        
        # Check if it's ISO3 codes
        iso3_matches = unique_vals & ISO3_CODES
        if iso3_matches:
            filtered = df[df[col].isin(ISO3_CODES)]
            if len(filtered) > 0:
                return filtered, len(filtered), f"Filtered by {col} (ISO3)"
        
        # Check if it's ISO2 codes
        iso2_matches = unique_vals & ISO2_CODES
        if iso2_matches:
            filtered = df[df[col].isin(ISO2_CODES)]
            if len(filtered) > 0:
                return filtered, len(filtered), f"Filtered by {col} (ISO2)"
    
    return df, 0, "No matching countries found"

# ============================================================================
# FILTER EACH DATASET
# ============================================================================

results = []

# 1. Maddison GDP
print("\n" + "-" * 60)
print("📄 maddison_gdp_clean.csv")
df = pd.read_csv(INPUT_DIR / "maddison_gdp_clean.csv")
original = len(df)
filtered, count, method = filter_by_country(df)
if count > 0:
    filtered.to_csv(OUTPUT_DIR / "maddison_gdp.csv", index=False)
    print(f"   {method}: {original:,} → {count:,} rows")
    print(f"   Countries: {filtered['Entity'].nunique() if 'Entity' in filtered.columns else 'N/A'}")
    results.append(("maddison_gdp.csv", original, count))
else:
    print(f"   ⚠️ {method}")

# 2. Maddison Population (wide format - needs special handling)
print("\n" + "-" * 60)
print("📄 maddison_population_clean.csv")
df = pd.read_csv(INPUT_DIR / "maddison_population_clean.csv")
original = len(df)
# This file has 'name' column for country names
filtered = df[df['name'].isin(ALL_COUNTRY_VARIANTS)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "maddison_population.csv", index=False)
    print(f"   Filtered by name: {original:,} → {len(filtered):,} rows")
    print(f"   Countries: {filtered['name'].nunique()}")
    results.append(("maddison_population.csv", original, len(filtered)))
else:
    print(f"   ⚠️ No matching countries")

# 3. OECD WellBeing
print("\n" + "-" * 60)
print("📄 oecd_wellbeing_clean.csv")
df = pd.read_csv(INPUT_DIR / "oecd_wellbeing_clean.csv", low_memory=False)
original = len(df)
# Check what countries are in this dataset
if 'Reference_area' in df.columns:
    available = set(df['Reference_area'].unique())
    matches = available & ALL_COUNTRY_VARIANTS
    if matches:
        filtered = df[df['Reference_area'].isin(ALL_COUNTRY_VARIANTS)]
        filtered.to_csv(OUTPUT_DIR / "oecd_wellbeing.csv", index=False)
        print(f"   Filtered by Reference_area: {original:,} → {len(filtered):,} rows")
        results.append(("oecd_wellbeing.csv", original, len(filtered)))
    else:
        print(f"   ⚠️ No societal buffer countries in OECD data (expected - OECD = high income)")
        print(f"   Available: {list(available)[:10]}...")
else:
    print(f"   ⚠️ No country column found")

# 4. WDI Data (main - large file)
print("\n" + "-" * 60)
print("📄 wdi_data_clean.csv (main WDI data)")
df = pd.read_csv(INPUT_DIR / "wdi_data_clean.csv", low_memory=False)
original = len(df)
# Filter by Country_Name or Country_Code
filtered = df[df['Country_Name'].isin(ALL_COUNTRY_VARIANTS) | df['Country_Code'].isin(ISO3_CODES)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "wdi_data.csv", index=False)
    print(f"   Filtered: {original:,} → {len(filtered):,} rows")
    print(f"   Countries: {filtered['Country_Name'].nunique()}")
    results.append(("wdi_data.csv", original, len(filtered)))
else:
    print(f"   ⚠️ No matching countries")

# 5. WDI Country Metadata
print("\n" + "-" * 60)
print("📄 wdi_country_metadata_clean.csv")
df = pd.read_csv(INPUT_DIR / "wdi_country_metadata_clean.csv")
original = len(df)
filtered = df[df['Country_Code'].isin(ISO3_CODES)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "wdi_country_metadata.csv", index=False)
    print(f"   Filtered: {original:,} → {len(filtered):,} rows")
    results.append(("wdi_country_metadata.csv", original, len(filtered)))

# 6. WDI Series Metadata (keep all - it's indicator definitions)
print("\n" + "-" * 60)
print("📄 wdi_series_metadata_clean.csv")
df = pd.read_csv(INPUT_DIR / "wdi_series_metadata_clean.csv")
df.to_csv(OUTPUT_DIR / "wdi_series_metadata.csv", index=False)
print(f"   Copied all {len(df):,} rows (indicator definitions - no country filter)")
results.append(("wdi_series_metadata.csv", len(df), len(df)))

# 7. WDI Country-Series
print("\n" + "-" * 60)
print("📄 wdi_country_series_clean.csv")
df = pd.read_csv(INPUT_DIR / "wdi_country_series_clean.csv")
original = len(df)
filtered = df[df['CountryCode'].isin(ISO3_CODES)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "wdi_country_series.csv", index=False)
    print(f"   Filtered: {original:,} → {len(filtered):,} rows")
    results.append(("wdi_country_series.csv", original, len(filtered)))

# 8. WDI Series-Time (keep all - time metadata)
print("\n" + "-" * 60)
print("📄 wdi_series_time_clean.csv")
df = pd.read_csv(INPUT_DIR / "wdi_series_time_clean.csv")
df.to_csv(OUTPUT_DIR / "wdi_series_time.csv", index=False)
print(f"   Copied all {len(df):,} rows (time metadata - no country filter)")
results.append(("wdi_series_time.csv", len(df), len(df)))

# 9. WDI Footnote
print("\n" + "-" * 60)
print("📄 wdi_footnote_clean.csv")
df = pd.read_csv(INPUT_DIR / "wdi_footnote_clean.csv", low_memory=False)
original = len(df)
filtered = df[df['CountryCode'].isin(ISO3_CODES)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "wdi_footnote.csv", index=False)
    print(f"   Filtered: {original:,} → {len(filtered):,} rows")
    results.append(("wdi_footnote.csv", original, len(filtered)))

# 10. WHO Suicide Rate
print("\n" + "-" * 60)
print("📄 who_suicide_rate_clean.csv")
df = pd.read_csv(INPUT_DIR / "who_suicide_rate_clean.csv")
original = len(df)
filtered = df[df['Entity'].isin(ALL_COUNTRY_VARIANTS) | df['Code'].isin(ISO3_CODES)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "who_suicide_rate.csv", index=False)
    print(f"   Filtered: {original:,} → {len(filtered):,} rows")
    print(f"   Countries: {filtered['Entity'].nunique()}")
    results.append(("who_suicide_rate.csv", original, len(filtered)))

# 11. WPP Demographics
print("\n" + "-" * 60)
print("📄 wpp_demographics_clean.csv")
df = pd.read_csv(INPUT_DIR / "wpp_demographics_clean.csv", low_memory=False)
original = len(df)
# Try Location column first, then ISO3
filtered = df[df['Location'].isin(ALL_COUNTRY_VARIANTS) | df['ISO3_code'].isin(ISO3_CODES)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "wpp_demographics.csv", index=False)
    print(f"   Filtered: {original:,} → {len(filtered):,} rows")
    print(f"   Countries: {filtered['Location'].nunique()}")
    results.append(("wpp_demographics.csv", original, len(filtered)))

# 12. WUP Urbanization
print("\n" + "-" * 60)
print("📄 wup_urbanization_clean.csv")
df = pd.read_csv(INPUT_DIR / "wup_urbanization_clean.csv", low_memory=False)
original = len(df)
filtered = df[df['Location'].isin(ALL_COUNTRY_VARIANTS) | df['ISO3_Code'].isin(ISO3_CODES)]
if len(filtered) > 0:
    filtered.to_csv(OUTPUT_DIR / "wup_urbanization.csv", index=False)
    print(f"   Filtered: {original:,} → {len(filtered):,} rows")
    print(f"   Countries: {filtered['Location'].nunique()}")
    results.append(("wup_urbanization.csv", original, len(filtered)))

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("FILTERING SUMMARY")
print("=" * 80)

print(f"\n{'File':<35} {'Original':>12} {'Filtered':>12} {'Reduction':>12}")
print("-" * 75)

total_original = 0
total_filtered = 0

for filename, orig, filt in results:
    reduction = (1 - filt/orig) * 100 if orig > 0 else 0
    print(f"{filename:<35} {orig:>12,} {filt:>12,} {reduction:>11.1f}%")
    total_original += orig
    total_filtered += filt

print("-" * 75)
print(f"{'TOTAL':<35} {total_original:>12,} {total_filtered:>12,} {(1-total_filtered/total_original)*100:>11.1f}%")

print(f"\n✅ Filtered datasets saved to: /societal_buffer_v2/")
print(f"   Total files: {len(results)}")

# Verify countries captured
print("\n" + "=" * 80)
print("COUNTRIES CAPTURED")
print("=" * 80)

# Check WDI data for captured countries
wdi_filtered = pd.read_csv(OUTPUT_DIR / "wdi_data.csv", usecols=['Country_Name'])
captured = set(wdi_filtered['Country_Name'].unique())
expected = SOCIETAL_BUFFER_COUNTRIES
found = captured & expected
missing = expected - captured

print(f"\nExpected: {len(expected)} countries")
print(f"Found in WDI: {len(found)} countries")
if missing:
    print(f"Missing: {missing}")
else:
    print("✓ All 36 countries captured!")
