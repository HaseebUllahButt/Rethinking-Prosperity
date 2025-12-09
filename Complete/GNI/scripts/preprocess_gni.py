"""
GNI Data Preprocessing Script
Handles malformed CSV files from World Bank with metadata headers and wide format
Converts to clean long format suitable for analysis
"""

import pandas as pd
import numpy as np
import os
import sys

def read_wdi_csv(filepath):
    """
    Read World Bank CSV files with metadata headers
    Skips metadata rows and reads actual data
    """
    try:
        # Try reading with different encodings and skip metadata rows
        df = pd.read_csv(
            filepath,
            encoding='utf-8-sig',  # Handle BOM
            skiprows=4,  # Skip metadata rows
            on_bad_lines='skip'  # Skip malformed lines
        )
        return df
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return None

def convert_wide_to_long(df):
    """
    Convert wide format data (countries x years) to long format (country-year pairs)
    """
    # Identify key columns
    key_cols = ['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code']
    
    # Get year columns (numeric or string that can be converted to int)
    year_cols = []
    for col in df.columns:
        if col not in key_cols:
            try:
                year = int(col.strip())
                year_cols.append(col)
            except:
                pass
    
    # Melt the dataframe
    id_vars = [col for col in key_cols if col in df.columns]
    
    long_df = df.melt(
        id_vars=id_vars,
        value_vars=year_cols,
        var_name='Year',
        value_name='Value'
    )
    
    # Clean up
    long_df['Year'] = pd.to_numeric(long_df['Year'], errors='coerce')
    long_df['Value'] = pd.to_numeric(long_df['Value'], errors='coerce')
    
    # Drop rows with missing years
    long_df = long_df.dropna(subset=['Year'])
    long_df['Year'] = long_df['Year'].astype(int)
    
    return long_df

def preprocess_gni_data(input_ppp, input_atlas, output_dir):
    """
    Preprocess both PPP and Atlas GNI data
    """
    print("="*70)
    print("GNI DATA PREPROCESSING")
    print("="*70)
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Process PPP GNI
    print("\n1. Processing PPP GNI data...")
    ppp_df = read_wdi_csv(input_ppp)
    if ppp_df is not None:
        print(f"   Original shape: {ppp_df.shape}")
        ppp_long = convert_wide_to_long(ppp_df)
        ppp_long.columns = ['Country_Name', 'Country_Code', 'Indicator_Name', 'Indicator_Code', 'Year', 'GNI_PPP']
        print(f"   Long format shape: {ppp_long.shape}")
        
        # Save processed data
        ppp_output = os.path.join(output_dir, 'GNI_PPP_processed.csv')
        ppp_long.to_csv(ppp_output, index=False)
        print(f"   ✓ Saved to {ppp_output}")
    else:
        print("   ✗ Failed to read PPP data")
        ppp_long = None
    
    # Process Atlas GNI
    print("\n2. Processing Atlas GNI data...")
    atlas_df = read_wdi_csv(input_atlas)
    if atlas_df is not None:
        print(f"   Original shape: {atlas_df.shape}")
        atlas_long = convert_wide_to_long(atlas_df)
        atlas_long.columns = ['Country_Name', 'Country_Code', 'Indicator_Name', 'Indicator_Code', 'Year', 'GNI_Atlas']
        print(f"   Long format shape: {atlas_long.shape}")
        
        # Save processed data
        atlas_output = os.path.join(output_dir, 'GNI_Atlas_processed.csv')
        atlas_long.to_csv(atlas_output, index=False)
        print(f"   ✓ Saved to {atlas_output}")
    else:
        print("   ✗ Failed to read Atlas data")
        atlas_long = None
    
    # Merge both datasets
    if ppp_long is not None and atlas_long is not None:
        print("\n3. Merging PPP and Atlas data...")
        merged = ppp_long.merge(
            atlas_long[['Country_Code', 'Year', 'GNI_Atlas']],
            on=['Country_Code', 'Year'],
            how='outer'
        )
        
        # Calculate PPP premium
        merged['PPP_Premium'] = ((merged['GNI_PPP'] - merged['GNI_Atlas']) / merged['GNI_Atlas'] * 100).round(2)
        
        # Income classification based on Atlas GNI
        def classify_income(gni):
            if pd.isna(gni):
                return 'Unknown'
            elif gni < 1085:
                return 'Low Income'
            elif gni < 4255:
                return 'Lower-Middle Income'
            elif gni < 13205:
                return 'Upper-Middle Income'
            else:
                return 'High Income'
        
        merged['Income_Group'] = merged['GNI_Atlas'].apply(classify_income)
        
        # Save merged data
        merged_output = os.path.join(output_dir, 'GNI_merged.csv')
        merged.to_csv(merged_output, index=False)
        print(f"   ✓ Merged shape: {merged.shape}")
        print(f"   ✓ Saved to {merged_output}")
        
        # Print summary statistics
        print("\n4. Summary Statistics:")
        print(f"   Countries: {merged['Country_Code'].nunique()}")
        print(f"   Years covered: {merged['Year'].min():.0f} - {merged['Year'].max():.0f}")
        print(f"   Data points: {len(merged)}")
        print(f"\n   PPP GNI (latest year available):")
        latest_ppp = merged.dropna(subset=['GNI_PPP']).sort_values('Year').iloc[-1] if not merged.dropna(subset=['GNI_PPP']).empty else None
        if latest_ppp is not None:
            print(f"     Mean: ${merged['GNI_PPP'].mean():,.0f}")
            print(f"     Median: ${merged['GNI_PPP'].median():,.0f}")
            print(f"     Min: ${merged['GNI_PPP'].min():,.0f}")
            print(f"     Max: ${merged['GNI_PPP'].max():,.0f}")
        
        print(f"\n   Atlas GNI:")
        print(f"     Mean: ${merged['GNI_Atlas'].mean():,.0f}")
        print(f"     Median: ${merged['GNI_Atlas'].median():,.0f}")
        print(f"     Min: ${merged['GNI_Atlas'].min():,.0f}")
        print(f"     Max: ${merged['GNI_Atlas'].max():,.0f}")
        
        print(f"\n   Income Groups (latest year):")
        latest_year_data = merged[merged['Year'] == merged['Year'].max()]
        income_counts = latest_year_data['Income_Group'].value_counts()
        for group, count in income_counts.items():
            print(f"     {group}: {count} countries")
        
        return merged
    
    print("\n✗ Could not merge datasets")
    return None

if __name__ == "__main__":
    # Set paths
    ppp_path = '/home/haseeb/Downloads/WDI_CSV/data/raw/GNI/PPPGNI.csv'
    atlas_path = '/home/haseeb/Downloads/WDI_CSV/data/raw/GNI/atlasGNI.csv'
    output_path = '/home/haseeb/Downloads/WDI_CSV/GNI/data'
    
    # Process data
    merged_data = preprocess_gni_data(ppp_path, atlas_path, output_path)
    
    if merged_data is not None:
        print("\n" + "="*70)
        print("✓ GNI PREPROCESSING COMPLETE")
        print("="*70)
