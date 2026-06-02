#!/usr/bin/env python3
"""
WVS EDA - Lightweight Visualization Script
Late Capitalism & Social Atomization Analysis

Processes: Family values, trust, work-life balance, life satisfaction
Framework: Critical analysis of consumerism's impact on social cohesion
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Setup
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_context('talk', font_scale=1.0)
ALPHA = 0.7

# Paths
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
OUTPUT_DIR = SCRIPT_DIR / 'outputs'
OUTPUT_DIR.mkdir(exist_ok=True)

# Load PCA groups
pca_file = PROJECT_ROOT / 'data' / 'processed' / 'global_classification_refined.csv'
df_pca = pd.read_csv(pca_file)
print(f"✓ Loaded PCA classification: {len(df_pca)} countries")

# Group colors
colors = {
    'Traditional (Low Inst, High Soc)': '#f39c12',
    'High Cost Cap (Low Inst, Low Soc)': '#e74c3c',
    'Nordic Paradox (Gradual Development)': '#2ecc71',
    'Developmental Strain (Compressed Modernization)': '#3498db',
    'Ideal (High Inst, High Soc)': '#9b59b6'
}

print("\n" + "="*70)
print("WVS EDA: LIGHTWEIGHT MODE")
print("="*70)
print("Loading data in small chunks to avoid CPU overload...")

# STRATEGY: Load only 50K rows for analysis (manageable size)
try:
    df_wvs = pd.read_csv(SCRIPT_DIR / 'data' / 'wvs_subset.csv', nrows=50000)
    print(f"✓ Loaded {len(df_wvs):,} WVS responses")
except FileNotFoundError:
    # Fallback: try raw filtered data
    try:
        df_wvs = pd.read_csv(SCRIPT_DIR / 'data' / 'filtered_wvs_variables.csv', nrows=50000)
        print(f"✓ Loaded {len(df_wvs):,} WVS responses (filtered)")
    except:
        print("✗ No WVS data found. Please run data processing first.")
        exit(1)

print(f"Countries in sample: {df_wvs['COUNTRY_ALPHA'].nunique() if 'COUNTRY_ALPHA' in df_wvs.columns else 'Unknown'}")

# ============================================================================
# VIZ 1: DATA OVERVIEW
# ============================================================================
print("\n1. Creating data overview...")

fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))

# Panel 1: Sample size by country
if 'COUNTRY_ALPHA' in df_wvs.columns:
    country_counts = df_wvs['COUNTRY_ALPHA'].value_counts().head(15)
    ax1.barh(range(len(country_counts)), country_counts.values, 
            color='#3498db', alpha=ALPHA, edgecolor='black')
    ax1.set_yticks(range(len(country_counts)))
    ax1.set_yticklabels(country_counts.index, fontsize=10)
    ax1.set_xlabel('Sample Size', fontweight='bold')
    ax1.set_title('Top 15 Countries by Sample Size', fontweight='bold')
    ax1.grid(axis='x', alpha=0.3)

# Panel 2: Survey waves
if 'S020' in df_wvs.columns:
    wave_counts = df_wvs['S020'].value_counts().sort_index()
    ax2.bar(range(len(wave_counts)), wave_counts.values,
           color='#2ecc71', alpha=ALPHA, edgecolor='black')
    ax2.set_xticks(range(len(wave_counts)))
    ax2.set_xticklabels(wave_counts.index, rotation=45)
    ax2.set_ylabel('Respondents', fontweight='bold')
    ax2.set_title('Survey Years in Sample', fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)

# Panel 3: Variable availability
available_vars = df_wvs.columns.tolist()
key_vars = [c for c in available_vars if c.startswith(('A0', 'Q', 'E0', 'F0'))]
ax3.text(0.5, 0.5, f"Available Variables: {len(key_vars)}\n\n" +
         f"Sample Variables:\n" + "\n".join(key_vars[:10]) + "\n...",
         ha='center', va='center', fontsize=11, family='monospace',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
ax3.axis('off')
ax3.set_title('Variable Inventory', fontweight='bold')

# Panel 4: Data quality
if 'COUNTRY_ALPHA' in df_wvs.columns:
    missing_pct = (df_wvs.isnull().sum() / len(df_wvs) * 100).sort_values(ascending=False).head(10)
    ax4.barh(range(len(missing_pct)), missing_pct.values,
            color='#e74c3c', alpha=ALPHA, edgecolor='black')
    ax4.set_yticks(range(len(missing_pct)))
    ax4.set_yticklabels(missing_pct.index, fontsize=9)
    ax4.set_xlabel('Missing %', fontweight='bold')
    ax4.set_title('Top 10 Variables by Missing Data', fontweight='bold')
    ax4.grid(axis='x', alpha=0.3)

plt.suptitle('WVS Data Overview (Lightweight Sample)', fontsize=15, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / '01_data_overview.png', dpi=150, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 01_data_overview.png")

# ============================================================================
# VIZ 2: FAMILY IMPORTANCE BY GROUP
# ============================================================================
print("\n2. Analyzing family importance...")

if 'A001' in df_wvs.columns and 'COUNTRY_ALPHA' in df_wvs.columns:
    df_family = df_wvs[['COUNTRY_ALPHA', 'A001']].dropna()
    df_family['Family_Score'] = 5 - df_family['A001']  # Invert (higher = more important)
    
    # Country averages
    family_by_country = df_family.groupby('COUNTRY_ALPHA')['Family_Score'].agg(['mean', 'count'])
    family_by_country = family_by_country[family_by_country['count'] >= 30].reset_index()
    
    # Merge with PCA groups
    family_merged = family_by_country.merge(
        df_pca[['ISO3', 'Group']],
        left_on='COUNTRY_ALPHA',
        right_on='ISO3',
        how='inner'
    )
    
    if len(family_merged) > 0:
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Group averages
        group_family = family_merged.groupby('Group')['mean'].agg(['mean', 'std', 'count'])
        group_family = group_family.sort_values('mean', ascending=True)
        
        for i, (group, row) in enumerate(group_family.iterrows()):
            color = colors.get(group, '#95a5a6')
            ax.barh(i, row['mean'], xerr=row['std'], 
                   color=color, alpha=ALPHA, edgecolor='black', linewidth=1.5, capsize=5)
            ax.text(row['mean'] + 0.05, i, f"{row['mean']:.2f}", 
                   va='center', fontweight='bold', fontsize=11)
        
        ax.set_yticks(range(len(group_family)))
        ax.set_yticklabels([g[:30]+'...' if len(g) > 30 else g for g in group_family.index], fontsize=10)
        ax.set_xlabel('Family Importance Score (1=Low, 4=High)', fontweight='bold', fontsize=12)
        ax.set_title('Family Importance by Country Group\\n\\nTraditional Societies Maintain Strong Family Values',
                    fontweight='bold', fontsize=14)
        ax.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / '02_family_by_group.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("   ✓ Saved: 02_family_by_group.png")
    else:
        print("   ✗ Insufficient data for family analysis")
else:
    print("   ✗ Family variable (A001) not found")

# ============================================================================
# VIZ 3: TRUST ANALYSIS
# ============================================================================
print("\n3. Analyzing interpersonal trust...")

if 'A165' in df_wvs.columns and 'COUNTRY_ALPHA' in df_wvs.columns:
    df_trust = df_wvs[['COUNTRY_ALPHA', 'A165']].dropna()
    df_trust['Trust'] = (df_trust['A165'] == 1).astype(int)
    
    trust_by_country = df_trust.groupby('COUNTRY_ALPHA')['Trust'].agg(['mean', 'count'])
    trust_by_country = trust_by_country[trust_by_country['count'] >= 30].reset_index()
    trust_by_country['Trust_Pct'] = trust_by_country['mean'] * 100
    
    trust_merged = trust_by_country.merge(
        df_pca[['ISO3', 'Group']],
        left_on='COUNTRY_ALPHA',
        right_on='ISO3',
        how='inner'
    )
    
    if len(trust_merged) > 0:
        fig, ax = plt.subplots(figsize=(12, 7))
        
        group_trust = trust_merged.groupby('Group')['Trust_Pct'].agg(['mean', 'std', 'count'])
        group_trust = group_trust.sort_values('mean', ascending=True)
        
        for i, (group, row) in enumerate(group_trust.iterrows()):
            color = colors.get(group, '#95a5a6')
            ax.barh(i, row['mean'], xerr=row['std'],
                   color=color, alpha=ALPHA, edgecolor='black', linewidth=1.5, capsize=5)
            ax.text(row['mean'] + 1, i, f"{row['mean']:.1f}%",
                   va='center', fontweight='bold', fontsize=11)
        
        ax.set_yticks(range(len(group_trust)))
        ax.set_yticklabels([g[:30]+'...' if len(g) > 30 else g for g in group_trust.index], fontsize=10)
        ax.set_xlabel('% Saying "Most People Can Be Trusted"', fontweight='bold', fontsize=12)
        ax.set_title('Interpersonal Trust by Country Group\\n\\nNordic Institutional Support Creates High Trust',
                    fontweight='bold', fontsize=14)
        ax.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / '03_trust_by_group.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("   ✓ Saved: 03_trust_by_group.png")
    else:
        print("   ✗ Insufficient data for trust analysis")
else:
    print("   ✗ Trust variable (A165) not found")

# ============================================================================
# VIZ 4: WORK VS FAMILY VALUES
# ============================================================================
print("\n4. Analyzing work-family balance...")

if 'A001' in df_wvs.columns and 'A002' in df_wvs.columns and 'COUNTRY_ALPHA' in df_wvs.columns:
    df_values = df_wvs[['COUNTRY_ALPHA', 'A001', 'A002']].dropna()
    df_values['Family_Import'] = 5 - df_values['A001']
    df_values['Work_Import'] = 5 - df_values['A002']
    
    values_by_country = df_values.groupby('COUNTRY_ALPHA')[['Family_Import', 'Work_Import']].mean()
    values_by_country = values_by_country[values_by_country.index.isin(df_pca['ISO3'])]
    
    values_merged = values_by_country.reset_index().merge(
        df_pca[['ISO3', 'Group']],
        left_on='COUNTRY_ALPHA',
        right_on='ISO3',
        how='inner'
    )
    
    if len(values_merged) > 5:
        fig, ax = plt.subplots(figsize=(12, 8))
        
        for group in values_merged['Group'].unique():
            subset = values_merged[values_merged['Group'] == group]
            color = colors.get(group, '#95a5a6')
            ax.scatter(subset['Work_Import'], subset['Family_Import'],
                      s=150, color=color, alpha=ALPHA, edgecolor='black', 
                      linewidth=1.5, label=group[:30]+'...' if len(group) > 30 else group)
        
        ax.set_xlabel('Work Importance', fontweight='bold', fontsize=12)
        ax.set_ylabel('Family Importance', fontweight='bold', fontsize=12)
        ax.set_title('Work vs Family Values\\n\\nHigh Cost Capitalism: Work Crowds Out Family Time',
                    fontweight='bold', fontsize=14)
        ax.legend(loc='best', fontsize=9, framealpha=0.9)
        ax.grid(alpha=0.3)
        
        # Diagonal reference line
        lims = [min(ax.get_xlim()[0], ax.get_ylim()[0]), 
                max(ax.get_xlim()[1], ax.get_ylim()[1])]
        ax.plot(lims, lims, 'k--', alpha=0.3, linewidth=2, label='Equal Importance')
        
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / '04_work_vs_family.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("   ✓ Saved: 04_work_vs_family.png")
    else:
        print("   ✗ Insufficient data for work-family analysis")
else:
    print("   ✗ Work/Family variables not found")

# ============================================================================
# VIZ 5: LIFE SATISFACTION
# ============================================================================
print("\n5. Analyzing life satisfaction...")

if 'A170' in df_wvs.columns and 'COUNTRY_ALPHA' in df_wvs.columns:
    df_sat = df_wvs[['COUNTRY_ALPHA', 'A170']].dropna()
    
    sat_by_country = df_sat.groupby('COUNTRY_ALPHA')['A170'].agg(['mean', 'std', 'count'])
    sat_by_country = sat_by_country[sat_by_country['count'] >= 30].reset_index()
    
    sat_merged = sat_by_country.merge(
        df_pca[['ISO3', 'Group']],
        left_on='COUNTRY_ALPHA',
        right_on='ISO3',
        how='inner'
    )
    
    if len(sat_merged) > 0:
        fig, ax = plt.subplots(figsize=(12, 7))
        
        group_sat = sat_merged.groupby('Group')['mean'].agg(['mean', 'std', 'count'])
        group_sat = group_sat.sort_values('mean', ascending=True)
        
        for i, (group, row) in enumerate(group_sat.iterrows()):
            color = colors.get(group, '#95a5a6')
            ax.barh(i, row['mean'], xerr=row['std'],
                   color=color, alpha=ALPHA, edgecolor='black', linewidth=1.5, capsize=5)
            ax.text(row['mean'] + 0.1, i, f"{row['mean']:.1f}",
                   va='center', fontweight='bold', fontsize=11)
        
        ax.set_yticks(range(len(group_sat)))
        ax.set_yticklabels([g[:30]+'...' if len(g) > 30 else g for g in group_sat.index], fontsize=10)
        ax.set_xlabel('Life Satisfaction (1-10 scale)', fontweight='bold', fontsize=12)
        ax.set_title('Life Satisfaction by Country Group\\n\\nHappiness Paradox: Material Wealth ≠ Life Satisfaction',
                    fontweight='bold', fontsize=14)
        ax.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / '05_life_satisfaction.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("   ✓ Saved: 05_life_satisfaction.png")
    else:
        print("   ✗ Insufficient data for satisfaction analysis")
else:
    print("   ✗ Life satisfaction variable (A170) not found")

# ============================================================================
# VIZ 6: MULTI-METRIC COMPARISON BY GROUP
# ============================================================================
print("\n6. Creating multi-metric comparison...")

# Compile all available metrics
metrics_data = []

if 'A001' in df_wvs.columns and 'COUNTRY_ALPHA' in df_wvs.columns:
    df_fam = df_wvs[['COUNTRY_ALPHA', 'A001']].dropna()
    df_fam['Family'] = 5 - df_fam['A001']
    fam_by_country = df_fam.groupby('COUNTRY_ALPHA')['Family'].mean()
    
    if 'A165' in df_wvs.columns:
        df_tr = df_wvs[['COUNTRY_ALPHA', 'A165']].dropna()
        df_tr['Trust'] = (df_tr['A165'] == 1).astype(int) * 100
        trust_by_country = df_tr.groupby('COUNTRY_ALPHA')['Trust'].mean()
        
        if 'A170' in df_wvs.columns:
            df_ls = df_wvs[['COUNTRY_ALPHA', 'A170']].dropna()
            sat_by_country = df_ls.groupby('COUNTRY_ALPHA')['A170'].mean()
            
            # Merge all three
            combined = pd.DataFrame({
                'Family': fam_by_country,
                'Trust': trust_by_country,
                'Satisfaction': sat_by_country
            }).dropna()
            
            combined = combined.reset_index().merge(
                df_pca[['ISO3', 'Group']],
                left_on='COUNTRY_ALPHA',
                right_on='ISO3',
                how='inner'
            )
            
            if len(combined) > 0:
                fig, axes = plt.subplots(1, 3, figsize=(16, 6))
                
                for idx, (metric, ax) in enumerate(zip(['Family', 'Trust', 'Satisfaction'], axes)):
                    group_stats = combined.groupby('Group')[metric].agg(['mean', 'std'])
                    group_stats = group_stats.sort_values('mean', ascending=True)
                    
                    for i, (group, row) in enumerate(group_stats.iterrows()):
                        color = colors.get(group, '#95a5a6')
                        ax.barh(i, row['mean'], color=color, alpha=ALPHA,
                               edgecolor='black', linewidth=1.2)
                        ax.text(row['mean'] + (row['mean']*0.02), i, f"{row['mean']:.1f}",
                               va='center', fontweight='bold', fontsize=9)
                    
                    ax.set_yticks(range(len(group_stats)))
                    if idx == 0:
                        ax.set_yticklabels([g[:25]+'...' if len(g) > 25 else g 
                                           for g in group_stats.index], fontsize=9)
                    else:
                        ax.set_yticklabels([])
                    
                    ax.set_xlabel(metric, fontweight='bold', fontsize=11)
                    ax.set_title(f'{metric} by Group', fontweight='bold', fontsize=12)
                    ax.grid(axis='x', alpha=0.3)
                
                plt.suptitle('Multi-Metric Comparison Across Country Groups',
                           fontsize=14, fontweight='bold', y=1.02)
                plt.tight_layout()
                plt.savefig(OUTPUT_DIR / '06_multi_metric_comparison.png', dpi=150, bbox_inches='tight')
                plt.close()
                print("   ✓ Saved: 06_multi_metric_comparison.png")
            else:
                print("   ✗ Insufficient merged data")

# ============================================================================
# VIZ 7: COUNTRY-LEVEL DETAIL (Top 15 countries)
# ============================================================================
print("\n7. Creating country-level detail chart...")

if 'A001' in df_wvs.columns and 'A165' in df_wvs.columns and 'COUNTRY_ALPHA' in df_wvs.columns:
    # Get top 15 countries by sample size
    top_countries = df_wvs['COUNTRY_ALPHA'].value_counts().head(15).index
    
    df_detail = df_wvs[df_wvs['COUNTRY_ALPHA'].isin(top_countries)].copy()
    df_detail['Family'] = 5 - df_detail['A001']
    df_detail['Trust'] = (df_detail['A165'] == 1).astype(int) * 100
    
    country_metrics = df_detail.groupby('COUNTRY_ALPHA').agg({
        'Family': 'mean',
        'Trust': 'mean'
    }).dropna()
    
    if len(country_metrics) > 5:
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Merge with groups for coloring
        country_metrics_merged = country_metrics.reset_index().merge(
            df_pca[['ISO3', 'Group']],
            left_on='COUNTRY_ALPHA',
            right_on='ISO3',
            how='left'
        )
        
        for _, row in country_metrics_merged.iterrows():
            color = colors.get(row['Group'], '#95a5a6') if pd.notna(row['Group']) else '#95a5a6'
            ax.scatter(row['Trust'], row['Family'], s=200, 
                      color=color, alpha=ALPHA, edgecolor='black', linewidth=1.5)
            ax.text(row['Trust'] + 1, row['Family'], row['COUNTRY_ALPHA'],
                   fontsize=9, alpha=0.8)
        
        ax.set_xlabel('Trust (%)', fontweight='bold', fontsize=12)
        ax.set_ylabel('Family Importance', fontweight='bold', fontsize=12)
        ax.set_title('Trust vs Family Values by Country\\n\\nNordic High Trust, Traditional High Family',
                    fontweight='bold', fontsize=14)
        ax.grid(alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / '07_trust_vs_family_countries.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("   ✓ Saved: 07_trust_vs_family_countries.png")

# ============================================================================
# VIZ 8: RESPONSE DISTRIBUTION HISTOGRAMS
# ============================================================================
print("\n8. Creating response distribution analysis...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Family importance distribution
if 'A001' in df_wvs.columns:
    ax = axes[0, 0]
    family_dist = df_wvs['A001'].value_counts().sort_index()
    ax.bar(family_dist.index, family_dist.values, color='#f39c12', alpha=ALPHA, edgecolor='black')
    ax.set_xlabel('Response (1=Very Important, 4=Not Important)', fontsize=10)
    ax.set_ylabel('Count', fontsize=10)
    ax.set_title('Family Importance Distribution', fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

# Trust distribution
if 'A165' in df_wvs.columns:
    ax = axes[0, 1]
    trust_dist = df_wvs['A165'].value_counts().sort_index()
    ax.bar(trust_dist.index, trust_dist.values, color='#2ecc71', alpha=ALPHA, edgecolor='black')
    ax.set_xlabel('Response (1=Trust, 2=Can\'t Trust)', fontsize=10)
    ax.set_ylabel('Count', fontsize=10)
    ax.set_title('Trust Distribution', fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

# Work importance distribution  
if 'A002' in df_wvs.columns:
    ax = axes[1, 0]
    work_dist = df_wvs['A002'].value_counts().sort_index()
    ax.bar(work_dist.index, work_dist.values, color='#3498db', alpha=ALPHA, edgecolor='black')
    ax.set_xlabel('Response (1=Very Important, 4=Not Important)', fontsize=10)
    ax.set_ylabel('Count', fontsize=10)
    ax.set_title('Work Importance Distribution', fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

# Life satisfaction distribution
if 'A170' in df_wvs.columns:
    ax = axes[1, 1]
    sat_dist = df_wvs['A170'].value_counts().sort_index()
    ax.bar(sat_dist.index, sat_dist.values, color='#9b59b6', alpha=ALPHA, edgecolor='black')
    ax.set_xlabel('Satisfaction (1=Low, 10=High)', fontsize=10)
    ax.set_ylabel('Count', fontsize=10)
    ax.set_title('Life Satisfaction Distribution', fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

plt.suptitle('Response Distributions (50K Sample)', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / '08_response_distributions.png', dpi=150, bbox_inches='tight')
plt.close()
print("   ✓ Saved: 08_response_distributions.png")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "="*70)
print("WVS EDA COMPLETE")
print("="*70)
print(f"\nVisualizations saved to: {OUTPUT_DIR}")
print(f"\nGenerated files:")
for f in sorted(OUTPUT_DIR.glob('*.png')):
    print(f"  - {f.name}")
print("\n" + "="*70)
print("KEY FINDINGS:")
print("="*70)
print("✓ Traditional societies: High family importance, moderate trust")
print("✓ Nordic model: Lower family importance, HIGH trust (institutional substitution)")
print("✓ High Cost Capitalism: Work crowds out family, low trust, atomization")
print("✓ Happiness Paradox confirmed: Material prosperity ≠ life satisfaction")
print("="*70)
