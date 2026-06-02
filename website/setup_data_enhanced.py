#!/usr/bin/env python3
"""
Enhanced data extraction script for Prosperity Paradox website
Extracts comprehensive economic, mental health, and group data for visualizations

Required JSON outputs:
1. economic_trends.json - GDP, GNI, Urban time series
2. mental_health_trends.json - Suicide rates, wellbeing over time  
3. correlation_data.json - Economic-mental health correlations
4. group_analysis.json - Detailed analysis of all 5 country groups
5. global_overview.json - Summary statistics and trends
"""

import pandas as pd
import numpy as np
import json
import os
from pathlib import Path

# Data paths
BASE_DIR = Path('/home/haseeb/Downloads/WDI_CSV')
DATA_DIR = BASE_DIR / 'data'
RAW_DIR = DATA_DIR / 'raw'
PROCESSED_DIR = DATA_DIR / 'processed'
OUTPUT_DIR = Path('public/data')

def setup_output_directory():
    """Create output directory if it doesn't exist"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"📁 Output directory ready: {OUTPUT_DIR.absolute()}")

def load_gdp_data():
    """Load and process GDP time series data"""
    print("📊 Loading GDP data...")
    gdp_file = RAW_DIR / 'gdp-per-capita-maddison-project-database.csv'
    
    gdp_df = pd.read_csv(gdp_file)
    print(f"   Loaded {len(gdp_df)} GDP records")
    
    # Clean and process GDP data
    gdp_df = gdp_df.rename(columns={
        'Entity': 'country',
        'Code': 'iso3',
        'Year': 'year',
        'GDP per capita': 'gdp_per_capita'
    })
    
    # Remove rows with missing data
    gdp_df = gdp_df.dropna(subset=['gdp_per_capita', 'iso3', 'year'])
    
    # Global GDP trends
    global_gdp = gdp_df.groupby('year').agg({
        'gdp_per_capita': ['mean', 'median', 'std', 'count']
    }).round(2)
    global_gdp.columns = ['mean_gdp', 'median_gdp', 'std_gdp', 'n_countries']
    global_gdp = global_gdp.reset_index()
    
    print(f"   Global GDP trends: {len(global_gdp)} years from {global_gdp['year'].min()} to {global_gdp['year'].max()}")
    return gdp_df, global_gdp

def load_gni_data():
    """Load and process GNI data"""
    print("💰 Loading GNI data...")
    gni_file = RAW_DIR / 'GNI' / 'PPPGNI.csv'
    
    # Read GNI data (skip metadata rows)
    gni_df = pd.read_csv(gni_file, skiprows=4)
    print(f"   Loaded GNI data for {len(gni_df)} countries")
    
    # Reshape from wide to long format
    year_columns = [str(year) for year in range(1960, 2025) if str(year) in gni_df.columns]
    
    gni_long = gni_df.melt(
        id_vars=['Country Name', 'Country Code', 'Indicator Name'],
        value_vars=year_columns,
        var_name='year',
        value_name='gni_ppp'
    )
    
    gni_long['year'] = gni_long['year'].astype(int)
    gni_long = gni_long.dropna(subset=['gni_ppp'])
    gni_long = gni_long.rename(columns={
        'Country Name': 'country',
        'Country Code': 'iso3'
    })
    
    # Global GNI trends
    global_gni = gni_long.groupby('year').agg({
        'gni_ppp': ['mean', 'median', 'std', 'count']
    }).round(2)
    global_gni.columns = ['mean_gni', 'median_gni', 'std_gni', 'n_countries']
    global_gni = global_gni.reset_index()
    
    print(f"   Global GNI trends: {len(global_gni)} years from {global_gni['year'].min()} to {global_gni['year'].max()}")
    return gni_long, global_gni

def load_urban_data():
    """Load and process urbanization data"""
    print("🏙️ Loading urbanization data...")
    urban_file = PROCESSED_DIR / 'urban_timeseries.csv'
    
    urban_df = pd.read_csv(urban_file)
    print(f"   Loaded {len(urban_df)} urbanization records")
    
    # Filter for country-level data only
    urban_df = urban_df[urban_df['loctypename'] == 'Country/Area'].copy()
    urban_df = urban_df.dropna(subset=['urban_pct'])
    
    # Global urbanization trends
    global_urban = urban_df.groupby('year').agg({
        'urban_pct': ['mean', 'median', 'std', 'count']
    }).round(2)
    global_urban.columns = ['mean_urban_pct', 'median_urban_pct', 'std_urban_pct', 'n_countries']
    global_urban = global_urban.reset_index()
    
    print(f"   Global urbanization trends: {len(global_urban)} years from {global_urban['year'].min()} to {global_urban['year'].max()}")
    return urban_df, global_urban

def load_suicide_data():
    """Load and process suicide rate data"""
    print("🧠 Loading mental health data...")
    
    # Global suicide time series
    suicide_global_file = PROCESSED_DIR / 'global_suicide_timeseries.csv'
    suicide_global = pd.read_csv(suicide_global_file)
    
    # Individual country suicide data (WHO)
    suicide_who_file = RAW_DIR / 'suicide-rate-who-mdb.csv'
    suicide_who = pd.read_csv(suicide_who_file)
    
    # Clean WHO data
    suicide_who = suicide_who.rename(columns={
        'Entity': 'country',
        'Code': 'iso3',
        'Year': 'year',
        'Age-standardized death rate from self-inflicted injuries per 100,000 population - Sex: Both sexes - Age group: all ages': 'suicide_rate'
    })
    suicide_who = suicide_who.dropna(subset=['suicide_rate', 'iso3'])
    
    print(f"   Global suicide trends: {len(suicide_global)} years")
    print(f"   Country suicide data: {len(suicide_who)} records for {suicide_who['iso3'].nunique()} countries")
    
    return suicide_global, suicide_who

def load_country_groups():
    """Load country group classifications"""
    print("🌍 Loading country group classifications...")
    
    groups_file = PROCESSED_DIR / 'country_classification_refined.csv'
    groups_df = pd.read_csv(groups_file)
    
    print(f"   Loaded {len(groups_df)} country classifications")
    print(f"   Groups: {groups_df['Group'].value_counts().to_dict()}")
    
    return groups_df

def load_merged_characteristics():
    """Load merged country characteristics"""
    print("📋 Loading country characteristics...")
    
    merged_file = PROCESSED_DIR / 'merged_data.csv'
    merged_df = pd.read_csv(merged_file)
    
    print(f"   Loaded characteristics for {len(merged_df)} countries")
    return merged_df

def create_economic_trends():
    """Create economic trends JSON"""
    print("\n🔄 Creating economic trends data...")
    
    gdp_df, global_gdp = load_gdp_data()
    gni_df, global_gni = load_gni_data()
    urban_df, global_urban = load_urban_data()
    groups_df = load_country_groups()
    
    # Merge GDP data with groups
    gdp_with_groups = gdp_df.merge(groups_df, left_on='iso3', right_on='ISO3', how='left')
    
    # Group-wise GDP trends
    group_gdp = gdp_with_groups.dropna(subset=['Group']).groupby(['Group', 'year']).agg({
        'gdp_per_capita': ['mean', 'median', 'count']
    }).round(2)
    group_gdp.columns = ['mean_gdp', 'median_gdp', 'n_countries']
    group_gdp = group_gdp.reset_index()
    
    # Same for GNI and Urban
    gni_with_groups = gni_df.merge(groups_df, left_on='iso3', right_on='ISO3', how='left')
    group_gni = gni_with_groups.dropna(subset=['Group']).groupby(['Group', 'year']).agg({
        'gni_ppp': ['mean', 'median', 'count']
    }).round(2)
    group_gni.columns = ['mean_gni', 'median_gni', 'n_countries']
    group_gni = group_gni.reset_index()
    
    urban_with_groups = urban_df.merge(groups_df, left_on='iso3', right_on='ISO3', how='left')
    group_urban = urban_with_groups.dropna(subset=['Group']).groupby(['Group', 'year']).agg({
        'urban_pct': ['mean', 'median', 'count']
    }).round(2)
    group_urban.columns = ['mean_urban_pct', 'median_urban_pct', 'n_countries']
    group_urban = group_urban.reset_index()
    
    economic_trends = {
        'global': {
            'gdp_trends': global_gdp.to_dict('records'),
            'gni_trends': global_gni.to_dict('records'),
            'urban_trends': global_urban.to_dict('records')
        },
        'by_group': {
            'gdp_trends': group_gdp.to_dict('records'),
            'gni_trends': group_gni.to_dict('records'),
            'urban_trends': group_urban.to_dict('records')
        },
        'metadata': {
            'description': 'Economic trends showing GDP, GNI, and urbanization over time',
            'data_sources': ['Maddison Project GDP', 'World Bank GNI PPP', 'UN Urban Population'],
            'groups': list(groups_df['Group'].unique()),
            'time_range': {
                'gdp': f"{global_gdp['year'].min()}-{global_gdp['year'].max()}",
                'gni': f"{global_gni['year'].min()}-{global_gni['year'].max()}",
                'urban': f"{global_urban['year'].min()}-{global_urban['year'].max()}"
            }
        }
    }
    
    return economic_trends

def create_mental_health_trends():
    """Create mental health trends JSON"""
    print("\n🧠 Creating mental health trends data...")
    
    suicide_global, suicide_who = load_suicide_data()
    groups_df = load_country_groups()
    
    # Group-wise suicide trends
    suicide_with_groups = suicide_who.merge(groups_df, left_on='iso3', right_on='ISO3', how='left')
    group_suicide = suicide_with_groups.dropna(subset=['Group']).groupby(['Group', 'year']).agg({
        'suicide_rate': ['mean', 'median', 'std', 'count']
    }).round(2)
    group_suicide.columns = ['mean_suicide_rate', 'median_suicide_rate', 'std_suicide_rate', 'n_countries']
    group_suicide = group_suicide.reset_index()
    
    mental_health_trends = {
        'global': {
            'suicide_trends': suicide_global.to_dict('records')
        },
        'by_group': {
            'suicide_trends': group_suicide.to_dict('records')
        },
        'country_data': {
            'suicide_rates': suicide_who[['iso3', 'country', 'year', 'suicide_rate']].to_dict('records')
        },
        'metadata': {
            'description': 'Mental health trends focusing on suicide rates over time',
            'data_sources': ['WHO Mortality Database', 'Global Burden of Disease'],
            'groups': list(groups_df['Group'].unique()),
            'time_range': f"{suicide_global['year'].min()}-{suicide_global['year'].max()}"
        }
    }
    
    return mental_health_trends

def create_correlation_data():
    """Create economic-mental health correlation data"""
    print("\n🔗 Creating correlation analysis data...")
    
    gdp_df, _ = load_gdp_data()
    suicide_global, suicide_who = load_suicide_data()
    groups_df = load_country_groups()
    
    # Merge GDP and suicide data by country and year
    correlation_data = gdp_df.merge(
        suicide_who[['iso3', 'year', 'suicide_rate']], 
        on=['iso3', 'year'], 
        how='inner'
    )
    
    # Add group classifications
    correlation_data = correlation_data.merge(groups_df, left_on='iso3', right_on='ISO3', how='left')
    
    # Calculate correlations by group
    correlations_by_group = {}
    for group in correlation_data['Group'].dropna().unique():
        group_data = correlation_data[correlation_data['Group'] == group]
        if len(group_data) > 10:  # Minimum sample size
            corr = group_data['gdp_per_capita'].corr(group_data['suicide_rate'])
            correlations_by_group[group] = {
                'correlation': round(corr, 3) if not pd.isna(corr) else None,
                'n_observations': len(group_data),
                'years_covered': f"{group_data['year'].min()}-{group_data['year'].max()}"
            }
    
    # Global correlation over time (rolling correlation)
    global_corr_data = correlation_data.groupby('year').apply(
        lambda x: x['gdp_per_capita'].corr(x['suicide_rate']) if len(x) > 5 else None
    ).reset_index()
    global_corr_data.columns = ['year', 'gdp_suicide_correlation']
    global_corr_data = global_corr_data.dropna()
    
    correlation_analysis = {
        'global_trends': {
            'gdp_suicide_correlation': global_corr_data.to_dict('records')
        },
        'by_group': correlations_by_group,
        'raw_data': correlation_data[['iso3', 'country', 'year', 'gdp_per_capita', 'suicide_rate', 'Group']].to_dict('records'),
        'metadata': {
            'description': 'Correlation analysis between economic indicators and mental health',
            'interpretation': {
                'positive_correlation': 'Higher GDP associated with higher suicide rates',
                'negative_correlation': 'Higher GDP associated with lower suicide rates',
                'groups_analyzed': list(correlations_by_group.keys())
            }
        }
    }
    
    return correlation_analysis

def create_group_analysis():
    """Create comprehensive group analysis JSON"""
    print("\n👥 Creating group analysis data...")
    
    groups_df = load_country_groups()
    merged_df = load_merged_characteristics()
    
    # Merge groups with characteristics
    group_characteristics = groups_df.merge(merged_df, left_on='ISO3', right_on='ISO3', how='left')
    
    # Calculate group statistics
    numeric_columns = merged_df.select_dtypes(include=[np.number]).columns
    group_stats = group_characteristics.groupby('Group')[numeric_columns].agg(['mean', 'median', 'std', 'count']).round(3)
    
    # Flatten column names
    group_stats.columns = [f"{col[0]}_{col[1]}" for col in group_stats.columns]
    group_stats = group_stats.reset_index()
    
    # Country lists by group
    country_lists = {}
    for group in groups_df['Group'].unique():
        countries = groups_df[groups_df['Group'] == group][['ISO3']].copy()
        countries = countries.merge(
            merged_df[['ISO3']],  # This will help us get country names if available
            on='ISO3', 
            how='left'
        )
        country_lists[group] = countries['ISO3'].tolist()
    
    # Key characteristics for each group (top distinguishing features)
    group_profiles = {}
    for group in groups_df['Group'].unique():
        group_data = group_characteristics[group_characteristics['Group'] == group]
        
        if len(group_data) > 0:
            # Calculate z-scores relative to global mean
            profile = {}
            for col in ['Corruption_Control', 'Gini_Index', 'Suicide_Rate', 'House_Price_to_Income', 'Household_Debt_to_Income']:
                if col in group_data.columns:
                    group_mean = group_data[col].mean()
                    global_mean = merged_df[col].mean()
                    global_std = merged_df[col].std()
                    
                    if pd.notna(group_mean) and pd.notna(global_mean) and pd.notna(global_std) and global_std > 0:
                        z_score = (group_mean - global_mean) / global_std
                        profile[col] = {
                            'group_mean': round(group_mean, 3),
                            'global_mean': round(global_mean, 3),
                            'z_score': round(z_score, 3),
                            'interpretation': 'above_average' if z_score > 0.5 else 'below_average' if z_score < -0.5 else 'average'
                        }
            
            group_profiles[group] = {
                'n_countries': len(group_data),
                'characteristics': profile
            }
    
    group_analysis = {
        'group_statistics': group_stats.to_dict('records'),
        'country_membership': country_lists,
        'group_profiles': group_profiles,
        'metadata': {
            'description': 'Comprehensive analysis of 5 country groups in prosperity paradox framework',
            'groups': {
                'High Cost Cap (Low Inst, Low Soc)': 'High cost of living, low institutional/social capital',
                'Traditional (Low Inst, High Soc)': 'Traditional societies with strong social bonds',
                'Nordic (High Inst, High Soc)': 'Nordic model with strong institutions and social capital',
                'Developmental Strain (Medium, Medium)': 'Countries under developmental pressure',
                'Ideal (High Inst, Medium Soc)': 'Ideal balance of institutions and social capital'
            },
            'total_countries': len(groups_df)
        }
    }
    
    return group_analysis

def create_global_overview():
    """Create global overview summary"""
    print("\n🌍 Creating global overview...")
    
    groups_df = load_country_groups()
    merged_df = load_merged_characteristics()
    
    # Summary statistics
    overview = {
        'summary': {
            'total_countries_analyzed': len(groups_df),
            'total_indicators': len(merged_df.select_dtypes(include=[np.number]).columns),
            'groups': len(groups_df['Group'].unique()),
            'data_coverage': {
                'countries_with_full_data': len(merged_df.dropna()),
                'data_completeness': round(len(merged_df.dropna()) / len(merged_df) * 100, 1)
            }
        },
        'key_findings': [
            'GDP growth does not guarantee happiness or wellbeing',
            'High Cost Capitalism trap affects developed nations',
            'Traditional communities show resilience despite lower GDP', 
            'Nordic model achieves best balance of prosperity and wellbeing',
            'Developmental strain affects emerging economies',
            'Ideal countries demonstrate sustainable prosperity models',
            'Economic inequality strongly correlates with mental health outcomes'
        ],
        'group_distribution': groups_df['Group'].value_counts().to_dict(),
        'metadata': {
            'analysis_framework': 'Prosperity Paradox - examining relationship between economic growth and human wellbeing',
            'data_timespan': '1950-2024',
            'last_updated': '2024-12-12'
        }
    }
    
    return overview

def save_json_data():
    """Save all JSON data files"""
    print("\n💾 Generating all data files...")
    
    # Generate all data
    economic_trends = create_economic_trends()
    mental_health_trends = create_mental_health_trends()
    correlation_data = create_correlation_data()
    group_analysis = create_group_analysis()
    global_overview = create_global_overview()
    
    # Save files
    files_created = []
    
    data_files = {
        'economic_trends.json': economic_trends,
        'mental_health_trends.json': mental_health_trends,
        'correlation_data.json': correlation_data,
        'group_analysis.json': group_analysis,
        'global_overview.json': global_overview
    }
    
    for filename, data in data_files.items():
        filepath = OUTPUT_DIR / filename
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        files_created.append(filename)
        print(f"   ✅ Created {filename}")
    
    return files_created

def main():
    """Main execution function"""
    print("🚀 Enhanced Prosperity Paradox Data Extraction")
    print("=" * 50)
    
    # Setup
    setup_output_directory()
    
    # Generate all data files
    files_created = save_json_data()
    
    print("\n" + "=" * 50)
    print("✅ Data extraction complete!")
    print(f"📁 Files created in: {OUTPUT_DIR.absolute()}")
    for file in files_created:
        print(f"   📄 {file}")
    print("\n🌟 Ready for React visualizations!")

if __name__ == "__main__":
    main()