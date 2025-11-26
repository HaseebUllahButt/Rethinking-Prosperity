"""
Data Cleaning Pipeline for DV Project
Cleans and standardizes all datasets for analysis
Outputs cleaned datasets to /cleaned_datasets directory
"""

import pandas as pd
import numpy as np
import os
import warnings
from datetime import datetime
warnings.filterwarnings('ignore')

# Create output directory
os.makedirs('cleaned_datasets', exist_ok=True)

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*80)
    print(f" {title}")
    print("="*80 + "\n")

def log_cleaning_step(step, details):
    """Log cleaning steps for documentation"""
    with open('cleaned_datasets/cleaning_log.txt', 'a') as f:
        f.write(f"\n{'='*80}\n")
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {step}\n")
        f.write(f"{'='*80}\n")
        f.write(f"{details}\n")

# Country name standardization mapping
COUNTRY_MAPPING = {
    # High-Inequality West
    'United States': 'United States',
    'USA': 'United States',
    'United States of America': 'United States',
    'US': 'United States',
    'United Kingdom': 'United Kingdom',
    'UK': 'United Kingdom',
    'Great Britain': 'United Kingdom',
    'Canada': 'Canada',
    'Australia': 'Australia',
    
    # Nordic
    'Denmark': 'Denmark',
    'Sweden': 'Sweden',
    'Norway': 'Norway',
    'Finland': 'Finland',
    'Iceland': 'Iceland',
    
    # Rapid Asia
    'China': 'China',
    'Japan': 'Japan',
    'South Korea': 'South Korea',
    'Korea, Rep.': 'South Korea',
    'Korea': 'South Korea',
    'Republic of Korea': 'South Korea',
    'Singapore': 'Singapore',
    
    # Developing
    'Pakistan': 'Pakistan',
    'India': 'India',
    'Bangladesh': 'Bangladesh',
    'Vietnam': 'Vietnam',
    'Viet Nam': 'Vietnam',
    'Indonesia': 'Indonesia'
}

# Country group assignments
COUNTRY_GROUPS = {
    'High-Inequality': ['United States', 'United Kingdom', 'Canada', 'Australia'],
    'Nordic': ['Denmark', 'Sweden', 'Norway', 'Finland', 'Iceland'],
    'Rapid Asia': ['China', 'Japan', 'South Korea', 'Singapore'],
    'Developing': ['Pakistan', 'India', 'Bangladesh', 'Vietnam', 'Indonesia']
}

def get_country_group(country):
    """Assign country to group"""
    for group, countries in COUNTRY_GROUPS.items():
        if country in countries:
            return group
    return 'Other'

def standardize_country_name(name):
    """Standardize country names"""
    if pd.isna(name):
        return name
    
    # Check exact mapping
    if name in COUNTRY_MAPPING:
        return COUNTRY_MAPPING[name]
    
    # Check partial matches
    for key, value in COUNTRY_MAPPING.items():
        if key.lower() in name.lower() or name.lower() in key.lower():
            return value
    
    return name

def clean_maddison_gdp():
    """Clean Maddison GDP per capita dataset"""
    print_section("Cleaning Maddison GDP per Capita")
    
    df = pd.read_csv('datasets/Maddison-gdp-per-capita-maddison-project-database.csv')
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Rename columns for consistency
    df = df.rename(columns={
        'Entity': 'Country',
        'Code': 'Country_Code',
        'Year': 'Year',
        'GDP per capita': 'GDP_per_capita'
    })
    
    # Filter to 1950-2022
    df = df[(df['Year'] >= 1950) & (df['Year'] <= 2022)]
    print(f"After filtering to 1950-2022: {df.shape}")
    
    # Standardize country names
    df['Country'] = df['Country'].apply(standardize_country_name)
    
    # Add country group
    df['Country_Group'] = df['Country'].apply(get_country_group)
    
    # Drop annotation columns (>99% missing)
    cols_to_drop = [col for col in df.columns if 'annotation' in col.lower()]
    df = df.drop(columns=cols_to_drop)
    
    # Remove rows with missing GDP data
    df = df.dropna(subset=['GDP_per_capita'])
    print(f"After removing missing GDP values: {df.shape}")
    
    # Keep only relevant columns
    df = df[['Country', 'Country_Code', 'Country_Group', 'Year', 'GDP_per_capita']]
    
    # Save
    df.to_csv('cleaned_datasets/maddison_gdp_clean.csv', index=False)
    print(f"✅ Saved: {df.shape[0]} rows, {df.shape[1]} columns")
    
    log_cleaning_step(
        "Maddison GDP per Capita",
        f"Original: {original_shape}\n"
        f"Filtered to 1950-2022\n"
        f"Standardized country names\n"
        f"Added country groups\n"
        f"Removed annotation columns\n"
        f"Final: {df.shape}\n"
        f"Countries in target groups: {df[df['Country_Group'] != 'Other']['Country'].nunique()}"
    )
    
    return df

