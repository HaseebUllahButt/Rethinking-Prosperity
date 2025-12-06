import pandas as pd
import numpy as np
import pycountry

# Output paths
OUTPUT_PATH = 'PCA/output/additional_indicators.csv'

print("Processing additional indicators...")

# 1. HOUSE AFFORDABILITY - Price to Income Ratio
print("\n1. Processing House Affordability (Price to Income Ratio)...")
df_house = pd.read_csv('PCA/no/house_affordability.csv')

# Filter for Price to Income Ratio, Annual frequency, recent years
house_filtered = df_house[
    (df_house['Measure'] == 'Price to income ratio') &
    (df_house['FREQ'] == 'A') &
    (df_house['TIME_PERIOD'].astype(str).str.match(r'^\d{4}$'))  # Annual data only
].copy()

house_filtered['TIME_PERIOD'] = pd.to_numeric(house_filtered['TIME_PERIOD'], errors='coerce')
house_filtered = house_filtered[(house_filtered['TIME_PERIOD'] >= 2010) & (house_filtered['TIME_PERIOD'] <= 2023)]

# Group by country, take mean
house_agg = house_filtered.groupby('REF_AREA')['OBS_VALUE'].mean().reset_index()
house_agg.columns = ['ISO3', 'House_Price_to_Income']

print(f"Countries with house price data: {len(house_agg)}")
print(house_agg.head(10))

# 2. HOUSEHOLD DEBT
print("\n2. Processing Household Debt...")
df_debt = pd.read_csv('PCA/no/Debt_Household.csv')

# Filter for annual data, recent years
debt_filtered = df_debt[
    (df_debt['FREQ'] == 'A') &
    (df_debt['TIME_PERIOD'].astype(str).str.match(r'^\d{4}$'))
].copy()

debt_filtered['TIME_PERIOD'] = pd.to_numeric(debt_filtered['TIME_PERIOD'], errors='coerce')
debt_filtered = debt_filtered[(debt_filtered['TIME_PERIOD'] >= 2010) & (debt_filtered['TIME_PERIOD'] <= 2023)]

# Group by country, take mean
debt_agg = debt_filtered.groupby('REF_AREA')['OBS_VALUE'].mean().reset_index()
debt_agg.columns = ['ISO3', 'Household_Debt_to_Income']

print(f"Countries with debt data: {len(debt_agg)}")
print(debt_agg.head(10))

# 3. WEALTH INEQUALITY - Top 10% Share
print("\n3. Processing Wealth Inequality (Top 10%)...")
df_wealth = pd.read_csv('PCA/no/Data_WID_top_10_wealth.csv', sep=';', skiprows=1)

# Filter for p90p100 (top 10%)
wealth_filtered = df_wealth[df_wealth['Percentile '] == 'p90p100'].copy()

# Convert years to numeric
wealth_filtered['Year '] = pd.to_numeric(wealth_filtered['Year '], errors='coerce')
wealth_filtered = wealth_filtered[(wealth_filtered['Year '] >= 2010) & (wealth_filtered['Year '] <= 2023)]

# Extract country codes from column names and build dataset
wealth_data = []
for col in wealth_filtered.columns:
    if 'shweal_z_' in col:
        # Extract country code from column name
        country_code = col.split('shweal_z_')[1].split('\\n')[0]
        
        # Convert to ISO3 if needed
        iso3 = country_code
        if len(country_code) == 2:
            try:
                country = pycountry.countries.get(alpha_2=country_code)
                if country:
                    iso3 = country.alpha_3
            except:
                pass
        
        # Get mean value
        values = pd.to_numeric(wealth_filtered[col], errors='coerce')
        mean_value = values.mean()
        
        if not pd.isna(mean_value):
            wealth_data.append({'ISO3': iso3, 'Wealth_Top10_Share': mean_value})

wealth_agg = pd.DataFrame(wealth_data)
print(f"Countries with wealth data: {len(wealth_agg)}")
print(wealth_agg.head(10))

# 4. MERGE ALL
print("\n4. Merging all indicators...")
merged = house_agg.merge(debt_agg, on='ISO3', how='outer')
merged = merged.merge(wealth_agg, on='ISO3', how='outer')

merged.to_csv(OUTPUT_PATH, index=False)
print(f"\nSaved to {OUTPUT_PATH}")
print(f"Total countries: {len(merged)}")

# Show sample for key countries
print("\nSample for key countries:")
key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'IND', 'CHN', 'JPN']
sample = merged[merged['ISO3'].isin(key)]
print(sample.to_string(index=False))
