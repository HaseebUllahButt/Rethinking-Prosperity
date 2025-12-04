import pandas as pd

wdi_path = '/home/haseeb/Downloads/WDI_CSV/data/raw/WDI/WDICSV.csv'

target_countries = [
    'POL', 'ISL', 'DEU', 'SWE', 'USA', 'GBR', 'IND', 'PAK', 'BGD', 'CHN', 'JPN', 'KOR'
]

# Vulnerable employment, Household size (if exists, checking code)
# Household size is often not in WDI standard.
# Vulnerable employment: SL.EMP.VULN.ZS
# Self-employed: SL.EMP.SELF.ZS (often proxy for informal)

vars_to_check = {
    'Vulnerable_Emp': 'SL.EMP.VULN.ZS',
    'Self_Emp': 'SL.EMP.SELF.ZS'
}

print("--- Checking WDI Availability ---")
try:
    # Read in chunks
    found_countries = {v: set() for v in vars_to_check}
    
    for chunk in pd.read_csv(wdi_path, chunksize=50000):
        mask_country = chunk['Country Code'].isin(target_countries)
        mask_var = chunk['Indicator Code'].isin(vars_to_check.values())
        
        filtered = chunk[mask_country & mask_var]
        
        if not filtered.empty:
            for _, row in filtered.iterrows():
                # Check if there is any data in recent years (e.g., > 2000)
                # Columns are years.
                recent_years = [c for c in row.index if c.isdigit() and int(c) >= 2000]
                # Check if any value is not null
                if row[recent_years].notna().any():
                    # Find which var this is
                    for k, v in vars_to_check.items():
                        if row['Indicator Code'] == v:
                            found_countries[k].add(row['Country Code'])

    for k, v in found_countries.items():
        print(f"\nVariable: {k}")
        print("Found:", v)
        print("Missing:", set(target_countries) - v)

except Exception as e:
    print(e)
