#!/usr/bin/env python3
"""
World Inequality Database (WID) Data Processor

Processes the massive WID database (5.7 GB, 849 files) to extract key
inequality metrics for selected countries.

Strategy:
- Don't load entire database (too large)
- Select key countries (G20, OECD, regional representatives)
- Extract key metrics (Gini, top wealth shares, bottom 50%)
- Save to manageable processed files
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

print("=" * 70)
print("WID Data Processor - World Inequality Database")
print("=" * 70)
print()

# Paths
RAW_WID = Path('../data/raw/wid_all_data')
OUTPUT_DIR = Path('data')
OUTPUT_DIR.mkdir(exist_ok=True)

# Key countries to analyze (manageable subset)
KEY_COUNTRIES = [
    # G7
    'US', 'GB', 'FR', 'DE', 'IT', 'CA', 'JP',
    # BRICS
    'BR', 'RU', 'IN', 'CN', 'ZA',
    # Other major economies
    'AU', 'KR', 'MX', 'ES', 'SE', 'NO', 'DK', 'FI',
    # Regional representatives
    'PK', 'BD', 'ID', 'NG', 'EG', 'AR', 'CL', 'TR'
]

print(f"📊 Processing WID data for {len(KEY_COUNTRIES)} countries")
print(f"📁 Raw data location: {RAW_WID}")
print()

# Step 1: Load country metadata
print("1️⃣  Loading country metadata...")
countries_file = RAW_WID / 'WID_countries.csv'
if countries_file.exists():
    countries_df = pd.read_csv(countries_file)
    print(f"   ✅ Loaded {len(countries_df)} country codes")
    countries_df.to_csv(OUTPUT_DIR / 'WID_countries.csv', index=False)
else:
    print("   ⚠️  Country metadata not found")
    countries_df = None

print()

# Step 2: Process selected countries
print("2️⃣  Processing country data files...")

all_data = []
countries_processed = 0

for country_code in KEY_COUNTRIES:
    data_file = RAW_WID / f'WID_data_{country_code}.csv'
    
    if not data_file.exists():
        print(f"   ⚠️  {country_code}: Data file not found")
        continue
    
    try:
        # Load country data
        df = pd.read_csv(data_file)
        
        # Filter for key inequality metrics
        # Common WID variable codes:
        # sptinc = pre-tax income share
        # sdiinc = post-tax income share  
        # shweal = wealth share
        # gini = Gini coefficient
        
        # Keep only relevant variables
        if 'variable' in df.columns:
            df_filtered = df[df['variable'].str.contains('gini|p90p100|p99p100|p0p50', 
                                                          case=False, na=False)]
        else:
            df_filtered = df  # Keep all if no variable column
        
        df_filtered['country'] = country_code
        all_data.append(df_filtered)
        
        countries_processed += 1
        print(f"   ✅ {country_code}: Processed {len(df_filtered)} records")
        
    except Exception as e:
        print(f"   ❌ {country_code}: Error - {str(e)[:50]}")

print()
print(f"   📊 Successfully processed {countries_processed}/{len(KEY_COUNTRIES)} countries")
print()

# Step 3: Combine and save
if all_data:
    print("3️⃣  Combining and saving data...")
    
    combined_df = pd.concat(all_data, ignore_index=True)
    
    # Save full combined dataset
    output_file = OUTPUT_DIR / 'inequality_timeseries.csv'
    combined_df.to_csv(output_file, index=False)
    print(f"   ✅ Saved: {output_file}")
    print(f"   📊 Size: {len(combined_df):,} rows, {combined_df.memory_usage(deep=True).sum() / 1024**2:.1f} MB")
    
    # Create summary by country
    if 'year' in combined_df.columns and 'value' in combined_df.columns:
        summary = combined_df.groupby('country').agg({
            'year': ['min', 'max', 'count'],
            'value': ['mean', 'std']
        }).round(2)
        summary.to_csv(OUTPUT_DIR / 'country_summary.csv')
        print(f"   ✅ Saved: country_summary.csv")
    
    print()
    print("=" * 70)
    print("✅ WID DATA PROCESSING COMPLETE")
    print("=" * 70)
    print()
    print("📁 Output files in WealthInequality/data/:")
    print("   - inequality_timeseries.csv (main dataset)")
    print("   - country_summary.csv (summary statistics)")
    print("   - WID_countries.csv (country metadata)")
    print()
    print("📊 Next steps:")
    print("   - Open notebooks/EDA.ipynb to explore the data")
    print("   - Run: bash run.sh")
    
else:
    print("❌ No data processed. Check file paths and country codes.")