def clean_maddison_population():
    """Clean Maddison Population dataset - convert wide to long"""
    print_section("Cleaning Maddison Population")
    
    df = pd.read_csv('datasets/Maddison-Population.csv')
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Identify year columns (should be numeric strings)
    year_cols = [col for col in df.columns if col.isdigit()]
    print(f"Found {len(year_cols)} year columns")
    
    # Filter to year columns in range 1950-2022
    year_cols_filtered = [col for col in year_cols if 1950 <= int(col) <= 2022]
    print(f"Year columns in 1950-2022: {len(year_cols_filtered)}")
    
    # Keep identifier columns and year columns
    id_cols = ['geo', 'name']  # assuming these exist
    
    # Handle missing id columns
    if 'name' not in df.columns and 'Country' in df.columns:
        id_cols = ['geo', 'Country']
    elif 'name' not in df.columns:
        id_cols = ['geo']
    
    # Select relevant columns
    cols_to_keep = [col for col in id_cols if col in df.columns] + year_cols_filtered
    df = df[cols_to_keep]
    
    # Melt to long format
    id_columns = [col for col in id_cols if col in df.columns]
    df_long = df.melt(
        id_vars=id_columns,
        value_vars=year_cols_filtered,
        var_name='Year',
        value_name='Population'
    )
    
    print(f"After melting to long format: {df_long.shape}")
    
    # Convert Year to integer
    df_long['Year'] = df_long['Year'].astype(int)
    
    # Rename columns
    if 'name' in df_long.columns:
        df_long = df_long.rename(columns={'name': 'Country', 'geo': 'Country_Code'})
    elif 'Country' in df_long.columns:
        df_long = df_long.rename(columns={'geo': 'Country_Code'})
    else:
        df_long['Country'] = df_long['geo']
        df_long = df_long.rename(columns={'geo': 'Country_Code'})
    
    # Standardize country names
    df_long['Country'] = df_long['Country'].apply(standardize_country_name)
    
    # Add country group
    df_long['Country_Group'] = df_long['Country'].apply(get_country_group)
    
    # Remove missing population values
    df_long = df_long.dropna(subset=['Population'])
    print(f"After removing missing population: {df_long.shape}")
    
    # Sort by country and year
    df_long = df_long.sort_values(['Country', 'Year'])
    
    # Save
    df_long.to_csv('cleaned_datasets/maddison_population_clean.csv', index=False)
    print(f"✅ Saved: {df_long.shape[0]} rows, {df_long.shape[1]} columns")
    
    log_cleaning_step(
        "Maddison Population",
        f"Original: {original_shape} (wide format)\n"
        f"Converted to long format\n"
        f"Filtered to 1950-2022 year columns\n"
        f"Standardized country names\n"
        f"Added country groups\n"
        f"Final: {df_long.shape}"
    )
    
    return df_long

