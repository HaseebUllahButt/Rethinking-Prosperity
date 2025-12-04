import pandas as pd

wvs_path = '/home/haseeb/Downloads/WDI_CSV/data/raw/WVS.csv'

target_countries = {
    'POL', 'ISL', 'DEU', 'SWE', 'USA', 'GBR', 'IND', 'PAK', 'BGD', 'CHN', 'JPN', 'KOR'
}

print("--- WVS Countries ---")
try:
    # Read unique countries
    df_wvs = pd.read_csv(wvs_path, usecols=['COUNTRY_ALPHA'])
    wvs_countries = set(df_wvs['COUNTRY_ALPHA'].unique())
    
    print("Found:", target_countries.intersection(wvs_countries))
    print("Missing:", target_countries - wvs_countries)
    
except Exception as e:
    print(f"Error reading WVS countries: {e}")

print("\n--- WVS Family Variables ---")
try:
    # Read headers only
    df_headers = pd.read_csv(wvs_path, nrows=0)
    headers = df_headers.columns.tolist()
    
    # Search for potential family variables
    # Q1 is often 'Important in life: Family'
    # Trust variables?
    potential_vars = [h for h in headers if 'FAM' in h.upper() or 'TRUST' in h.upper() or 'Q1' in h.upper()]
    print("Potential Variables:", potential_vars[:20]) # Show first 20 matches
    
except Exception as e:
    print(f"Error reading WVS headers: {e}")
