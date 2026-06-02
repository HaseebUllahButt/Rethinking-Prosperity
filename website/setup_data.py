#!/usr/bin/env python3
"""
Extract and prepare data for the Prosperity Paradox website
This script makes the website folder completely independent
Run: python setup_data.py
"""

import pandas as pd
import json
import os
from pathlib import Path

# Define the data directory within website folder
WEBSITE_DIR = Path(__file__).parent
DATA_DIR = WEBSITE_DIR / 'public' / 'data'
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Define groups
GROUPS = {
    'High Cost Cap (Low Inst, Low Soc)': '#d62728',
    'Traditional (Low Inst, High Soc)': '#2ca02c',
    'Nordic Paradox': '#1f77b4',
    'Developmental Strain': '#ff7f0e',
    'Ideal (High Inst, High Soc)': '#9467bd'
}

def find_source_data():
    """Find data files from parent directories"""
    search_paths = [
        Path('../data/processed/merged_data.csv'),
        Path('../../data/processed/merged_data.csv'),
        Path('../../../data/processed/merged_data.csv'),
    ]
    
    for path in search_paths:
        merged = path
        classification = path.parent / 'country_classification_refined.csv'
        suicide = path.parent / 'global_suicide_timeseries.csv'
        
        if merged.exists() and classification.exists() and suicide.exists():
            return {
                'merged': merged,
                'classification': classification,
                'suicide': suicide
            }
    
    raise FileNotFoundError("Could not find source data files in parent directories")

def load_data(paths):
    """Load all source data"""
    print("Loading source data...")
    merged = pd.read_csv(paths['merged'])
    classification = pd.read_csv(paths['classification'])
    suicide = pd.read_csv(paths['suicide'])
    
    print(f"✓ Loaded merged_data: {len(merged)} rows")
    print(f"✓ Loaded classification: {len(classification)} rows")
    print(f"✓ Loaded suicide_timeseries: {len(suicide)} rows")
    
    return merged, classification, suicide

def extract_group_data(merged, classification, group_name):
    """Extract data for a specific group"""
    # Get countries in this group (ISO3 codes)
    if 'Group' in classification.columns:
        countries = classification[classification['Group'] == group_name]['ISO3'].unique()
    elif 'group' in classification.columns:
        countries = classification[classification['group'] == group_name]['ISO3'].unique()
    else:
        raise ValueError("No group column found in classification data")
    
    # Filter merged data by ISO3
    return merged[merged['ISO3'].isin(countries)]

def prepare_group_data(merged, classification, group_name):
    """Prepare comprehensive data for a group"""
    group_data = extract_group_data(merged, classification, group_name)
    
    # Get countries in this group (use ISO3 codes)
    if 'Group' in classification.columns:
        countries = sorted(classification[classification['Group'] == group_name]['ISO3'].unique().tolist())
    else:
        countries = sorted(classification[classification['group'] == group_name]['ISO3'].unique().tolist())
    
    # Basic stats
    numeric_cols = group_data.select_dtypes(include=['number']).columns
    stats = {}
    for col in numeric_cols:
        values = group_data[col].dropna()
        if len(values) > 0:
            stats[col] = {
                'mean': float(values.mean()),
                'median': float(values.median()),
                'std': float(values.std()),
                'min': float(values.min()),
                'max': float(values.max()),
                'count': int(len(values))
            }
    
    # Time series trends
    trends = {}
    if 'year' in group_data.columns:
        year_cols = [col for col in numeric_cols if col != 'year']
        for col in year_cols:
            trend_data = group_data[['year', col]].dropna()
            if len(trend_data) > 0:
                trends[col] = {
                    int(row['year']): float(row[col]) 
                    for _, row in trend_data.iterrows()
                }
    
    return {
        'name': group_name,
        'countries': countries,
        'num_countries': len(countries),
        'statistics': stats,
        'trends': trends,
        'color': GROUPS[group_name]
    }

def prepare_global_data(merged):
    """Prepare global level data"""
    numeric_cols = merged.select_dtypes(include=['number']).columns
    stats = {}
    
    for col in numeric_cols:
        values = merged[col].dropna()
        if len(values) > 0:
            stats[col] = {
                'mean': float(values.mean()),
                'median': float(values.median()),
                'std': float(values.std()),
                'min': float(values.min()),
                'max': float(values.max()),
            }
    
    # Time series
    trends = {}
    if 'year' in merged.columns:
        year_cols = [col for col in numeric_cols if col != 'year']
        for col in year_cols:
            trend_data = merged[['year', col]].dropna()
            if len(trend_data) > 0:
                trends[col] = {
                    int(row['year']): float(row[col])
                    for _, row in trend_data.iterrows()
                }
    
    return {
        'statistics': stats,
        'trends': trends
    }

def prepare_correlations(group_data):
    """Calculate correlation matrix for a group"""
    numeric_data = group_data.select_dtypes(include=['number']).dropna()
    if len(numeric_data) > 2:
        corr = numeric_data.corr()
        return corr.to_dict()
    return {}

def main():
    try:
        # Find source data
        print("🔍 Finding source data...")
        paths = find_source_data()
        print(f"✓ Found data in {paths['merged'].parent}")
        
        # Load data
        merged, classification, suicide = load_data(paths)
        
        # Prepare data for each group
        print("\n📊 Preparing group data...")
        all_groups = {}
        for group_name in GROUPS.keys():
            print(f"  Processing {group_name}...")
            group_data = prepare_group_data(merged, classification, group_name)
            all_groups[group_name] = group_data
        
        # Prepare global data
        print("\n🌍 Preparing global data...")
        global_data = prepare_global_data(merged)
        
        # Save groups data
        print("\n💾 Saving data files...")
        with open(DATA_DIR / 'groups.json', 'w') as f:
            json.dump(all_groups, f, indent=2)
        print(f"✓ Saved groups.json")
        
        # Save global data
        with open(DATA_DIR / 'global.json', 'w') as f:
            json.dump(global_data, f, indent=2)
        print(f"✓ Saved global.json")
        
        # Save suicide timeseries
        suicide_data = suicide.to_dict('records')
        with open(DATA_DIR / 'suicide.json', 'w') as f:
            json.dump(suicide_data, f, indent=2)
        print(f"✓ Saved suicide.json")
        
        # Save classification for reference
        class_dict = classification.to_dict('records')
        with open(DATA_DIR / 'classification.json', 'w') as f:
            json.dump(class_dict, f, indent=2)
        print(f"✓ Saved classification.json")
        
        # Create summary stats file
        summary = {
            'groups': GROUPS,
            'total_countries': len(classification),
            'data_prepared_at': pd.Timestamp.now().isoformat(),
            'files_created': [
                'groups.json',
                'global.json',
                'suicide.json',
                'classification.json'
            ]
        }
        with open(DATA_DIR / 'summary.json', 'w') as f:
            json.dump(summary, f, indent=2)
        print(f"✓ Saved summary.json")
        
        print("\n✅ Data preparation complete!")
        print(f"📁 Data saved to: {DATA_DIR}")
        print("\nWebsite is now independent and self-contained!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