def clean_oecd_wellbeing():
    """Clean OECD Well-Being dataset"""
    print_section("Cleaning OECD Well-Being")
    
    df = pd.read_csv('datasets/OECD-WellBeing.csv')
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Check structure
    print(f"Columns: {df.columns.tolist()}")
    
    # Drop columns that are 100% or mostly empty
    cols_to_drop = []
    for col in df.columns:
        missing_pct = df[col].isnull().sum() / len(df) * 100
        if missing_pct > 95:
            cols_to_drop.append(col)
    
    df = df.drop(columns=cols_to_drop)
    print(f"Dropped {len(cols_to_drop)} columns with >95% missing")
    
    # Rename columns for clarity
    rename_dict = {
        'REF_AREA': 'Country_Code',
        'Reference area': 'Country',
        'TIME_PERIOD': 'Year',
        'OBS_VALUE': 'Value',
        'MEASURE': 'Measure_Code',
        'Measure': 'Measure',
        'DOMAIN': 'Domain_Code',
        'Domain': 'Domain'
    }
    
    df = df.rename(columns={k: v for k, v in rename_dict.items() if k in df.columns})
    
    # Filter to relevant years (2004+, as OECD data starts late)
    if 'Year' in df.columns:
        df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
        df = df[(df['Year'] >= 2004) & (df['Year'] <= 2022)]
        print(f"After filtering to 2004-2022: {df.shape}")
    
    # Standardize country names
    if 'Country' in df.columns:
        df['Country'] = df['Country'].apply(standardize_country_name)
        df['Country_Group'] = df['Country'].apply(get_country_group)
    
    # Remove rows with missing values
    if 'Value' in df.columns:
        df = df.dropna(subset=['Value'])
    
    # Save
    df.to_csv('cleaned_datasets/oecd_wellbeing_clean.csv', index=False)
    print(f"✅ Saved: {df.shape[0]} rows, {df.shape[1]} columns")
    
    log_cleaning_step(
        "OECD Well-Being",
        f"Original: {original_shape}\n"
        f"Dropped {len(cols_to_drop)} columns with >95% missing\n"
        f"Filtered to 2004-2022 (data availability constraint)\n"
        f"Standardized country names\n"
        f"Added country groups\n"
        f"Final: {df.shape}"
    )
    
    return df

def clean_who_suicide():
    """Clean WHO Suicide Rate dataset"""
    print_section("Cleaning WHO Suicide Rates")
    
    df = pd.read_csv('datasets/WHO-suicide-rate-mdb.csv')
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Rename columns
    df = df.rename(columns={
        'Entity': 'Country',
        'Code': 'Country_Code',
        'Year': 'Year'
    })
    
    # Find the suicide rate column (long name)
    rate_col = [col for col in df.columns if 'suicide' in col.lower() or 'death rate' in col.lower()]
    if rate_col:
        df = df.rename(columns={rate_col[0]: 'Suicide_Rate'})
    
    # Filter to 1950-2022
    df = df[(df['Year'] >= 1950) & (df['Year'] <= 2022)]
    print(f"After filtering to 1950-2022: {df.shape}")
    
    # Standardize country names
    df['Country'] = df['Country'].apply(standardize_country_name)
    
    # Add country group
    df['Country_Group'] = df['Country'].apply(get_country_group)
    
    # Remove missing suicide rates
    df = df.dropna(subset=['Suicide_Rate'])
    print(f"After removing missing values: {df.shape}")
    
    # Keep only relevant columns
    df = df[['Country', 'Country_Code', 'Country_Group', 'Year', 'Suicide_Rate']]
    
    # Save
    df.to_csv('cleaned_datasets/who_suicide_clean.csv', index=False)
    print(f"✅ Saved: {df.shape[0]} rows, {df.shape[1]} columns")
    
    log_cleaning_step(
        "WHO Suicide Rates",
        f"Original: {original_shape}\n"
        f"Filtered to 1950-2022\n"
        f"Standardized country names\n"
        f"Added country groups\n"
        f"Final: {df.shape}\n"
        f"Countries in target groups: {df[df['Country_Group'] != 'Other']['Country'].nunique()}"
    )
    
    return df

