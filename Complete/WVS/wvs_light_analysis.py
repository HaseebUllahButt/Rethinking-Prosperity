import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette('Set2')

print("="*70)
print("WVS CRITICAL ANALYSIS - LIGHT MODE (No Heavy Visuals)")
print("="*70)

# Load PCA classification first to check columns
print("\n1. Loading PCA Classification...")
pca_path = '/home/haseeb/Downloads/WDI_CSV/data/processed/global_classification_refined.csv'
df_pca = pd.read_csv(pca_path)
print(f"   Shape: {df_pca.shape}")

# Use 'Group' column (not 'Category')
group_col = 'Group'
print(f"   Using column: '{group_col}'")
print(f"\n   Groups found:")
print(df_pca[group_col].value_counts())

# Load MINIMAL WVS data (just 50K rows) - correct path
print("\n2. Loading WVS data (MINIMAL - 50K rows only)...")
wvs_path = 'data/wvs_subset.csv'  # Correct path (no ../)
try:
    df = pd.read_csv(wvs_path, nrows=50000)
    print(f"   Loaded: {len(df):,} responses")
    print(f"   Countries: {df['COUNTRY_ALPHA'].nunique()}")
    print(f"   Sample columns: {list(df.columns[:15])}")
except Exception as e:
    print(f"   Error loading WVS: {e}")
    print(f"   Trying alternative path...")
    try:
        wvs_path = '../data/raw/WVS.csv'
        df = pd.read_csv(wvs_path, nrows=50000)
        print(f"   Loaded from raw: {len(df):,} responses")
    except Exception as e2:
        print(f"   Also failed: {e2}")
        df = None

# ANALYSIS 1: Family Importance (NO VISUALS)
print("\n3. Family Importance Analysis...")
if df is not None and 'A001' in df.columns:
    df_family = df[['COUNTRY_ALPHA', 'A001']].dropna()
    df_family['Family_Score'] = 5 - df_family['A001']  # Invert scale
    
    family_avg = df_family.groupby('COUNTRY_ALPHA')['Family_Score'].mean().sort_values(ascending=False)
    print(f"\n   Top 10 countries by family importance:")
    print(family_avg.head(10))
    
    # Merge with groups
    if group_col:
        family_by_country = family_avg.reset_index()
        family_by_country.columns = ['ISO3', 'Family_Score']
        family_merged = family_by_country.merge(
            df_pca[['ISO3', group_col]], 
            on='ISO3', 
            how='left'
        )
        
        group_stats = family_merged.groupby(group_col)['Family_Score'].agg(['mean', 'count'])
        print(f"\n   Family importance by group:")
        print(group_stats.sort_values('mean', ascending=False))
else:
    print("   A001 variable not found")

# ANALYSIS 2: Trust (NO VISUALS)
print("\n4. Trust Analysis...")
if df is not None and 'A165' in df.columns:
    df_trust = df[['COUNTRY_ALPHA', 'A165']].dropna()
    df_trust['Trust'] = (df_trust['A165'] == 1).astype(int)
    
    trust_avg = df_trust.groupby('COUNTRY_ALPHA')['Trust'].mean() * 100
    trust_avg = trust_avg.sort_values(ascending=False)
    print(f"\n   Top 10 countries by trust (%):")
    print(trust_avg.head(10))
    
    # Merge with groups
    if group_col:
        trust_by_country = trust_avg.reset_index()
        trust_by_country.columns = ['ISO3', 'Trust_Pct']
        trust_merged = trust_by_country.merge(
            df_pca[['ISO3', group_col]], 
            on='ISO3', 
            how='left'
        )
        
        group_stats = trust_merged.groupby(group_col)['Trust_Pct'].agg(['mean', 'count'])
        print(f"\n   Trust by group (%):")
        print(group_stats.sort_values('mean', ascending=False))
else:
    print("   A165 variable not found")

# ANALYSIS 3: Life Satisfaction (NO VISUALS)
print("\n5. Life Satisfaction Analysis...")
if df is not None and 'A170' in df.columns:
    df_sat = df[['COUNTRY_ALPHA', 'A170']].dropna()
    
    sat_avg = df_sat.groupby('COUNTRY_ALPHA')['A170'].mean().sort_values(ascending=False)
    print(f"\n   Top 10 countries by life satisfaction (1-10):")
    print(sat_avg.head(10))
    
    # Merge with groups
    if group_col:
        sat_by_country = sat_avg.reset_index()
        sat_by_country.columns = ['ISO3', 'Satisfaction']
        sat_merged = sat_by_country.merge(
            df_pca[['ISO3', group_col]], 
            on='ISO3', 
            how='left'
        )
        
        group_stats = sat_merged.groupby(group_col)['Satisfaction'].agg(['mean', 'count'])
        print(f"\n   Life satisfaction by group:")
        print(group_stats.sort_values('mean', ascending=False))
else:
    print("   A170 variable not found")

print("\n" + "="*70)
print("ANALYSIS COMPLETE - No heavy visuals to prevent crashes")
print("All results printed above")
print("="*70)
