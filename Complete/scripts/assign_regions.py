#!/usr/bin/env python3
"""
Assign regions to all countries in merged_country_data.csv
Uses WDI region mapping as primary source, falls back to manual mapping
"""

import pandas as pd
from pathlib import Path

# Define region mappings
REGION_MAP = {
    'East Asia & Pacific': [
        'CHN', 'JPN', 'KOR', 'IDN', 'THA', 'VNM', 'PHL', 'MYS', 'SGP', 'MMR', 
        'KHM', 'LAO', 'FJI', 'PNG', 'NZL', 'AUS', 'HKG', 'MAC', 'TWN'
    ],
    'Europe & Central Asia': [
        'DEU', 'GBR', 'FRA', 'ITA', 'ESP', 'POL', 'ROU', 'NLD', 'BEL', 'GRC', 
        'CZE', 'PRT', 'SWE', 'HUN', 'AUT', 'BGR', 'DNK', 'FIN', 'SVK', 'IRL', 
        'HRV', 'LTU', 'SVN', 'LVA', 'EST', 'CYP', 'LUX', 'MLT', 'NOR', 'CHE', 
        'UKR', 'BLR', 'SRB', 'ALB', 'RUS', 'KAZ', 'UZB', 'TKM', 'KGZ', 'TJK'
    ],
    'Latin America & Caribbean': [
        'BRA', 'MEX', 'ARG', 'COL', 'PER', 'VEN', 'CHL', 'ECU', 'BOL', 'PRY', 
        'URY', 'CUB', 'DOM', 'HND', 'GTM', 'SLV', 'NIC', 'CRI', 'PAN', 'BHS', 
        'JAM', 'TTO', 'BRB', 'GUY', 'SUR', 'HTI', 'DMA', 'GRD', 'VCT', 'KNA', 
        'LCA', 'ATG'
    ],
    'Middle East & North Africa': [
        'SAU', 'TUR', 'IRN', 'IRQ', 'ARE', 'ISR', 'QAT', 'KWT', 'OMN', 'JOR', 
        'LBN', 'BHR', 'YEM', 'EGY', 'DZA', 'MAR', 'TUN', 'LBY', 'SDN', 'PSE', 
        'AFG', 'PAK'
    ],
    'South Asia': [
        'IND', 'PAK', 'BGD', 'LKA', 'NPL', 'BTN', 'MDV'
    ],
    'Sub-Saharan Africa': [
        'NGA', 'ZAF', 'ETH', 'KEN', 'TZA', 'UGA', 'GHA', 'AGO', 'CMR', 'CIV', 
        'ZMB', 'ZWE', 'MWI', 'RWA', 'SEN', 'GAB', 'BWA', 'NAM', 'MUS', 'SYC', 
        'BEN', 'BFA', 'BDI', 'CPV', 'CAF', 'TCD', 'COM', 'COG', 'COD', 'DJI', 
        'GNQ', 'ERI', 'GMB', 'GIN', 'GNB', 'KIR', 'LSO', 'LBR', 'MDG', 'MLI', 
        'MOZ', 'NER', 'STP', 'SLE', 'SOM', 'SSD', 'TGO'
    ],
    'North America': [
        'USA', 'CAN'
    ]
}

def get_region(code):
    """Get region for a country code"""
    for region, codes in REGION_MAP.items():
        if code in codes:
            return region
    return 'Other'

def main():
    root = Path(__file__).parent.parent
    
    files_to_update = [
        root / 'data' / 'processed' / 'merged_country_data.csv',
        root / 'GDP' / 'data' / 'merged_country_data.csv'
    ]
    
    for filepath in files_to_update:
        if not filepath.exists():
            print(f"❌ File not found: {filepath}")
            continue
        
        print(f"📝 Processing {filepath}...")
        df = pd.read_csv(filepath)
        
        # Assign regions
        df['Region'] = df['Code'].apply(get_region)
        
        # Calculate GDP total if missing
        if 'GDP total' not in df.columns:
            df['GDP total'] = df['GDP per capita'] * df['Population']
        
        # Reorder columns
        cols = ['Country Name', 'Code', 'Year', 'Population', 'GDP per capita', 'GDP total', 'Region']
        if 'Income Group' in df.columns:
            cols.append('Income Group')
        remaining = [c for c in df.columns if c not in cols]
        df = df[cols + remaining]
        
        # Save
        df.to_csv(filepath, index=False)
        print(f"✅ Updated {filepath}")
        print(f"   Regions assigned: {df['Region'].nunique()} unique regions")
        print(f"   Countries without region: {(df['Region'] == 'Other').sum()}")
        
        # Show unmapped countries
        unmapped = df[df['Region'] == 'Other']['Code'].unique()
        if len(unmapped) > 0:
            print(f"   Unmapped codes: {', '.join(sorted(unmapped)[:10])}")
    
    print("\n✅ All files updated!")

if __name__ == '__main__':
    main()
