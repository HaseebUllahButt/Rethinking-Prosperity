import pandas as pd
import numpy as np

# -----------------------------------------------------------------------------
# CONFIGURATION
# -----------------------------------------------------------------------------

# -----------------------------------------------------------------------------
# CONFIGURATION
# -----------------------------------------------------------------------------
RAW_WDI_PATH = "data/raw/WDI/WDICSV.csv"
OUTPUT_PATH = "scripts/data/wdi_extra_timeseries.csv"

# Indicators to Extract
INDICATORS = {
    "SP.DYN.LE00.IN": "Life_Expectancy",
    "SE.ADT.LITR.ZS": "Literacy_Rate",
    "SH.MED.PHYS.ZS": "Physicians_Per_1000",
    "SH.MED.BEDS.ZS": "Hospital_Beds_Per_1000",
    "SP.DYN.IMRT.IN": "Infant_Mortality_Rate",
    "SH.XPD.CHEX.PC.CD": "Health_Exp_Per_Capita"
}

def extract_indicators():
    print("Loading raw WDI data (chunked)...")
    
    chunks = []
    chunk_size = 50000
    
    # Process chunks
    for chunk in pd.read_csv(RAW_WDI_PATH, chunksize=chunk_size):
        # Filter rows where Indicator Code is in our target list
        filtered = chunk[chunk['Indicator Code'].isin(INDICATORS.keys())]
        
        if not filtered.empty:
            chunks.append(filtered)
            
    if not chunks:
        print("No data found for headers!")
        return

    print("Concatenating filtered chunks...")
    df = pd.concat(chunks)
    
    # Melt to long format (Country Code, Indicator Code, Year)
    id_vars = ['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code']
    value_vars = [c for c in df.columns if c.isdigit()]
    
    print("Melting to long format...")
    df_long = df.melt(id_vars=id_vars, value_vars=value_vars, 
                      var_name="Year", value_name="Value")
    
    df_long['Year'] = df_long['Year'].astype(int)
    
    # Pivot to Wide (Years as rows, metrics as columns)
    print("Pivoting to wide format...")
    wide_df = df_long.pivot_table(
        index=['Country Code', 'Year'],
        columns='Indicator Code',
        values='Value'
    ).reset_index()
    
    # Rename columns
    wide_df = wide_df.rename(columns=INDICATORS)
    wide_df = wide_df.rename(columns={'Country Code': 'ISO3'})
    
    print(f"Extraction complete. Found data for {len(wide_df)} country-years.")
    print(wide_df.head())
    
    # Ensure directory exists
    import os
    os.makedirs("scripts/data", exist_ok=True)
    
    wide_df.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    extract_indicators()