def clean_wdi_data():
    """Clean WDI Main Data - extract key indicators and convert to long format"""
    print_section("Cleaning WDI Main Data")
    
    df = pd.read_csv('datasets/WDICSV.csv')
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Key indicators for the project
    key_indicators = {
        'NY.GNP.PCAP.CD': 'GNI_per_capita',
        'NY.GDP.PCAP.CD': 'GDP_per_capita',
        'NE.CON.PRVT.KD': 'Household_consumption',
        'EG.ELC.ACCS.ZS': 'Electricity_access',
        'SH.H2O.SAFE.ZS': 'Clean_water_access',
        'EG.CFT.ACCS.ZS': 'Clean_fuel_access',
        'SP.DYN.LE00.IN': 'Life_expectancy',
        'SI.POV.GINI': 'GINI_index',
        'SP.URB.TOTL.IN.ZS': 'Urban_population_pct'
    }
    
    # Filter to key indicators
    df = df[df['Indicator Code'].isin(key_indicators.keys())]
    print(f"After filtering to key indicators: {df.shape}")
    
    # Identify year columns
    year_cols = [col for col in df.columns if col.isdigit()]
    year_cols_filtered = [col for col in year_cols if 1950 <= int(col) <= 2022]
    print(f"Year columns in 1950-2022: {len(year_cols_filtered)}")
    
    # Keep relevant columns
    id_cols = ['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code']
    cols_to_keep = id_cols + year_cols_filtered
    df = df[cols_to_keep]
    
    # Melt to long format
    df_long = df.melt(
        id_vars=id_cols,
        value_vars=year_cols_filtered,
        var_name='Year',
        value_name='Value'
    )
    
    print(f"After melting to long format: {df_long.shape}")
    
    # Convert Year to integer
    df_long['Year'] = df_long['Year'].astype(int)
    
    # Rename columns
    df_long = df_long.rename(columns={
        'Country Name': 'Country',
        'Country Code': 'Country_Code'
    })
    
    # Standardize country names
    df_long['Country'] = df_long['Country'].apply(standardize_country_name)
    
    # Add country group
    df_long['Country_Group'] = df_long['Country'].apply(get_country_group)
    
    # Map indicator codes to readable names
    df_long['Indicator_Short'] = df_long['Indicator Code'].map(key_indicators)
    
    # Remove missing values
    df_long = df_long.dropna(subset=['Value'])
    print(f"After removing missing values: {df_long.shape}")
    
    # Sort
    df_long = df_long.sort_values(['Country', 'Indicator Code', 'Year'])
    
    # Save
    df_long.to_csv('cleaned_datasets/wdi_indicators_clean.csv', index=False)
    print(f"✅ Saved: {df_long.shape[0]} rows, {df_long.shape[1]} columns")
    
    # Also create a wide version for easier analysis
    df_wide = df_long.pivot_table(
        index=['Country', 'Country_Code', 'Country_Group', 'Year'],
        columns='Indicator_Short',
        values='Value',
        aggfunc='first'
    ).reset_index()
    
    df_wide.to_csv('cleaned_datasets/wdi_indicators_wide_clean.csv', index=False)
    print(f"✅ Also saved wide format: {df_wide.shape[0]} rows, {df_wide.shape[1]} columns")
    
    log_cleaning_step(
        "WDI Main Data",
        f"Original: {original_shape}\n"
        f"Filtered to {len(key_indicators)} key indicators\n"
        f"Converted to long format\n"
        f"Filtered to 1950-2022\n"
        f"Standardized country names\n"
        f"Added country groups\n"
        f"Final long: {df_long.shape}\n"
        f"Final wide: {df_wide.shape}\n"
        f"Indicators: {', '.join(key_indicators.values())}"
    )
    
    return df_long, df_wide

