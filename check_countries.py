import pandas as pd

oecd_path = '/home/haseeb/Downloads/WDI_CSV/data/raw/OECD-WellBeing.csv'
wvs_path = '/home/haseeb/Downloads/WDI_CSV/data/raw/WVS.csv'

target_countries = {
    'POL': 'Poland', 'ISL': 'Iceland', # Group 1
    'DEU': 'Germany', 'SWE': 'Sweden', # Group 2
    'USA': 'United States', 'GBR': 'United Kingdom', # Group 3
    'IND': 'India', 'PAK': 'Pakistan', 'BGD': 'Bangladesh', # Group 4
    'CHN': 'China', 'JPN': 'Japan', 'KOR': 'Korea' # Group 5
}

print("--- OECD Countries ---")
try:
    df_oecd = pd.read_csv(oecd_path)
    oecd_countries = df_oecd['REF_AREA'].unique()
    print("Found:", [c for c in target_countries if c in oecd_countries])
    print("Missing:", [c for c in target_countries if c not in oecd_countries])
except Exception as e:
    print(e)

print("\n--- WVS Countries ---")
try:
    # WVS usually uses numeric codes or specific country codes. 
    # Let's read a few rows and see if there's a country column.
    # Based on previous `inspect_data.py`, headers include 'B_COUNTRY_ALPHA' or similar? 
    # Actually previous output showed 'A_YEAR', 'Cow_Alpha', 'C_COW_NUM', 'B_COUNTRY_ALPHA' are common WVS identifiers.
    # Let's check the first few columns.
    df_wvs = pd.read_csv(wvs_path, nrows=5)
    print("Columns:", df_wvs.columns[:10])
    
    # If 'B_COUNTRY_ALPHA' exists, let's check unique values
    if 'B_COUNTRY_ALPHA' in df_wvs.columns:
        df_wvs_all = pd.read_csv(wvs_path, usecols=['B_COUNTRY_ALPHA'])
        wvs_countries = df_wvs_all['B_COUNTRY_ALPHA'].unique()
        print("Found:", [c for c in target_countries if c in wvs_countries])
        print("Missing:", [c for c in target_countries if c not in wvs_countries])
except Exception as e:
    print(e)
