import pandas as pd
import numpy as np
import os
import sys

# Setup paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_PATH = os.path.join(BASE_DIR, '..', 'data', 'raw', 'WVS.csv')
FILTERED_VARS_PATH = os.path.join(BASE_DIR, 'data', 'filtered_wvs_variables.csv')
PCA_CLASS_PATH = os.path.join(BASE_DIR, '..', 'data', 'processed', 'PCA', 'country_classification_refined.csv')
OUTPUT_PATH = os.path.join(BASE_DIR, 'data', 'wvs_subset.csv')

def get_target_countries():
    """Load target countries from PCA classification file."""
    default_countries = {
        # Original set
        'POL', 'ISL', 'DEU', 'SWE', 'USA', 'GBR', 'IND', 'PAK', 'BGD', 'CHN', 'JPN', 'KOR',
        # Nordics
        'NOR', 'DNK', 'FIN', 
        # Major Western
        'AUS', 'CAN', 'IRL', 'FRA', 'ITA', 'ESP', 'NLD', 'CHE', 'NZL',
        # Major Global
        'GEO', 'BRA', 'RUS', 'MEX', 'ZAF', 'TUR', 'IDN', 'SGP', 'ARG', 'CHL'
    }
    
    if os.path.exists(PCA_CLASS_PATH):
        try:
            df_pca = pd.read_csv(PCA_CLASS_PATH)
            if 'ISO3' in df_pca.columns:
                pca_countries = set(df_pca['ISO3'].unique())
                print(f"Loaded {len(pca_countries)} countries from PCA classification.")
                return pca_countries.union(default_countries)
            else:
                print("Warning: 'ISO3' column not found in PCA classification file.")
        except Exception as e:
            print(f"Error reading PCA classification file: {e}")
    else:
        print(f"Warning: PCA classification file not found at {PCA_CLASS_PATH}")
    
    print("Using default country list.")
    return default_countries

# Target countries (ISO3 codes)
TARGET_COUNTRIES = get_target_countries()

# Essential columns to always keep
ESSENTIAL_COLS = [
    'COUNTRY_ALPHA', # Country Code (ISO 3166-1 alpha-3)
    'S002VS',        # EVS/WVS wave
    'S020',          # Year of survey
    'S003',          # Country Code (ISO 3166-1 numeric)
    'COW_ALPHA',     # Correlates of War (alpha)
    'COW_NUM'        # Correlates of War (numeric)
]

def extract_subset():
    print(f"Starting WVS extraction...")
    print(f"Raw data: {RAW_DATA_PATH}")
    print(f"Output: {OUTPUT_PATH}")
    
    # 1. Load variable list
    if not os.path.exists(FILTERED_VARS_PATH):
        print(f"Error: Filtered variables file not found at {FILTERED_VARS_PATH}")
        return
    
    df_vars = pd.read_csv(FILTERED_VARS_PATH)
    variable_codes = df_vars['code'].tolist()
    print(f"Loaded {len(variable_codes)} variable codes to extract.")
    
    # Combine essential cols and variable codes
    # Use set to avoid duplicates
    cols_to_keep = set(ESSENTIAL_COLS + variable_codes)
    
    # 2. Process raw file in chunks
    chunk_size = 50000
    chunks = []
    total_rows = 0
    
    if not os.path.exists(RAW_DATA_PATH):
        print(f"Error: Raw WVS file not found at {RAW_DATA_PATH}")
        return

    print("Processing file in chunks...")
    try:
        # First, read just the header to validate columns
        header = pd.read_csv(RAW_DATA_PATH, nrows=0).columns.tolist()
        
        # Filter cols_to_keep to only those that actually exist in the raw file
        valid_cols = [c for c in cols_to_keep if c in header]
        missing_cols = cols_to_keep - set(valid_cols)
        
        if missing_cols:
            print(f"Warning: {len(missing_cols)} requested columns not found in raw data.")
            # print(f"Missing: {missing_cols}")
            
        print(f"Extracting {len(valid_cols)} columns.")

        # Iterate through chunks
        for i, chunk in enumerate(pd.read_csv(RAW_DATA_PATH, usecols=valid_cols, chunksize=chunk_size)):
            # Filter by country
            if 'COUNTRY_ALPHA' in chunk.columns:
                filtered_chunk = chunk[chunk['COUNTRY_ALPHA'].isin(TARGET_COUNTRIES)]
            else:
                print("Warning: COUNTRY_ALPHA column missing, cannot filter by country. Keeping all rows.")
                filtered_chunk = chunk
            
            if not filtered_chunk.empty:
                chunks.append(filtered_chunk)
                total_rows += len(filtered_chunk)
                print(f"  Chunk {i+1}: Found {len(filtered_chunk)} rows (Total: {total_rows})")
            else:
                print(f"  Chunk {i+1}: No matching rows.")
                
    except Exception as e:
        print(f"Error processing file: {e}")
        return

    # 3. Concatenate and Save
    if chunks:
        print("Concatenating chunks...")
        final_df = pd.concat(chunks, ignore_index=True)
        
        print(f"Saving {len(final_df)} rows and {len(final_df.columns)} columns to {OUTPUT_PATH}...")
        final_df.to_csv(OUTPUT_PATH, index=False)
        print("Done!")
    else:
        print("No data found matching the criteria.")

if __name__ == "__main__":
    extract_subset()