def clean_wpp_demographics():
    """Clean WPP Demographics dataset"""
    print_section("Cleaning WPP Demographics")
    
    df = pd.read_csv('datasets/WPP-Demographic_Indicators_MediumWPP.csv')
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Rename columns
    df = df.rename(columns={
        'Location': 'Country',
        'ISO3_code': 'Country_Code',
        'Time': 'Year'
    })
    
    # Filter to 1950-2022
    df = df[(df['Year'] >= 1950) & (df['Year'] <= 2022)]
    print(f"After filtering to 1950-2022: {df.shape}")
    
    # Filter to country-level data (exclude regional aggregates)
    # Country-level data has ISO codes
    if 'LocTypeID' in df.columns:
        df = df[df['LocTypeID'] == 4]  # 4 = Country/Area
        print(f"After filtering to country-level: {df.shape}")
    
    # Standardize country names
    df['Country'] = df['Country'].apply(standardize_country_name)
    
    # Add country group
    df['Country_Group'] = df['Country'].apply(get_country_group)
    
    # Keep key demographic indicators
    key_cols = [
        'Country', 'Country_Code', 'Country_Group', 'Year',
        'TPopulation1July', 'PopDensity', 'MedianAgePop',
        'CBR', 'CDR', 'TFR', 'LEx', 'LExMale', 'LExFemale',
        'IMR', 'PopGrowthRate'
    ]
    
    # Filter to columns that exist
    key_cols = [col for col in key_cols if col in df.columns]
    df = df[key_cols]
    
    # Rename for clarity
    rename_dict = {
        'TPopulation1July': 'Total_Population',
        'PopDensity': 'Population_Density',
        'MedianAgePop': 'Median_Age',
        'CBR': 'Crude_Birth_Rate',
        'CDR': 'Crude_Death_Rate',
        'TFR': 'Total_Fertility_Rate',
        'LEx': 'Life_Expectancy',
        'LExMale': 'Life_Expectancy_Male',
        'LExFemale': 'Life_Expectancy_Female',
        'IMR': 'Infant_Mortality_Rate',
        'PopGrowthRate': 'Population_Growth_Rate'
    }
    df = df.rename(columns={k: v for k, v in rename_dict.items() if k in df.columns})
    
    # Save
    df.to_csv('cleaned_datasets/wpp_demographics_clean.csv', index=False)
    print(f"✅ Saved: {df.shape[0]} rows, {df.shape[1]} columns")
    
    log_cleaning_step(
        "WPP Demographics",
        f"Original: {original_shape}\n"
        f"Filtered to 1950-2022\n"
        f"Filtered to country-level data\n"
        f"Standardized country names\n"
        f"Added country groups\n"
        f"Selected key demographic indicators\n"
        f"Final: {df.shape}"
    )
    
    return df

def clean_wup_urbanization():
    """Clean WUP Urbanization dataset"""
    print_section("Cleaning WUP Urbanization")
    
    df = pd.read_csv('datasets/WUP-Urbanization.csv')
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Rename columns
    df = df.rename(columns={
        'Location': 'Country',
        'ISO3_Code': 'Country_Code',
        'Year': 'Year'
    })
    
    # Filter to 1950-2022
    df = df[(df['Year'] >= 1950) & (df['Year'] <= 2022)]
    print(f"After filtering to 1950-2022: {df.shape}")
    
    # Filter to country-level and Total category
    if 'LocType' in df.columns:
        df = df[df['LocType'] == 4]  # Country/Area
    
    if 'Category' in df.columns:
        # Keep only total level data
        df = df[df['Category'] == 'Total (level 2)']
        print(f"After filtering to total level: {df.shape}")
    
    # Standardize country names
    df['Country'] = df['Country'].apply(standardize_country_name)
    
    # Add country group
    df['Country_Group'] = df['Country'].apply(get_country_group)
    
    # Keep key columns
    key_cols = [
        'Country', 'Country_Code', 'Country_Group', 'Year',
        'Pop', 'percPop', 'Pop_rate'
    ]
    
    key_cols = [col for col in key_cols if col in df.columns]
    df = df[key_cols]
    
    # Rename for clarity
    rename_dict = {
        'Pop': 'Urban_Population',
        'percPop': 'Urban_Population_Percent',
        'Pop_rate': 'Urbanization_Rate'
    }
    df = df.rename(columns={k: v for k, v in rename_dict.items() if k in df.columns})
    
    # Remove missing values
    value_cols = [col for col in df.columns if col not in ['Country', 'Country_Code', 'Country_Group', 'Year']]
    df = df.dropna(subset=value_cols, how='all')
    
    # Save
    df.to_csv('cleaned_datasets/wup_urbanization_clean.csv', index=False)
    print(f"✅ Saved: {df.shape[0]} rows, {df.shape[1]} columns")
    
    log_cleaning_step(
        "WUP Urbanization",
        f"Original: {original_shape}\n"
        f"Filtered to 1950-2022\n"
        f"Filtered to country-level data\n"
        f"Filtered to total category\n"
        f"Standardized country names\n"
        f"Added country groups\n"
        f"Final: {df.shape}"
    )
    
    return df

