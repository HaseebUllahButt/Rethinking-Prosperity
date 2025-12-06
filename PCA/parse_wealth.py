import pandas as pd
import re
import pycountry

print("Parsing Wealth Inequality (Top 10% Share) data...")

# Read the WID file
df = pd.read_csv('PCA/no/Data_WID_top_10_wealth.csv', sep=';', skiprows=1)

# Filter for p90p100 (top 10%)
df_top10 = df[df['Percentile '] == 'p90p100'].copy()

# Convert year to numeric and filter 2010-2023
df_top10['Year '] = pd.to_numeric(df_top10['Year '], errors='coerce')
df_top10 = df_top10[(df_top10['Year '] >= 2010) & (df_top10['Year '] <= 2023)]

print(f"Years covered: {df_top10['Year '].min():.0f}-{df_top10['Year '].max():.0f}")
print(f"Total data points: {len(df_top10)}")

# Extract country data from columns
wealth_data = []

for col in df_top10.columns:
    if 'shweal_z_' in col:
        # Extract the first line which contains shweal_z_XX
        first_line = col.split('\n')[0]
        # Extract code after shweal_z_
        code = first_line.replace('shweal_z_', '').strip()
        
        # Convert 2-letter to 3-letter ISO code if needed
        iso3 = code
        if len(code) == 2:
            try:
                country = pycountry.countries.get(alpha_2=code)
                if country:
                    iso3 = country.alpha_3
            except:
                pass
        
        # Get mean value across years
        values = pd.to_numeric(df_top10[col], errors='coerce')
        mean_value = values.mean()
        
        if not pd.isna(mean_value) and len(iso3) <= 3:  # Valid ISO codes are 2-3 letters
            # Convert to percentage (data is in 0-1 range)
            wealth_pct = mean_value * 100
            wealth_data.append({
                'ISO3': iso3,
                'Wealth_Top10_Share': wealth_pct
            })

wealth_df = pd.DataFrame(wealth_data)

print(f"\nSuccessfully extracted data for {len(wealth_df)} countries")

# Show sample for key countries
print("\nWealth concentration in key countries (Top 10% share %):")
print("=" * 60)
key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'IND', 'CHN', 'JPN', 'ITA', 'ESP']
sample = wealth_df[wealth_df['ISO3'].isin(key)].sort_values('Wealth_Top10_Share', ascending=False)
print(sample.to_string(index=False))

# Save
wealth_df.to_csv('PCA/output/wealth_inequality.csv', index=False)
print(f"\nSaved to PCA/output/wealth_inequality.csv")
