import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Get script directory and project root
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

print("="*70)
print("WEALTH INEQUALITY - RAW WID DATA ANALYSIS")
print("Late Capitalism & PCA Groups")
print("="*70)

# Load PCA classification - use absolute path
pca_path = PROJECT_ROOT / 'data' / 'processed' / 'global_classification_refined.csv'
df_pca = pd.read_csv(pca_path)

# Select representative countries from each group
countries_by_group = {
    'High Cost Cap (Low Inst, Low Soc)': ['US', 'GB', 'CA', 'AU', 'AR'],
    'Traditional (Low Inst, High Soc)': ['IN', 'PK', 'BD', 'NG', 'KE'],
    'Nordic Paradox (Gradual Development)': ['SE', 'NO', 'FI', 'DE', 'AT'],
    'Developmental Strain (Compressed Modernization)': ['CN', 'JP', 'KR', 'VN', 'PL'],
    'Ideal (High Inst, High Soc)': ['NZ', 'SG', 'CR', 'UY']
}

print("\n1. Processing WID Raw Data for Selected Countries...")
print("   (Selective loading - WID uses semicolon delimiters)")

wid_path = PROJECT_ROOT / 'data' / 'raw' / 'wid_all_data'
results = []

for group, countries in countries_by_group.items():
    print(f"\n   {group}:")
    
    for country in countries:
        country_file = wid_path / f'WID_data_{country}.csv'
        
        if not country_file.exists():
            print(f"   ✗ {country}: No data file")
            continue
        
        try:
            # Load with semicolon delimiter
            df_country = pd.read_csv(country_file, sep=';', low_memory=False)
            
            # Filter for recent years (2010+) and key variables
            df_recent = df_country[df_country['year'] >= 2010].copy()
            
            # Look for Gini and top percentile shares in variable names
            # WID variables: sptinc = pre-tax income, sdiinc = post-tax, shweal = wealth
            # percentile: p90p100 = top 10%, p99p100 = top 1%, p0p50 = bottom 50%
            
            # Get top 10% income share (pre-tax)
            top10_income = df_recent[
                (df_recent['variable'].str.contains('sptinc', na=False)) &
                (df_recent['percentile'] == 'p90p100')
            ]
            
            # Get Gini (if available)
            gini_data = df_recent[df_recent['variable'].str.contains('gini', case=False, na=False)]
            
            if len(top10_income) > 0:
                latest_year = top10_income['year'].max()
                top10_value = top10_income[top10_income['year'] == latest_year]['value'].mean()
            else:
                latest_year = None
                top10_value = None
            
            gini_value = gini_data['value'].mean() if len(gini_data) > 0 else None
            
            if top10_value is not None or gini_value is not None:
                results.append({
                    'Country': country,
                    'Group': group,
                    'Gini': gini_value,
                    'Top10_Income_Share': top10_value,
                    'Latest_Year': latest_year,
                    'Total_Records': len(df_country)
                })
                
                print(f"   ✓ {country}: Top10%={top10_value:.1f if top10_value else 'N/A'}%, " +
                      f"Gini={gini_value:.3f if gini_value else 'N/A'}, Year={latest_year}")
            else:
                print(f"   ✗ {country}: {len(df_country)} records but no key metrics")
                
        except Exception as e:
            print(f"   ✗ {country}: Error - {str(e)[:60]}")

# Create results dataframe
print("\n2. Compiling Results...")
df_results = pd.DataFrame(results)
print(f"   Total countries with data: {len(df_results)}")

if len(df_results) > 0:
    # Save results - use script directory
    output_file = SCRIPT_DIR / 'data' / 'wid_pca_analysis_results.csv'
    output_file.parent.mkdir(exist_ok=True)
    df_results.to_csv(output_file, index=False)
    print(f"   ✓ Saved to {output_file}")
    
    # Group analysis
    print("\n3. Group-Level Analysis:")
    print("="*70)
    
    for group in countries_by_group.keys():
        group_data = df_results[df_results['Group'] == group]
        
        if len(group_data) == 0:
            continue
            
        print(f"\n{group}")
        print(f"   Countries with data: {len(group_data)}")
        print(f"   Countries: {', '.join(group_data['Country'].tolist())}")
        
        if group_data['Top10_Income_Share'].notna().sum() > 0:
            avg_top10 = group_data['Top10_Income_Share'].mean()
            print(f"   Top 10% income share (avg): {avg_top10:.1f}%")
            print(f"   Range: {group_data['Top10_Income_Share'].min():.1f}% - {group_data['Top10_Income_Share'].max():.1f}%")
        
        if group_data['Gini'].notna().sum() > 0:
            avg_gini = group_data['Gini'].mean()
            print(f"   Gini (avg): {avg_gini:.3f}")
    
    # Overall comparison
    print("\n" + "="*70)
    print("INEQUALITY RANKING:")
    print("="*70)
    
    # By top 10% share
    top10_sorted = df_results.dropna(subset=['Top10_Income_Share']).sort_values('Top10_Income_Share', ascending=False)
    if len(top10_sorted) > 0:
        print("\nMost Unequal (Top 10% Income Share):")
        for i, row in top10_sorted.head(5).iterrows():
            print(f"   {row['Country']} ({row['Group'][:20]}...): {row['Top10_Income_Share']:.1f}%")
        
        print("\nLeast Unequal (Top 10% Income Share):")
        for i, row in top10_sorted.tail(3).iterrows():
            print(f"   {row['Country']} ({row['Group'][:20]}...): {row['Top10_Income_Share']:.1f}%")
    
    # Group averages
    print("\n" + "="*70)
    print("GROUP AVERAGES:")
    print("="*70)
    
    group_avg = df_results.groupby('Group').agg({
        'Top10_Income_Share': ['mean', 'count'],
        'Gini': ['mean', 'count']
    }).round(2)
    
    print("\nTop 10% Income Share by Group:")
    for group in group_avg.index:
        top10_mean = group_avg.loc[group, ('Top10_Income_Share', 'mean')]
        top10_count = group_avg.loc[group, ('Top10_Income_Share', 'count')]
        if not pd.isna(top10_mean):
            print(f"   {group[:40]}: {top10_mean:.1f}% (n={int(top10_count)})")

else:
    print("   No usable data extracted")

print("\n" + "="*70)
print("ANALYSIS COMPLETE")
print("="*70)