def create_summary_report(datasets):
    """Create a summary report of cleaned datasets"""
    print_section("CLEANING SUMMARY REPORT")
    
    summary_data = []
    for name, df in datasets.items():
        if df is not None and not df.empty:
            target_countries = df[df['Country_Group'] != 'Other']['Country'].nunique() if 'Country_Group' in df.columns else 0
            years = df['Year'].nunique() if 'Year' in df.columns else 0
            
            summary_data.append({
                'Dataset': name,
                'Rows': f"{len(df):,}",
                'Columns': df.shape[1],
                'Years': years,
                'Target Countries': target_countries,
                'Filename': f"{name.lower().replace(' ', '_')}_clean.csv"
            })
    
    summary_df = pd.DataFrame(summary_data)
    print(summary_df.to_string(index=False))
    
    # Save summary
    summary_df.to_csv('cleaned_datasets/cleaning_summary.csv', index=False)
    print("\n✅ Summary saved to: cleaned_datasets/cleaning_summary.csv")
    
    # Country coverage report
    print("\n" + "="*80)
    print(" COUNTRY COVERAGE IN TARGET GROUPS")
    print("="*80 + "\n")
    
    for group, countries in COUNTRY_GROUPS.items():
        print(f"\n{group}:")
        for country in countries:
            coverage = []
            for name, df in datasets.items():
                if df is not None and 'Country' in df.columns:
                    if country in df['Country'].values:
                        coverage.append(name)
            print(f"  {country}: {', '.join(coverage) if coverage else 'NOT FOUND'}")

def main():
    """Main cleaning pipeline"""
    
    print_section("DATA CLEANING PIPELINE")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Output directory: cleaned_datasets/")
    
    # Initialize log
    with open('cleaned_datasets/cleaning_log.txt', 'w') as f:
        f.write(f"DATA CLEANING LOG\n")
        f.write(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"="*80 + "\n")
    
    # Clean each dataset
    datasets = {}
    
    try:
        datasets['Maddison GDP'] = clean_maddison_gdp()
    except Exception as e:
        print(f"❌ Error cleaning Maddison GDP: {e}")
        datasets['Maddison GDP'] = None
    
    try:
        datasets['Maddison Population'] = clean_maddison_population()
    except Exception as e:
        print(f"❌ Error cleaning Maddison Population: {e}")
        datasets['Maddison Population'] = None
    
    try:
        datasets['OECD Well-Being'] = clean_oecd_wellbeing()
    except Exception as e:
        print(f"❌ Error cleaning OECD: {e}")
        datasets['OECD Well-Being'] = None
    
    try:
        datasets['WHO Suicide'] = clean_who_suicide()
    except Exception as e:
        print(f"❌ Error cleaning WHO: {e}")
        datasets['WHO Suicide'] = None
    
    try:
        wdi_long, wdi_wide = clean_wdi_data()
        datasets['WDI Indicators'] = wdi_long
        datasets['WDI Wide'] = wdi_wide
    except Exception as e:
        print(f"❌ Error cleaning WDI: {e}")
        datasets['WDI Indicators'] = None
    
    try:
        datasets['WPP Demographics'] = clean_wpp_demographics()
    except Exception as e:
        print(f"❌ Error cleaning WPP: {e}")
        datasets['WPP Demographics'] = None
    
    try:
        datasets['WUP Urbanization'] = clean_wup_urbanization()
    except Exception as e:
        print(f"❌ Error cleaning WUP: {e}")
        datasets['WUP Urbanization'] = None
    
    # Create summary report
    create_summary_report(datasets)
    
    print_section("CLEANING COMPLETE")
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"\nCleaned datasets saved to: cleaned_datasets/")
    print(f"Cleaning log saved to: cleaned_datasets/cleaning_log.txt")
    print(f"Summary report saved to: cleaned_datasets/cleaning_summary.csv")

if __name__ == "__main__":
    main()
