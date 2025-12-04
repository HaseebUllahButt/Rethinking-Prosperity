import pandas as pd
import numpy as np
import os

# --- Configuration ---
WDI_PATH = '/home/haseeb/Downloads/WDI_CSV/data/raw/WDI/WDICSV.csv'
OUTPUT_PATH = '/home/haseeb/Downloads/WDI_CSV/data/processed/final_dataset_global.csv'

# WDI Series Codes
VAR_HEALTH_OOP = 'SH.XPD.OOPC.CH.ZS' # Out-of-pocket exp (% of current health exp) -> ISI (Inverse)
VAR_EDU_PUB = 'SE.XPD.TOTL.GD.ZS'    # Gov exp on education (% of GDP) -> ISI
VAR_UNEMP = 'SL.UEM.TOTL.ZS'         # Unemployment (% of labor force) -> ISI (Inverse)

VAR_VULN_EMP = 'SL.EMP.VULN.ZS'      # Vulnerable employment (% of total emp) -> FCI (Social Proxy)
VAR_BEDS = 'SH.MED.BEDS.ZS'          # Hospital beds (per 1,000) -> FCI (Inverse Inst Proxy)

WDI_VARS = {
    VAR_HEALTH_OOP: 'Out_of_Pocket_Perc',
    VAR_EDU_PUB: 'Pub_Ed_Exp_GDP_Perc',
    VAR_UNEMP: 'Unemployment_Rate',
    VAR_VULN_EMP: 'Vulnerable_Emp_Perc',
    VAR_BEDS: 'Inst_Beds_per_1000'
}

MIN_YEARS_REQUIRED = 5

def load_wdi_data():
    print("Loading WDI Data...")
    try:
        chunks = []
        # Read in chunks to handle large file
        for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
            mask_indicator = chunk['Indicator Code'].isin(WDI_VARS.keys())
            filtered = chunk[mask_indicator]
            if not filtered.empty:
                chunks.append(filtered)
        
        if not chunks:
            print("No WDI data found.")
            return pd.DataFrame()

        df = pd.concat(chunks)
        
        # Melt
        id_vars = ['Country Code', 'Indicator Code', 'Country Name']
        # Focus on 1990+
        cols_to_keep = ['Country Code', 'Indicator Code', 'Country Name'] + [c for c in df.columns if c.isdigit() and int(c) >= 1990] 
        df = df[cols_to_keep]
        
        df_long = df.melt(id_vars=id_vars, var_name='Year', value_name='Value')
        df_long['Year'] = df_long['Year'].astype(int)
        
        # Pivot
        df_pivot = df_long.pivot_table(index=['Country Code', 'Country Name', 'Year'], columns='Indicator Code', values='Value').reset_index()
        
        df_pivot.rename(columns=WDI_VARS, inplace=True)
        df_pivot.rename(columns={'Country Code': 'Country_Code', 'Country Name': 'Country_Name'}, inplace=True)
        
        return df_pivot

    except Exception as e:
        print(f"Error loading WDI data: {e}")
        return pd.DataFrame()

def process_data():
    df = load_wdi_data()
    
    if df.empty:
        return

    print(f"Initial Data Shape: {df.shape}")
    print(f"Unique Countries: {df['Country_Code'].nunique()}")
    
    # Filter Countries by Data Sufficiency
    # We need countries that have at least MIN_YEARS_REQUIRED for ALL variables
    required_vars = list(WDI_VARS.values())
    
    valid_countries = []
    for country in df['Country_Code'].unique():
        country_df = df[df['Country_Code'] == country]
        # Check count of non-nulls for each var
        counts = country_df[required_vars].count()
        if (counts >= MIN_YEARS_REQUIRED).all():
            valid_countries.append(country)
            
    print(f"Countries with sufficient data: {len(valid_countries)}")
    
    df = df[df['Country_Code'].isin(valid_countries)].copy()
    
    # Sort
    df.sort_values(by=['Country_Code', 'Year'], inplace=True)
    
    # Interpolation
    print("Interpolating missing values...")
    # Group by country to interpolate
    df[required_vars] = df.groupby('Country_Code')[required_vars].transform(
        lambda x: x.interpolate(method='linear', limit_direction='both')
    )
    
    # Winsorization (Global)
    print("Winsorizing outliers...")
    for col in required_vars:
        lower = df[col].quantile(0.01)
        upper = df[col].quantile(0.99)
        df[col] = np.clip(df[col], lower, upper)
        
    # Drop rows with remaining NaNs (e.g. if a country had 5 years of data but gaps couldn't be filled or ends were missing)
    # Actually interpolate limit_direction='both' should fill ends if there is at least one value.
    # But let's be safe.
    df.dropna(subset=required_vars, inplace=True)
    
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved processed global data to {OUTPUT_PATH}")
    print(f"Final Shape: {df.shape}")
    print(f"Final Country Count: {df['Country_Code'].nunique()}")

if __name__ == "__main__":
    process_data()
