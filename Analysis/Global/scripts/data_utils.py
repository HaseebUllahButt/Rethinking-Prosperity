"""
Data utility functions for analysis pipeline
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')


def load_data_with_quality_check(filepath, min_coverage=0.5, country_list=None):
    """
    Load data file and assess quality
    
    Args:
        filepath: Path to data file
        min_coverage: Minimum data coverage required (0-1)
        country_list: List of expected countries
    
    Returns:
        DataFrame if quality check passes, None otherwise
    """
    filepath = Path(filepath)
    
    if not filepath.exists():
        print(f"❌ File not found: {filepath}")
        return None
    
    print(f"\n📂 Loading: {filepath.name}")
    print(f"   Size: {filepath.stat().st_size / (1024*1024):.1f} MB")
    
    try:
        df = pd.read_csv(filepath)
        print(f"   ✓ Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
        
        # Check for country column
        country_cols = [c for c in ['ISO3', 'Code', 'Country_Code', 'iso3'] if c in df.columns]
        if country_cols:
            country_col = country_cols[0]
            unique_countries = df[country_col].nunique()
            print(f"   ✓ Countries: {unique_countries}")
            
            if country_list:
                coverage = len(set(df[country_col]) & set(country_list)) / len(country_list)
                print(f"   ✓ Coverage: {coverage:.1%}")
                if coverage < min_coverage:
                    print(f"   ⚠ Coverage below minimum ({min_coverage:.0%})")
        
        # Check temporal coverage
        year_cols = [c for c in ['Year', 'year'] if c in df.columns]
        if year_cols:
            year_col = year_cols[0]
            year_min, year_max = df[year_col].min(), df[year_col].max()
            print(f"   ✓ Time range: {year_min:.0f}-{year_max:.0f}")
        
        # Check missing values
        missing_pct = (df.isnull().sum().sum() / df.size) * 100
        print(f"   ✓ Missing: {missing_pct:.1f}%")
        
        return df
        
    except Exception as e:
        print(f"   ❌ Error loading file: {e}")
        return None


def filter_by_country_list(df, country_list, country_col='ISO3'):
    """
    Filter dataframe to include only specified countries
    
    Args:
        df: Input dataframe
        country_list: List of ISO3 country codes
        country_col: Name of country column
    
    Returns:
        Filtered dataframe
    """
    if country_col not in df.columns:
        # Try to find country column
        possible_cols = ['ISO3', 'Code', 'Country_Code', 'iso3']
        for col in possible_cols:
            if col in df.columns:
                country_col = col
                break
        else:
            print(f"⚠ No country column found. Available: {df.columns.tolist()}")
            return df
    
    initial_countries = df[country_col].nunique()
    filtered = df[df[country_col].isin(country_list)].copy()
    final_countries = filtered[country_col].nunique()
    
    print(f"✓ Filtered: {initial_countries} → {final_countries} countries")
    print(f"  Rows: {len(df):,} → {len(filtered):,}")
    
    return filtered


def assess_data_quality(df, name="Dataset"):
    """
    Comprehensive data quality assessment
    
    Args:
        df: DataFrame to assess
        name: Name of dataset for reporting
    
    Returns:
        Dictionary with quality metrics
    """
    print(f"\n{'='*60}")
    print(f"DATA QUALITY ASSESSMENT: {name}")
    print(f"{'='*60}")
    
    quality = {}
    
    # Basic info
    quality['rows'] = len(df)
    quality['columns'] = len(df.columns)
    print(f"Shape: {quality['rows']:,} rows × {quality['columns']} columns")
    
    # Missing values
    missing = df.isnull().sum()
    total_missing = missing.sum()
    quality['missing_total'] = total_missing
    quality['missing_pct'] = (total_missing / df.size) * 100
    
    print(f"\nMissing Values: {total_missing:,} ({quality['missing_pct']:.1f}%)")
    if total_missing > 0:
        top_missing = missing[missing > 0].sort_values(ascending=False).head(5)
        print("  Top 5 columns with missing:")
        for col, count in top_missing.items():
            pct = (count / len(df)) * 100
            print(f"    {col}: {count:,} ({pct:.1f}%)")
    
    # Data types
    print(f"\nData Types:")
    dtypes = df.dtypes.value_counts()
    for dtype, count in dtypes.items():
        print(f"  {dtype}: {count} columns")
    
    # Duplicates
    duplicates = df.duplicated().sum()
    quality['duplicates'] = duplicates
    if duplicates > 0:
        print(f"\n⚠ Duplicate rows: {duplicates:,}")
    
    # Numeric column statistics
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        print(f"\nNumeric Columns: {len(numeric_cols)}")
        print(f"  Range of values:")
        for col in numeric_cols[:5]:  # Show first 5
            valid_data = df[col].dropna()
            if len(valid_data) > 0:
                print(f"    {col}: [{valid_data.min():.2f}, {valid_data.max():.2f}]")
    
    print(f"\n{'='*60}\n")
    
    return quality


def interpolate_time_series(df, value_cols, max_gap=5, group_by=['ISO3']):
    """
    Interpolate missing values in time series data
    
    Args:
        df: DataFrame with time series data
        value_cols: Columns to interpolate
        max_gap: Maximum gap size to interpolate (years)
        group_by: Columns to group by (usually country)
    
    Returns:
        DataFrame with interpolated values
    """
    if 'Year' not in df.columns:
        print("⚠ No 'Year' column found, skipping interpolation")
        return df
    
    df_interpolated = df.copy()
    
    print(f"\nInterpolating time series (max gap: {max_gap} years)...")
    
    for col in value_cols:
        if col not in df.columns:
            continue
        
        missing_before = df[col].isnull().sum()
        
        # Interpolate within each group (country)
        df_interpolated[col] = df_interpolated.groupby(group_by)[col].transform(
            lambda x: x.interpolate(method='linear', limit=max_gap, limit_area='inside')
        )
        
        missing_after = df_interpolated[col].isnull().sum()
        filled = missing_before - missing_after
        
        if filled > 0:
            print(f"  {col}: Filled {filled:,} values")
    
    return df_interpolated


def save_with_info(df, filepath, description=""):
    """
    Save dataframe with metadata information
    
    Args:
        df: DataFrame to save
        filepath: Output path
        description: Description of the data
    """
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    df.to_csv(filepath, index=False)
    
    size_mb = filepath.stat().st_size / (1024*1024)
    print(f"\n✓ Saved: {filepath.name}")
    print(f"  Location: {filepath.parent}")
    print(f"  Size: {size_mb:.1f} MB")
    print(f"  Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    if description:
        print(f"  Description: {description}")
