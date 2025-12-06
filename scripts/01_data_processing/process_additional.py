import pandas as pd
import numpy as np

print("Processing Household Debt data...")

# Read the debt file
df_debt = pd.read_csv('PCA/output/debt_household.csv')

# Filter for the debt measure and annual/quarterly data
df_debt = df_debt[df_debt['MEASURE'] == 'LES1M_FD4'].copy()

# Convert time period and OBS_VALUE to numeric
df_debt['OBS_VALUE'] = pd.to_numeric(df_debt['OBS_VALUE'], errors='coerce')

# Extract year from TIME_PERIOD (handle both quarterly and annual formats)
df_debt['Year'] = df_debt['TIME_PERIOD'].str[:4].astype(int)

# Filter 2020-2025 and apply exponential recency weighting
df_debt = df_debt[(df_debt['Year'] >= 2020) & (df_debt['Year'] <= 2025)]

# Apply weights: 2023-2025 = 4x, 2022 = 2x, 2020-2021 = 1x
year_weights = {2025: 4, 2024: 4, 2023: 4, 2022: 2, 2021: 1, 2020: 1}
df_debt['Weight'] = df_debt['Year'].map(year_weights).fillna(1)

# Group by country and take weighted mean
def weighted_mean(group):
    return np.average(group['OBS_VALUE'].dropna(), weights=group.loc[group['OBS_VALUE'].notna(), 'Weight'])

debt_agg = df_debt.groupby('REF_AREA').apply(
    lambda g: weighted_mean(g) if len(g['OBS_VALUE'].dropna()) > 0 else np.nan
).reset_index(name='Household_Debt_to_Income')
debt_agg.columns = ['ISO3', 'Household_Debt_to_Income']

print(f"\nCountries with debt data: {len(debt_agg)}")

# Show key countries
print("\nHousehold Debt (% of disposable income):")
print("=" * 60)
key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'JPN', 'ITA', 'ESP']
sample = debt_agg[debt_agg['ISO3'].isin(key)].sort_values('Household_Debt_to_Income', ascending=False)
print(sample.to_string(index=False))

# Merge with wealth data
wealth_df = pd.read_csv('PCA/output/wealth_inequality.csv')

# Merge debt + wealth
combined = debt_agg.merge(wealth_df, on='ISO3', how='outer')

# Read existing house affordability
house_df = pd.read_csv('PCA/output/additional_indicators.csv')[['ISO3', 'House_Price_to_Income']].dropna()

# Merge all three
final = house_df.merge(combined, on='ISO3', how='outer')

# Save
final.to_csv('PCA/output/additional_indicators.csv', index=False)
print(f"\nSaved combined data to PCA/output/additional_indicators.csv")
print(f"Total countries: {len(final)}")
