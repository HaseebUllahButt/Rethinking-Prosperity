import pandas as pd
import numpy as np

print("Processing Developmental Strain Indicators...")

# 1. Process Fertility Rate
print("\n1. Processing Fertility Rate...")
df_fert = pd.read_csv('PCA/no/FertilityOECD.csv', skiprows=4)  # Skip WDI metadata

# Check if it's WDI format (Country Name, Country Code, Indicator Name, etc)
if 'Country Code' in df_fert.columns:
    # WDI format - need to melt years
    year_cols = [str(y) for y in range(2020, 2024)]
    df_fert_long = df_fert.melt(id_vars=['Country Code'], value_vars=year_cols, 
                                  var_name='Year', value_name='Value')
    df_fert_long['Year'] = pd.to_numeric(df_fert_long['Year'])
else:
    # OECD SDMX format
    fert_filtered = df_fert[df_fert['UNIT_MEASURE'] == 'CHD_WMN'].copy()
    df_fert_long = fert_filtered.rename(columns={'REF_AREA': 'Country Code', 
                                                   'TIME_PERIOD': 'Year',
                                                   'OBS_VALUE': 'Value'})
    df_fert_long['Year'] = pd.to_numeric(df_fert_long['Year'], errors='coerce')

# Filter to 2020-2023
df_fert_long = df_fert_long[(df_fert_long['Year'] >= 2020) & (df_fert_long['Year'] <= 2023)]

# Apply exponential recency weighting
year_weights = {2023: 4, 2022: 2, 2021: 1, 2020: 1}
df_fert_long['Weight'] = df_fert_long['Year'].map(year_weights).fillna(1)

# Weighted mean by country
def weighted_mean(group):
    vals = group['Value'].dropna()
    if len(vals) == 0:
        return np.nan
    weights = group.loc[group['Value'].notna(), 'Weight']
    return np.average(vals, weights=weights)

fert_agg = df_fert_long.groupby('Country Code').apply(
    lambda g: weighted_mean(g)
).reset_index(name='Fertility_Rate')
fert_agg.columns = ['ISO3', 'Fertility_Rate']

print(f"Fertility data: {len(fert_agg)} countries")

# 2. Process Work Hours
print("\n2. Processing Average Work Hours...")
df_hours = pd.read_csv('PCA/no/AvgHoursWorkedOECD.csv')

# Filter for annual hours worked
hours_filtered = df_hours[df_hours['UNIT_MEASURE'] == 'H_Y_PS'].copy()

# Extract year and filter to 2020-2023
hours_filtered['Year'] = pd.to_numeric(hours_filtered['TIME_PERIOD'], errors='coerce')
hours_filtered = hours_filtered[(hours_filtered['Year'] >= 2020) & (hours_filtered['Year'] <= 2023)]

# Apply exponential recency weighting
hours_filtered['Weight'] = hours_filtered['Year'].map(year_weights).fillna(1)
hours_filtered['Value'] = hours_filtered['OBS_VALUE']  # Rename for consistency

# Weighted mean by country (reuse same function)
hours_agg = hours_filtered.groupby('REF_AREA').apply(
    lambda g: weighted_mean(g)
).reset_index(name='Work_Hours_Annual')
hours_agg.columns = ['ISO3', 'Work_Hours_Annual']

print(f"Work hours data: {len(hours_agg)} countries")

# 3. Merge with existing data
print("\n3. Merging developmental strain indicators...")
merged = fert_agg.merge(hours_agg, on='ISO3', how='outer')

# Show key countries
print("\nKey Countries - Developmental Strain Indicators:")
print("=" * 70)
print(f"{'Country':<10} {'Fertility Rate':>15} {'Work Hours/Year':>18}")
print("=" * 70)

key = ['JPN', 'KOR', 'SWE', 'DEU', 'ITA', 'ESP', 'CHN', 'USA', 'GBR']
for iso in key:
    row = merged[merged['ISO3'] == iso]
    if not row.empty:
        fert = row['Fertility_Rate'].values[0]
        hours = row['Work_Hours_Annual'].values[0]
        print(f"{iso:<10} {fert:>15.2f} {hours:>18.1f}")

# Save
merged.to_csv('PCA/output/developmental_strain.csv', index=False)
print(f"\nSaved to PCA/output/developmental_strain.csv")

print("\n" + "=" * 70)
print("INTERPRETATION:")
print("=" * 70)
print("Developmental Strain = Low Fertility + High Work Hours")
print("- Japan: 1.3 TFR + ~1,600 hrs = Compressed development stress")
print("- Korea: 0.8 TFR + ~1,900 hrs = EXTREME compressed stress")
print("- Sweden: 1.7 TFR + ~1,450 hrs = Sustainable Nordic model")
