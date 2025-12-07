#!/usr/bin/env python3
"""
Analyze indicator coverage across societal buffer countries.
Calculates coverage metrics for each indicator to support filtering decisions.
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path

# Societal buffer countries (36 total)
SOCIETAL_BUFFER_COUNTRIES = [
    # South Asia (4)
    'Bangladesh', 'India', 'Pakistan', 'Sri Lanka',
    # Southeast Asia (2)
    'Cambodia', 'Philippines',
    # Sub-Saharan Africa (13)
    'Angola', 'Botswana', 'Cameroon', 'Ethiopia', 'Ghana', 'Kenya', 
    'Malawi', 'Nigeria', 'Rwanda', 'Senegal', 'Tanzania', 'Uganda', 'Zambia',
    # Latin America (11)
    'Bolivia', 'Ecuador', 'El Salvador', 'Guatemala', 'Haiti', 'Honduras', 
    'Nicaragua', 'Paraguay', 'Peru', 'Dominican Republic', 'Jamaica',
    # Other (6)
    'Egypt', 'Indonesia', 'Jordan', 'Morocco', 'Thailand', 'Vietnam'
]

def load_dataset(file_path, country_col=None, year_col=None, value_cols=None):
    """Load dataset and identify structure."""
    try:
        df = pd.read_csv(file_path)
        
        # Auto-detect columns if not specified
        if country_col is None:
            country_candidates = ['Country', 'country', 'Entity', 'REF_AREA', 
                                'Reference_area', 'Location', 'ISO3']
            for col in country_candidates:
                if col in df.columns:
                    country_col = col
                    break
        
        if year_col is None:
            year_candidates = ['Year', 'year', 'TIME_PERIOD', 'Time']
            for col in year_candidates:
                if col in df.columns:
                    year_col = col
                    break
        
        return df, country_col, year_col
    except Exception as e:
        print(f"  ✗ Error loading {file_path}: {e}")
        return None, None, None

def calculate_coverage(df, indicator_col, country_col, year_col, indicator_name):
    """Calculate coverage metrics for an indicator."""
    if df is None or country_col is None:
        return None
    
    # Filter for societal buffer countries
    buffer_data = df[df[country_col].isin(SOCIETAL_BUFFER_COUNTRIES)]
    
    if len(buffer_data) == 0:
        return {
            'indicator': indicator_name,
            'countries_covered': 0,
            'country_coverage_pct': 0.0,
            'years_covered': 0,
            'year_range': 'N/A',
            'total_data_points': 0,
            'avg_years_per_country': 0.0,
            'completeness_score': 0.0
        }
    
    # Count unique countries
    countries_covered = buffer_data[country_col].nunique()
    country_coverage_pct = (countries_covered / len(SOCIETAL_BUFFER_COUNTRIES)) * 100
    
    # Count years if available
    if year_col and year_col in buffer_data.columns:
        years_covered = buffer_data[year_col].nunique()
        year_min = buffer_data[year_col].min()
        year_max = buffer_data[year_col].max()
        year_range = f"{year_min}-{year_max}"
        avg_years_per_country = len(buffer_data) / countries_covered if countries_covered > 0 else 0
    else:
        years_covered = 0
        year_range = 'N/A'
        avg_years_per_country = 0
    
    # Total data points
    total_data_points = len(buffer_data)
    
    # Completeness score (0-100): weighted average of country coverage and temporal coverage
    # 70% weight on country coverage, 30% on temporal density
    temporal_score = min(100, (avg_years_per_country / 20) * 100) if avg_years_per_country > 0 else 0
    completeness_score = (0.7 * country_coverage_pct) + (0.3 * temporal_score)
    
    return {
        'indicator': indicator_name,
        'countries_covered': countries_covered,
        'country_coverage_pct': round(country_coverage_pct, 1),
        'years_covered': years_covered,
        'year_range': year_range,
        'total_data_points': total_data_points,
        'avg_years_per_country': round(avg_years_per_country, 1),
        'completeness_score': round(completeness_score, 1)
    }

def analyze_maddison_gdp():
    """Analyze Maddison GDP coverage."""
    print("\n" + "="*70)
    print("📊 MADDISON GDP")
    print("="*70)
    
    df, country_col, year_col = load_dataset(
        '../../societal_buffer_v2/maddison_gdp.csv',
        country_col='Entity',
        year_col='Year'
    )
    
    if df is None:
        return []
    
    coverage = calculate_coverage(df, 'GDP per capita', country_col, year_col, 'GDP per capita')
    
    print(f"  Indicator: GDP per capita")
    print(f"  Countries: {coverage['countries_covered']}/36 ({coverage['country_coverage_pct']}%)")
    print(f"  Year range: {coverage['year_range']}")
    print(f"  Data points: {coverage['total_data_points']}")
    print(f"  Completeness: {coverage['completeness_score']}/100")
    
    return [coverage]

def analyze_maddison_population():
    """Analyze Maddison Population coverage."""
    print("\n" + "="*70)
    print("📊 MADDISON POPULATION")
    print("="*70)
    
    df, country_col, year_col = load_dataset(
        '../../societal_buffer_v2/maddison_population.csv',
        country_col='name',
        year_col=None  # Years are columns
    )
    
    if df is None:
        return []
    
    # For wide format, reshape to long format
    id_cols = ['geo', 'name']
    year_cols = [col for col in df.columns if col not in id_cols]
    df_long = df.melt(id_vars=id_cols, value_vars=year_cols, var_name='Year', value_name='Population')
    df_long['Year'] = df_long['Year'].astype(int)
    
    coverage = calculate_coverage(df_long, 'Population', 'name', 'Year', 'Total Population')
    
    print(f"  Indicator: Total Population")
    print(f"  Countries: {coverage['countries_covered']}/36 ({coverage['country_coverage_pct']}%)")
    print(f"  Year range: {coverage['year_range']}")
    print(f"  Data points: {coverage['total_data_points']}")
    print(f"  Completeness: {coverage['completeness_score']}/100")
    
    return [coverage]

def analyze_wdi():
    """Analyze World Development Indicators coverage."""
    print("\n" + "="*70)
    print("📊 WORLD DEVELOPMENT INDICATORS (WDI)")
    print("="*70)
    print("  Analyzing 1500+ indicators... (this may take a minute)")
    
    # Load WDI metadata
    df_data, country_col, year_col = load_dataset(
        '../../societal_buffer_v2/wdi_data.csv',
        country_col='Country_Name',
        year_col=None  # Years are columns
    )
    
    df_series, _, _ = load_dataset('../../societal_buffer_v2/wdi_series_metadata.csv')
    
    if df_data is None:
        return []
    
    # Get unique indicators
    indicators = df_data['Indicator_Name'].unique()
    print(f"  Total indicators found: {len(indicators)}")
    
    # Reshape from wide to long format
    id_cols = ['Country_Name', 'Country_Code', 'Indicator_Name', 'Indicator_Code']
    year_cols = [col for col in df_data.columns if col not in id_cols]
    
    coverage_list = []
    
    for i, indicator in enumerate(indicators):
        if (i + 1) % 100 == 0:
            print(f"  Progress: {i+1}/{len(indicators)}")
        
        indicator_data = df_data[df_data['Indicator_Name'] == indicator]
        # Melt to long format
        df_long = indicator_data.melt(id_vars=id_cols, value_vars=year_cols, var_name='Year', value_name='Value')
        df_long['Year'] = df_long['Year'].astype(int)
        df_long = df_long.dropna(subset=['Value'])  # Remove missing values
        
        coverage = calculate_coverage(df_long, 'Value', 'Country_Name', 'Year', indicator)
        coverage['source'] = 'WDI'
        coverage_list.append(coverage)
    
    # Summary statistics
    df_coverage = pd.DataFrame(coverage_list)
    print(f"\n  Coverage Summary:")
    print(f"    Mean country coverage: {df_coverage['country_coverage_pct'].mean():.1f}%")
    print(f"    Median country coverage: {df_coverage['country_coverage_pct'].median():.1f}%")
    print(f"    Indicators with >80% coverage: {len(df_coverage[df_coverage['country_coverage_pct'] >= 80])}")
    print(f"    Indicators with >50% coverage: {len(df_coverage[df_coverage['country_coverage_pct'] >= 50])}")
    print(f"    Indicators with <20% coverage: {len(df_coverage[df_coverage['country_coverage_pct'] < 20])}")
    
    return coverage_list

def analyze_who_suicide():
    """Analyze WHO Suicide Rate coverage."""
    print("\n" + "="*70)
    print("📊 WHO SUICIDE RATE")
    print("="*70)
    
    df, country_col, year_col = load_dataset(
        '../../societal_buffer_v2/who_suicide_rate.csv',
        country_col='Entity',
        year_col='Year'
    )
    
    if df is None:
        return []
    
    # Check column names
    value_cols = [col for col in df.columns if col not in [country_col, year_col, 'ISO3']]
    print(f"  Found {len(value_cols)} indicator(s)")
    
    coverage_list = []
    for col in value_cols:
        coverage = calculate_coverage(df, col, country_col, year_col, col)
        coverage['source'] = 'WHO'
        coverage_list.append(coverage)
        
        print(f"  Indicator: {col}")
        print(f"    Countries: {coverage['countries_covered']}/36 ({coverage['country_coverage_pct']}%)")
        print(f"    Completeness: {coverage['completeness_score']}/100")
    
    return coverage_list

def analyze_wpp_demographics():
    """Analyze UN World Population Prospects coverage."""
    print("\n" + "="*70)
    print("📊 UN WORLD POPULATION PROSPECTS (WPP)")
    print("="*70)
    
    df, country_col, year_col = load_dataset(
        '../../societal_buffer_v2/wpp_demographics.csv',
        country_col='Location',
        year_col='Time'
    )
    
    if df is None:
        return []
    
    # Identify indicator columns (exclude metadata columns)
    meta_cols = [country_col, year_col, 'ISO3_code', 'ISO2_code', 'SDMX_code', 
                 'LocTypeName', 'LocTypeID', 'ParentID', 'VarID', 'Variant', 
                 'MidPeriod', 'SexID', 'Sex', 'AgeGrpStart', 'AgeGrpSpan', 'notes']
    indicator_cols = [col for col in df.columns if col not in meta_cols]
    
    print(f"  Total indicators found: {len(indicator_cols)}")
    
    coverage_list = []
    for col in indicator_cols[:20]:  # Sample first 20 for speed
        coverage = calculate_coverage(df, col, country_col, year_col, col)
        coverage['source'] = 'WPP'
        coverage_list.append(coverage)
    
    if len(indicator_cols) > 20:
        print(f"  (Analyzed first 20 indicators as sample)")
    
    # Summary
    df_coverage = pd.DataFrame(coverage_list)
    print(f"\n  Coverage Summary (sample):")
    print(f"    Mean country coverage: {df_coverage['country_coverage_pct'].mean():.1f}%")
    print(f"    Mean completeness: {df_coverage['completeness_score'].mean():.1f}/100")
    
    return coverage_list

def analyze_wup_urbanization():
    """Analyze UN World Urbanization Prospects coverage."""
    print("\n" + "="*70)
    print("📊 UN WORLD URBANIZATION PROSPECTS (WUP)")
    print("="*70)
    
    df, country_col, year_col = load_dataset(
        '../../societal_buffer_v2/wup_urbanization.csv',
        country_col='Location',
        year_col='Year'
    )
    
    if df is None:
        return []
    
    # Identify indicator columns
    meta_cols = [country_col, year_col, 'ISO3', 'Region', 'Notes']
    indicator_cols = [col for col in df.columns if col not in meta_cols]
    
    print(f"  Total indicators found: {len(indicator_cols)}")
    
    coverage_list = []
    for col in indicator_cols:
        coverage = calculate_coverage(df, col, country_col, year_col, col)
        coverage['source'] = 'WUP'
        coverage_list.append(coverage)
    
    # Summary
    df_coverage = pd.DataFrame(coverage_list)
    print(f"\n  Coverage Summary:")
    print(f"    Mean country coverage: {df_coverage['country_coverage_pct'].mean():.1f}%")
    print(f"    Mean completeness: {df_coverage['completeness_score'].mean():.1f}/100")
    
    return coverage_list

def main():
    """Main analysis pipeline."""
    print("="*70)
    print("COMPREHENSIVE INDICATOR COVERAGE ANALYSIS")
    print("Societal Buffer Countries: 36")
    print("="*70)
    
    all_coverage = []
    
    # Analyze each dataset
    all_coverage.extend(analyze_maddison_gdp())
    all_coverage.extend(analyze_maddison_population())
    all_coverage.extend(analyze_wdi())
    all_coverage.extend(analyze_who_suicide())
    all_coverage.extend(analyze_wpp_demographics())
    all_coverage.extend(analyze_wup_urbanization())
    
    # Create comprehensive coverage dataframe
    df_coverage = pd.DataFrame(all_coverage)
    
    # Load the categorized indicators to merge
    df_categorized = pd.read_csv('all_indicators_categorized.csv')
    
    # Merge coverage with categories
    df_final = df_categorized.merge(
        df_coverage, 
        left_on='indicator_name', 
        right_on='indicator',
        how='left'
    )
    
    # Drop duplicate indicator column
    if 'indicator' in df_final.columns:
        df_final = df_final.drop('indicator', axis=1)
    
    # Save comprehensive coverage report
    df_final.to_csv('indicators_with_coverage.csv', index=False)
    
    print("\n" + "="*70)
    print("OVERALL COVERAGE STATISTICS")
    print("="*70)
    print(f"Total indicators analyzed: {len(df_coverage)}")
    print(f"\nCountry Coverage Distribution:")
    print(f"  >90% coverage: {len(df_coverage[df_coverage['country_coverage_pct'] >= 90])}")
    print(f"  80-90% coverage: {len(df_coverage[(df_coverage['country_coverage_pct'] >= 80) & (df_coverage['country_coverage_pct'] < 90)])}")
    print(f"  50-80% coverage: {len(df_coverage[(df_coverage['country_coverage_pct'] >= 50) & (df_coverage['country_coverage_pct'] < 80)])}")
    print(f"  20-50% coverage: {len(df_coverage[(df_coverage['country_coverage_pct'] >= 20) & (df_coverage['country_coverage_pct'] < 50)])}")
    print(f"  <20% coverage: {len(df_coverage[df_coverage['country_coverage_pct'] < 20])}")
    
    print(f"\nCompleteness Score Distribution:")
    print(f"  Excellent (>80): {len(df_coverage[df_coverage['completeness_score'] >= 80])}")
    print(f"  Good (60-80): {len(df_coverage[(df_coverage['completeness_score'] >= 60) & (df_coverage['completeness_score'] < 80)])}")
    print(f"  Fair (40-60): {len(df_coverage[(df_coverage['completeness_score'] >= 40) & (df_coverage['completeness_score'] < 60)])}")
    print(f"  Poor (<40): {len(df_coverage[df_coverage['completeness_score'] < 40])}")
    
    # Export filtered subsets
    high_coverage = df_final[df_final['country_coverage_pct'] >= 80]
    high_coverage.to_csv('indicators_high_coverage.csv', index=False)
    print(f"\n✓ High coverage indicators (≥80%): {len(high_coverage)} saved to indicators_high_coverage.csv")
    
    medium_coverage = df_final[df_final['country_coverage_pct'] >= 50]
    medium_coverage.to_csv('indicators_medium_coverage.csv', index=False)
    print(f"✓ Medium+ coverage indicators (≥50%): {len(medium_coverage)} saved to indicators_medium_coverage.csv")
    
    print(f"\n✓ Complete coverage report: indicators_with_coverage.csv")
    
    # Create summary JSON
    summary = {
        'total_indicators': len(df_coverage),
        'coverage_distribution': {
            'excellent_90plus': int(len(df_coverage[df_coverage['country_coverage_pct'] >= 90])),
            'good_80to90': int(len(df_coverage[(df_coverage['country_coverage_pct'] >= 80) & (df_coverage['country_coverage_pct'] < 90)])),
            'fair_50to80': int(len(df_coverage[(df_coverage['country_coverage_pct'] >= 50) & (df_coverage['country_coverage_pct'] < 80)])),
            'poor_20to50': int(len(df_coverage[(df_coverage['country_coverage_pct'] >= 20) & (df_coverage['country_coverage_pct'] < 50)])),
            'very_poor_below20': int(len(df_coverage[df_coverage['country_coverage_pct'] < 20]))
        },
        'completeness_distribution': {
            'excellent_80plus': int(len(df_coverage[df_coverage['completeness_score'] >= 80])),
            'good_60to80': int(len(df_coverage[(df_coverage['completeness_score'] >= 60) & (df_coverage['completeness_score'] < 80)])),
            'fair_40to60': int(len(df_coverage[(df_coverage['completeness_score'] >= 40) & (df_coverage['completeness_score'] < 60)])),
            'poor_below40': int(len(df_coverage[df_coverage['completeness_score'] < 40]))
        },
        'mean_coverage_pct': float(df_coverage['country_coverage_pct'].mean()),
        'median_coverage_pct': float(df_coverage['country_coverage_pct'].median()),
        'mean_completeness': float(df_coverage['completeness_score'].mean())
    }
    
    with open('coverage_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    print(f"✓ Coverage summary: coverage_summary.json")
    
    print("\n" + "="*70)
    print("✅ COVERAGE ANALYSIS COMPLETE")
    print("="*70)
    print("\nNext steps:")
    print("1. Review indicators_high_coverage.csv for best indicators")
    print("2. Use coverage metrics to filter indicators")
    print("3. Consider completeness_score for overall quality assessment")

if __name__ == '__main__':
    main()
