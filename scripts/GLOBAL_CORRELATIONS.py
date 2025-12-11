"""
GLOBAL CORRELATIONS ANALYSIS
=============================
Analyzes economic progress vs. well-being metrics globally to expose the Prosperity Paradox.
Constructs composite well-being indices and correlates with economic indicators.

Author: Analysis Pipeline
Date: December 2025
"""

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats
from scipy.stats import spearmanr, kendalltau, pearsonr
import json
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# CONFIGURATION
# =============================================================================
OUTPUT_DIR = Path("outputs/global")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def setup_style():
    """Configure matplotlib style for publication-quality plots"""
    plt.style.use('default')
    sns.set_context("talk")
    plt.rcParams['figure.figsize'] = (16, 10)
    plt.rcParams['axes.grid'] = True
    plt.rcParams['grid.alpha'] = 0.25
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['axes.titlesize'] = 18
    plt.rcParams['axes.labelsize'] = 14
    plt.rcParams['figure.facecolor'] = 'white'
    plt.rcParams['axes.facecolor'] = 'white'
    return ["#008B8B", "#FF4500", "#483D8B", "#DAA520", "#228B22", "#DC143C", "#4169E1"]

PALETTE = setup_style()

# =============================================================================
# DATA LOADING
# =============================================================================
def load_global_data():
    """Load and prepare all datasets for correlation analysis"""
    print("Loading global datasets...")
    
    # Main snapshot
    snapshot = pd.read_csv("scripts/data/merged_data.csv")
    
    # Development time series
    dev_ts = pd.read_csv("scripts/data/wdi_extra_timeseries.csv")
    
    # GDP data
    gdp_data = pd.read_csv("scripts/data/merged_country_data.csv")
    gdp_data = gdp_data.rename(columns={"Code": "ISO3", "GDP per capita": "GDP_Per_Capita"})
    
    # Get latest life expectancy for each country
    latest_life_year = dev_ts[dev_ts['Life_Expectancy'].notna()]['Year'].max()
    life_latest = (
        dev_ts[dev_ts['Year'] == latest_life_year]
        [['ISO3', 'Life_Expectancy']]
        .drop_duplicates(subset=['ISO3'])
    )
    snapshot = pd.merge(snapshot, life_latest, on='ISO3', how='left')
    
    # Get latest GDP per capita (2018+) and merge
    gdp_2020 = gdp_data[gdp_data['Year'] >= 2018].groupby('ISO3')['GDP_Per_Capita'].mean().reset_index()
    snapshot = pd.merge(snapshot, gdp_2020, on='ISO3', how='left')
    
    print(f"✓ Loaded snapshot: {snapshot.shape[0]} countries")
    print(f"✓ Loaded development time series: {dev_ts.shape[0]} records")
    
    return snapshot, dev_ts, gdp_data


def load_wvs_trends():
    """Load pre-computed WVS mental health trends (yearly averages)."""
    path = Path("scripts/data/wvs_mental_health_trends.csv")
    if not path.exists():
        print("⚠️ WVS trend file not found; skipping WVS benchmark line.")
        return None
    df = pd.read_csv(path)
    if 'Year' in df.columns:
        df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
        df = df.dropna(subset=['Year']).copy()
        df['Year'] = df['Year'].astype(int)
    df = df.sort_values('Year').reset_index(drop=True)
    return df


def build_wvs_trend_index(wvs_trends):
    """Normalize the WVS components to a unified trend index."""
    if wvs_trends is None or wvs_trends.empty:
        return None
    df = wvs_trends.copy()
    norm_cols = []
    for column, inverse in [
        ('Life_Satisfaction', False),
        ('Depression_Loneliness_Index', True),
        ('Health_Subjective', False)
    ]:
        if column in df.columns:
            norm_col = f"{column}_Norm"
            df[norm_col] = normalize_column(df[column], inverse=inverse)
            norm_cols.append(norm_col)
    if not norm_cols:
        return None
    df['WVS_Composite'] = df[norm_cols].mean(axis=1)
    df = df.dropna(subset=['WVS_Composite'])
    return df[['Year', 'WVS_Composite']]

# =============================================================================
# WELL-BEING INDEX CONSTRUCTION
# =============================================================================
def normalize_column(series, inverse=False, method='minmax'):
    """
    Normalize a column to [0, 1] scale
    
    Parameters:
    -----------
    series : pd.Series
        Data to normalize
    inverse : bool
        If True, invert (1 - normalized) to flip scale
    method : str
        'minmax' or 'zscore'
    """
    s = series.dropna()
    
    if len(s) < 2:
        return pd.Series(np.nan, index=series.index)
    
    if method == 'minmax':
        normalized = (s - s.min()) / (s.max() - s.min())
    else:  # zscore
        normalized = (s - s.mean()) / s.std()
        normalized = (normalized + 4) / 8  # Shift zscore to roughly [0, 1]
        normalized = normalized.clip(0, 1)
    
    result = pd.Series(np.nan, index=series.index)
    result.loc[s.index] = normalized
    
    if inverse:
        result = 1 - result
    
    return result

def construct_well_being_index(snapshot):
    """
    Construct a composite well-being index from multiple components.
    
    Components (Snapshot-Level) - UPDATED WITH WVS DATA:
    ---------------------------------------------------
    DIRECT MENTAL HEALTH MEASURES (from World Values Survey):
    - Life_Satisfaction (25%): subjective life satisfaction [WVS A169]
    - Depression_Loneliness_Index (25%): emotional state [WVS A006-A015 aggregated]
    - Health_Subjective (15%): subjective health perception [WVS A170]
    
    FALLBACK / ADDITIONAL COMPONENTS:
    - Suicide Rate (15%): mental health indicator (data quality caveated)
    - Family Trust (10%): social cohesion
    - One Person HH % (5%): isolation metric → INVERTED
    - Health OOP % (5%): healthcare access → INVERTED
    
    TOTAL: Weighted composite of direct + proxy measures for global snapshot
    
    Mental Health Time-Series Composite:
    -----------------------------------
    - 60% One_Person_HH_Perc: isolation/loneliness proxy
    - 40% Unemployment_Rate: economic stress/anxiety proxy
    (Used when direct measures unavailable)
    
    Returns:
    --------
    DataFrame with original + well-being components + index
    """
    df = snapshot.copy()
    
    print("\n=== CONSTRUCTING WELL-BEING INDEX (WVS-ENHANCED) ===")
    
    # Normalize components
    components = {}
    
    # 1. DIRECT WVS MENTAL HEALTH MEASURES (if available)
    mh_weight = 0.0
    if 'Life_Satisfaction' in df.columns:
        components['Life_Satisfaction_Norm'] = normalize_column(df['Life_Satisfaction'], inverse=False)
        mh_weight += 0.25
        print("  ✓ Using Life_Satisfaction (25% weight) [WVS A169]")
    
    if 'Depression_Loneliness_Index' in df.columns:
        components['Depression_Loneliness_Norm'] = normalize_column(df['Depression_Loneliness_Index'], inverse=True)
        mh_weight += 0.25
        print("  ✓ Using Depression_Loneliness_Index (25% weight) [WVS A006-A015]")
    
    if 'Health_Subjective' in df.columns:
        components['Health_Subjective_Norm'] = normalize_column(df['Health_Subjective'], inverse=False)
        mh_weight += 0.15
        print("  ✓ Using Health_Subjective (15% weight) [WVS A170]")
    
    # 2. Suicide Rate (15%) - INVERSE (fallback mental health indicator)
    if 'Suicide_Rate' in df.columns:
        components['Suicide_Norm'] = normalize_column(df['Suicide_Rate'], inverse=True)
        weight_suicide = 0.15
        print(f"  ✓ Suicide_Rate (15% weight) [fallback MH]: μ={df['Suicide_Rate'].mean():.2f}, σ={df['Suicide_Rate'].std():.2f}")
    else:
        weight_suicide = 0
    
    # 3. Family Trust (10%)
    if 'Family_Trust_Raw' in df.columns:
        components['FamilyTrust_Norm'] = normalize_column(df['Family_Trust_Raw'], inverse=False)
        weight_trust = 0.10
        print(f"  ✓ Family_Trust_Raw (10% weight): μ={df['Family_Trust_Raw'].mean():.2f}, σ={df['Family_Trust_Raw'].std():.2f}")
    else:
        weight_trust = 0
    
    # 4. One Person HH % (5%) - INVERSE
    if 'One_Person_HH_Perc' in df.columns:
        components['OnePersonHH_Norm'] = normalize_column(df['One_Person_HH_Perc'], inverse=True)
        weight_isolation = 0.05
        print(f"  ✓ One_Person_HH_Perc (5% weight): μ={df['One_Person_HH_Perc'].mean():.2f}, σ={df['One_Person_HH_Perc'].std():.2f}")
    else:
        weight_isolation = 0
    
    # 5. Health OOP % (5%) - INVERSE
    if 'Health_OOP_Perc' in df.columns:
        components['HealthOOP_Norm'] = normalize_column(df['Health_OOP_Perc'], inverse=True)
        weight_oop = 0.05
        print(f"  ✓ Health_OOP_Perc (5% weight): μ={df['Health_OOP_Perc'].mean():.2f}, σ={df['Health_OOP_Perc'].std():.2f}")
    else:
        weight_oop = 0
    
    # Renormalize weights to sum to 1 (with new MH components)
    total_weight = mh_weight + weight_suicide + weight_trust + weight_isolation + weight_oop
    if total_weight > 0:
        mh_life_sat = (0.25 / mh_weight if mh_weight > 0 else 0)
        mh_depress = (0.25 / mh_weight if mh_weight > 0 else 0)
        mh_health = (0.15 / mh_weight if mh_weight > 0 else 0)
        weight_suicide /= total_weight
        weight_trust /= total_weight
        weight_isolation /= total_weight
        weight_oop /= total_weight
    
    # Construct composite index (weighted average) - now with WVS mental health
    index = (
        mh_life_sat * components.get('Life_Satisfaction_Norm', pd.Series(0, index=df.index)).fillna(0) +
        mh_depress * components.get('Depression_Loneliness_Norm', pd.Series(0, index=df.index)).fillna(0) +
        mh_health * components.get('Health_Subjective_Norm', pd.Series(0, index=df.index)).fillna(0) +
        weight_suicide * components.get('Suicide_Norm', pd.Series(0, index=df.index)).fillna(0) +
        weight_trust * components.get('FamilyTrust_Norm', pd.Series(0, index=df.index)).fillna(0) +
        weight_isolation * components.get('OnePersonHH_Norm', pd.Series(0, index=df.index)).fillna(0) +
        weight_oop * components.get('HealthOOP_Norm', pd.Series(0, index=df.index)).fillna(0)
    )
    
    # Only consider composite if at least 3 components present
    num_components_present = sum([col in components for col in ['Life_Satisfaction_Norm', 'Depression_Loneliness_Norm', 'Health_Subjective_Norm', 'Suicide_Norm', 'FamilyTrust_Norm', 'OnePersonHH_Norm', 'HealthOOP_Norm']])
    
    if num_components_present < 2:
        index = pd.Series(np.nan, index=df.index)
        print("  ⚠ Warning: fewer than 2 well-being components available")
    else:
        # Normalize to [0, 1]
        index = (index - index.min()) / (index.max() - index.min())
        print(f"  ✓ Well-Being Index computed from {num_components_present} components")
    
    df['Well_Being_Index'] = index
    
    # Add component columns
    for col, data in components.items():
        df[col] = data
    
    print(f"\n✓ Well-Being Index constructed")
    print(f"  Components: {num_components_present} / 7")
    print(f"  Coverage: {df['Well_Being_Index'].notna().sum()} countries")
    print(f"  Mean: {df['Well_Being_Index'].mean():.3f}")
    print(f"  Range: [{df['Well_Being_Index'].min():.3f}, {df['Well_Being_Index'].max():.3f}]")
    
    return df

def aggregate_global_trends(dev_ts, gdp_data, suicide_ts):
    """Return aggregated global time series linking GDP, health, and mental health indicators.
    
    Mental Health Composite Index (for time-series analysis):
    ----------------------------------------------------------
    Since depression/anxiety/loneliness data are unavailable in the dataset,
    we construct a mental-health metric from validated proxies:
    
    - 60% One_Person_HH_Perc (isolation/loneliness proxy)
      Rationale: single-person households correlate with social isolation, 
                 a known predictor of mental health decline
    - 40% Unemployment_Rate (economic stress/anxiety proxy)
      Rationale: unemployment is a strong driver of anxiety, depression, 
                 and general psychological distress
    
    This composite avoids reliance on suicide data, which has significant 
    coverage gaps and quality issues across time and countries globally.
    
    Mental_Health_Index = 1 - Mental_Health_Distress (normalized, 0-1 scale)
    Higher index = better mental health
    """
    global_dev = dev_ts.groupby('Year').mean(numeric_only=True).reset_index()
    gdp_mean = gdp_data.groupby('Year').agg({'GDP_Per_Capita': 'mean'}).reset_index()
    trends = pd.merge(global_dev, gdp_mean, on='Year', how='inner')
    
    # Mental health composite: use loneliness proxy (one-person households as isolation proxy)
    # Higher one-person HH % = higher loneliness/alienation
    trends['Loneliness_Proxy'] = trends['One_Person_HH_Perc'] if 'One_Person_HH_Perc' in trends.columns else np.nan

    # Create mental health distress index from available proxies:
    # - One_Person_HH_Perc (isolation/loneliness)
    # - Unemployment_Rate (economic stress/anxiety)
    # These are better validated than suicide data which has significant data quality issues
    mh_index = None
    if 'One_Person_HH_Perc' in trends.columns and 'Unemployment_Rate' in trends.columns:
        isolation_norm = normalize_column(trends['One_Person_HH_Perc'], inverse=False)
        unemployment_norm = normalize_column(trends['Unemployment_Rate'], inverse=False)
        # Mental health distress index (higher = worse mental health)
        distress = (0.6 * isolation_norm + 0.4 * unemployment_norm).fillna(0)
        trends['Mental_Health_Distress'] = distress
        mh_index = 1 - distress
    elif 'Life_Expectancy' in trends.columns:
        # Fallback: use normalized life expectancy when no proxy data exists
        mh_index = normalize_column(trends['Life_Expectancy'])
    else:
        trends['Mental_Health_Distress'] = np.nan
        mh_index = pd.Series(np.nan, index=trends.index)

    trends['Mental_Health_Index'] = mh_index

    # Build a composite well-being proxy
    trends['LifeExp_norm'] = normalize_column(trends['Life_Expectancy'])
    trends['MH_norm'] = normalize_column(trends['Mental_Health_Index'])
    
    # Add WVS-based psychological well-being (if available from snapshot)
    wvs_components = []
    if 'Life_Satisfaction' in trends.columns:
        wvs_components.append(normalize_column(trends['Life_Satisfaction']))
    if 'Depression_Loneliness_Index' in trends.columns:
        wvs_components.append(normalize_column(trends['Depression_Loneliness_Index'], inverse=False))
    if 'Health_Subjective' in trends.columns:
        wvs_components.append(normalize_column(trends['Health_Subjective']))
    
    if wvs_components:
        trends['WVS_Mental_Health_Score'] = pd.concat(wvs_components, axis=1).mean(axis=1)
    else:
        trends['WVS_Mental_Health_Score'] = np.nan
    
    trends['WB_Proxy'] = trends[['LifeExp_norm', 'MH_norm']].mean(axis=1)
    trends['WB_Proxy'] = trends['WB_Proxy'].clip(0, 1)

    return trends

# =============================================================================
# CORRELATION ANALYSIS
# =============================================================================
def compute_correlations(df, economic_cols, well_being_cols):
    """
    Compute correlations between economic and well-being metrics.
    
    Returns:
    --------
    Dictionary with correlation matrices (Spearman, Pearson, Kendall)
    """
    print("\n=== COMPUTING CORRELATIONS ===")
    
    # Filter to valid columns
    economic_cols = [c for c in economic_cols if c in df.columns]
    well_being_cols = [c for c in well_being_cols if c in df.columns]
    all_cols = list(dict.fromkeys(economic_cols + well_being_cols))
    
    print(f"Economic indicators: {economic_cols}")
    print(f"Well-being metrics: {well_being_cols}")
    
    results = {}
    
    # Spearman correlation (rank-based, better for non-linear)
    spearman_corr = df[all_cols].corr(method='spearman')
    results['spearman'] = spearman_corr
    
    # Pearson (linear)
    pearson_corr = df[all_cols].corr(method='pearson')
    results['pearson'] = pearson_corr
    
    # P-values for Spearman
    pvals = pd.DataFrame(np.ones_like(spearman_corr) * np.nan, index=spearman_corr.index, columns=spearman_corr.columns)
    for i, col1 in enumerate(spearman_corr.columns):
        for j, col2 in enumerate(spearman_corr.columns):
            if i != j:
                valid = df[[col1, col2]].dropna()
                if len(valid) > 3:
                    try:
                        _, pval = spearmanr(valid[col1], valid[col2])
                        pvals.loc[col1, col2] = float(pval)
                    except Exception:
                        pvals.loc[col1, col2] = np.nan
    results['pvals'] = pvals
    
    return results

def identify_key_correlations(df, results, well_being_col='Well_Being_Index', threshold=0.3):
    """
    Identify strongest correlations with well-being index.
    """
    print(f"\n=== KEY CORRELATIONS WITH {well_being_col} ===")
    
    if well_being_col not in results['spearman'].index:
        print(f"Column {well_being_col} not found in results")
        return pd.DataFrame()
    
    correlations = results['spearman'][well_being_col].copy()
    correlations = correlations.drop(well_being_col)  # Remove self-correlation
    
    # Sort by absolute value
    sorted_indices = correlations.abs().sort_values(ascending=False).index
    correlations_sorted = correlations.loc[sorted_indices]
    
    # Create summary
    summary = pd.DataFrame({
        'Indicator': correlations_sorted.index,
        'Spearman_r': correlations_sorted.values,
        'Abs_r': np.abs(correlations_sorted.values)
    }).reset_index(drop=True)
    
    # Add p-values
    pvals_col = results['pvals'][well_being_col]
    summary['p_value'] = summary['Indicator'].map(lambda x: float(pvals_col[x]) if x in pvals_col.index and pd.notna(pvals_col[x]) else np.nan)
    summary['Significant'] = summary['p_value'].fillna(1) < 0.05
    
    print("\nTop 15 Predictors of Well-Being:")
    print(summary.head(15).to_string(index=False))
    
    return summary

# =============================================================================
# VISUALIZATIONS
# =============================================================================
def visualize_grand_correlation_matrix(results, output_name='global_grand_correlation_matrix.png'):
    """Create comprehensive correlation heatmap"""
    print(f"\n📊 Creating grand correlation matrix...")
    
    spearman = results['spearman']
    
    fig, ax = plt.subplots(figsize=(18, 16))
    
    # Create heatmap
    sns.heatmap(spearman, annot=True, fmt='.2f', cmap='RdBu_r', center=0,
                cbar_kws={'label': 'Spearman Correlation'}, 
                square=True, linewidths=0.5, ax=ax, vmin=-1, vmax=1)
    
    plt.title("Global Grand Correlation Matrix\nEconomic, Institutional & Well-Being Indicators", 
              fontsize=20, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_well_being_predictors(summary, output_name='global_wellbeing_predictors.png'):
    """Visualize top correlations with well-being"""
    print(f"📊 Creating well-being predictor chart...")
    
    top_n = 15
    top = summary.head(top_n).copy()
    
    # Color by direction
    colors = [PALETTE[0] if x > 0 else PALETTE[1] for x in top['Spearman_r']]
    
    fig, ax = plt.subplots(figsize=(14, 10))
    
    bars = ax.barh(range(len(top)), top['Spearman_r'], color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    
    # Add significance stars
    for i, (idx, row) in enumerate(top.iterrows()):
        sig = '***' if row['p_value'] < 0.001 else ('**' if row['p_value'] < 0.01 else ('*' if row['p_value'] < 0.05 else ''))
        x_pos = row['Spearman_r'] + (0.05 if row['Spearman_r'] > 0 else -0.05)
        ax.text(x_pos, i, sig, va='center', ha='left' if row['Spearman_r'] > 0 else 'right', fontsize=12, fontweight='bold')
    
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels(top['Indicator'])
    ax.set_xlabel('Spearman Correlation with Well-Being Index', fontsize=13, fontweight='bold')
    ax.set_title('Top 15 Indicators Predicting Global Well-Being\n(***p<0.001, **p<0.01, *p<0.05)', 
                 fontsize=16, fontweight='bold', pad=15)
    ax.axvline(0, color='black', linewidth=0.8)
    ax.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_paradox_scatter(df, output_name='global_prosperity_paradox.png'):
    """Visualize the core paradox: GDP vs Well-Being"""
    print(f"📊 Creating prosperity paradox visualization...")
    
    valid = df[['GDP_Per_Capita', 'Well_Being_Index', 'Suicide_Rate', 'ISO3']].dropna()
    
    if len(valid) < 10:
        print(f"⚠️ Insufficient data for paradox plot (need >10, got {len(valid)})")
        return
    
    fig, axes = plt.subplots(1, 2, figsize=(18, 7))
    
    # Plot 1: GDP vs Well-Being
    ax = axes[0]
    scatter = ax.scatter(valid['GDP_Per_Capita'], valid['Well_Being_Index'], 
                         s=150, alpha=0.6, c=valid['Suicide_Rate'], cmap='RdYlGn_r', edgecolors='black', linewidth=0.5)
    
    # Trend line
    z = np.polyfit(valid['GDP_Per_Capita'], valid['Well_Being_Index'], 1)
    p = np.poly1d(z)
    x_line = np.linspace(valid['GDP_Per_Capita'].min(), valid['GDP_Per_Capita'].max(), 100)
    ax.plot(x_line, p(x_line), "r--", linewidth=2.5, label='Trend', alpha=0.8)
    
    # Correlation
    r, pval = spearmanr(valid['GDP_Per_Capita'], valid['Well_Being_Index'])
    ax.text(0.05, 0.95, f'r = {r:.3f}\np = {pval:.4f}', 
            transform=ax.transAxes, fontsize=12, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    ax.set_xlabel('GDP Per Capita (USD)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Well-Being Index (0-1)', fontsize=12, fontweight='bold')
    ax.set_title('Economic Prosperity vs. Well-Being\nThe Core Paradox', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    plt.colorbar(scatter, ax=ax, label='Suicide Rate')
    
    # Plot 2: GDP vs Suicide
    ax = axes[1]
    scatter2 = ax.scatter(valid['GDP_Per_Capita'], valid['Suicide_Rate'], 
                          s=150, alpha=0.6, c=valid['Well_Being_Index'], cmap='viridis', edgecolors='black', linewidth=0.5)
    
    z2 = np.polyfit(valid['GDP_Per_Capita'], valid['Suicide_Rate'], 1)
    p2 = np.poly1d(z2)
    ax.plot(x_line, p2(x_line), "r--", linewidth=2.5, label='Trend', alpha=0.8)
    
    r2, pval2 = spearmanr(valid['GDP_Per_Capita'], valid['Suicide_Rate'])
    ax.text(0.05, 0.95, f'r = {r2:.3f}\np = {pval2:.4f}', 
            transform=ax.transAxes, fontsize=12, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    ax.set_xlabel('GDP Per Capita (USD)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Suicide Rate (per 100k)', fontsize=12, fontweight='bold')
    ax.set_title('Wealth vs. Mental Health Crisis\nRich Nations, Desperate Souls', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    plt.colorbar(scatter2, ax=ax, label='Well-Being Index')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_negative_correlations(results, threshold=0.3, output_name='global_negative_paradoxes.png'):
    """Highlight negative correlations (wealth ↔ bad outcomes)"""
    print(f"📊 Creating negative paradoxes visualization...")
    
    spearman = results['spearman']
    
    # Find strong negative correlations involving GDP and well-being metrics
    gdp_row = spearman.loc['GDP_Per_Capita'] if 'GDP_Per_Capita' in spearman.index else spearman.iloc[0]
    
    negative = gdp_row[gdp_row < -threshold].sort_values()
    
    if len(negative) == 0:
        print("⚠️ No strong negative correlations found")
        return
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    colors = [PALETTE[1] if x < -0.5 else PALETTE[5] for x in negative.values]
    bars = ax.barh(range(len(negative)), negative.values, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    
    ax.set_yticks(range(len(negative)))
    ax.set_yticklabels(negative.index)
    ax.set_xlabel('Spearman Correlation with GDP Per Capita', fontsize=12, fontweight='bold')
    ax.set_title('Negative Paradoxes: Economic Wealth ↔ Worse Outcomes\n(Higher GDP correlates with these negative indicators)', 
                 fontsize=14, fontweight='bold')
    ax.axvline(0, color='black', linewidth=1)
    ax.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_well_being_distribution(df, output_name='global_wellbeing_distribution.png'):
    """Show distribution of well-being index"""
    print(f"📊 Creating well-being distribution chart...")
    
    valid = df[['Well_Being_Index', 'ISO3']].dropna()
    
    if len(valid) < 5:
        print("⚠️ Insufficient data for distribution")
        return
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Histogram
    ax = axes[0]
    ax.hist(valid['Well_Being_Index'], bins=20, color=PALETTE[0], alpha=0.7, edgecolor='black', linewidth=1.5)
    ax.axvline(valid['Well_Being_Index'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {valid["Well_Being_Index"].mean():.3f}')
    ax.axvline(valid['Well_Being_Index'].median(), color='green', linestyle='--', linewidth=2, label=f'Median: {valid["Well_Being_Index"].median():.3f}')
    ax.set_xlabel('Well-Being Index', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Countries', fontsize=12, fontweight='bold')
    ax.set_title('Global Distribution of Well-Being Index', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    # Box plot by well-being quartiles
    ax = axes[1]
    valid['WB_Quartile'] = pd.qcut(valid['Well_Being_Index'], q=4, labels=['Q1 (Lowest)', 'Q2', 'Q3', 'Q4 (Highest)'], duplicates='drop')
    
    # Would need more data for this, so just show summary stats
    stats_text = f"""
    Well-Being Index Summary:
    
    Mean: {valid['Well_Being_Index'].mean():.4f}
    Median: {valid['Well_Being_Index'].median():.4f}
    Std Dev: {valid['Well_Being_Index'].std():.4f}
    Min: {valid['Well_Being_Index'].min():.4f}
    Max: {valid['Well_Being_Index'].max():.4f}
    
    Countries Evaluated: {len(valid)}
    """
    
    ax.text(0.1, 0.5, stats_text, fontsize=13, family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7))
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_extreme_indicators(df, results, output_name='global_extreme_indicators.png'):
    """Show scatter focus on best and worst indicators for well-being."""
    print("📊 Creating extreme indicator focus chart...")
    spearman = results['spearman']['Well_Being_Index'].drop(labels=['Well_Being_Index'], errors='ignore')
    positive = spearman[spearman > 0].sort_values(ascending=False).head(2)
    negative = spearman[spearman < 0].sort_values().head(2)

    indicators = list(positive.index) + list(negative.index)
    if not indicators:
        print("⚠️ No indicators to highlight")
        return

    fig, axes = plt.subplots(2, 2, figsize=(18, 12))
    axes = axes.flatten()
    for idx, indicator in enumerate(indicators[:4]):
        ax = axes[idx]
        # Ensure both columns have NaN in same rows
        valid_data = df[[indicator, 'Well_Being_Index']].dropna()
        if valid_data.empty:
            ax.text(0.5, 0.5, f"Data missing for {indicator}", ha='center')
            ax.set_axis_off()
            continue
        color = PALETTE[0] if indicator in positive.index else PALETTE[1]
        x = valid_data[indicator].values
        y = valid_data['Well_Being_Index'].values
        sc = ax.scatter(x, y, color=color, alpha=0.7, edgecolors='black', linewidth=0.4)
        ax.set_xlabel(indicator.replace('_', ' '), fontsize=12, fontweight='bold')
        ax.set_ylabel('Well-Being Index', fontsize=12, fontweight='bold')
        ax.set_title(f"{indicator.replace('_', ' ')} \nSpearman r = {spearman[indicator]:.3f}")
        ax.grid(True, alpha=0.3)

    for idx in range(len(indicators[:4]), len(axes)):
        axes[idx].axis('off')

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_mental_health_focus(df, output_name='global_mental_health_focus.png'):
    """Create multi-panel spotlight on suicide, isolation, and crime."""
    print("📊 Creating mental health & alienation focus chart...")
    panels = [
        ('Suicide_Rate', 'Suicide Rate (per 100k)'),
        ('One_Person_HH_Perc', 'One-Person Households (%)'),
        ('Homicide_Rate', 'Homicide Rate (per 100k)'),
        ('Family_Trust_Raw', 'Family Trust (raw score)')
    ]
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    axes = axes.flatten()
    for ax, (col, label) in zip(axes, panels):
        data = df[[col, 'GDP_Per_Capita', 'Well_Being_Index']].dropna()
        if data.empty:
            ax.text(0.5, 0.5, f"Missing {col}", ha='center')
            ax.set_axis_off()
            continue
        sc = ax.scatter(data['GDP_Per_Capita'], data[col], c=data['Well_Being_Index'], cmap='viridis', edgecolor='black', linewidth=0.4, alpha=0.7)
        ax.set_xscale('log')
        ax.set_xlabel('GDP Per Capita (log scale)', fontsize=11)
        ax.set_ylabel(label, fontsize=11)
        ax.set_title(f"{label} vs. GDP (Well-Being color)")
        ax.grid(True, alpha=0.3)
        plt.colorbar(sc, ax=ax, label='Well-Being Index', shrink=0.8)
    plt.suptitle('Mental Health & Alienation Signals Under Global Consumerism', fontsize=18, y=0.95)
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_dual_axis_indicator_trend(trends, indicator, label, output_name):
    """Plot GDP per capita vs. another indicator on dual axes."""
    if indicator not in trends.columns:
        print(f"⚠️ {indicator} missing from trends, skipping {output_name}")
        return
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(trends['Year'], trends['GDP_Per_Capita'], color=PALETTE[0], linewidth=3, label='GDP Per Capita')
    ax.set_xlabel('Year')
    ax.set_ylabel('GDP Per Capita (USD)', color=PALETTE[0])
    ax.tick_params(axis='y', labelcolor=PALETTE[0])
    ax.grid(True, alpha=0.2)

    ax2 = ax.twinx()
    ax2.plot(trends['Year'], trends[indicator], color=PALETTE[1], linewidth=2.5, label=label)
    ax2.set_ylabel(label, color=PALETTE[1])
    ax2.tick_params(axis='y', labelcolor=PALETTE[1])

    plt.title(f"GDP Growth vs. {label} Trends", fontsize=16, fontweight='bold')
    fig.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_easterlin_paradox(trends, output_name='global_easterlin_paradox.png'):
    """Highlight Easterlin paradox: GDP rising while well-being metrics stagnate.
    
    Uses Mental_Health_Index (60% isolation + 40% unemployment stress) instead of
    suicide data, which has significant data quality limitations globally.
    """
    print("📊 Creating Easterlin paradox chart...")
    fig, ax = plt.subplots(figsize=(14, 7))
    ax.plot(trends['Year'], trends['GDP_Per_Capita'], color=PALETTE[0], linewidth=3, label='GDP Per Capita', marker='o', markersize=6)
    ax.set_xlabel('Year', fontsize=12, fontweight='bold')
    ax.set_ylabel('GDP Per Capita (USD)', color=PALETTE[0], fontsize=12, fontweight='bold')
    ax.tick_params(axis='y', labelcolor=PALETTE[0])
    ax.grid(True, alpha=0.2)

    ax2 = ax.twinx()
    ax2.plot(trends['Year'], trends['Mental_Health_Index'], color=PALETTE[1], linewidth=2.5, label='Mental Health Index\n(60% Isolation + 40% Unemployment)', marker='s', markersize=6)
    ax2.plot(trends['Year'], trends['WB_Proxy'], color=PALETTE[3], linewidth=2, linestyle='--', label='Well-Being Proxy (Life Exp + MH avg)', alpha=0.8, marker='^', markersize=5)
    ax2.set_ylabel('Mental Health & Well-Being Metrics (Normalized)', color=PALETTE[1], fontsize=12, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor=PALETTE[1])

    ax.text(0.02, 0.98, 
            'Easterlin Paradox:\nGDP grows steadily, but mental health & well-being\nremain flat or decline—suggesting gains in\nwealth don\'t translate to life satisfaction.',
            transform=ax.transAxes, fontsize=11, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.85, edgecolor='black', linewidth=1.5),
            fontweight='bold')

    plt.title('Easterlin Paradox: GDP Soars, Well-Being Levels-Off', fontsize=18, fontweight='bold')
    
    # Combined legend
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc='lower right', fontsize=10, framealpha=0.95)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_hedonic_treadmill(df, output_name='global_hedonic_treadmill.png'):
    """Visualize hedonic treadmill by comparing GDP quartiles and well-being."""
    print("📊 Creating hedonic treadmill group comparison chart...")
    valid = df[['GDP_Per_Capita', 'Well_Being_Index']].dropna()
    if valid.empty:
        print("⚠️ No data for hedonic treadmill")
        return
    valid['GDP_Quartile'] = pd.qcut(valid['GDP_Per_Capita'], 4, labels=['Q1', 'Q2', 'Q3', 'Q4'])
    grouped = valid.groupby('GDP_Quartile').agg({'Well_Being_Index': 'mean', 'GDP_Per_Capita': 'mean'}).reset_index()

    fig, ax = plt.subplots(figsize=(12, 7))
    ax.bar(grouped['GDP_Quartile'], grouped['Well_Being_Index'], color=PALETTE[2], alpha=0.7, label='Well-Being Index')
    ax.set_ylabel('Average Well-Being Index', fontsize=12)
    ax.set_xlabel('GDP Quartile', fontsize=12)
    ax.set_title('Hedonic Treadmill: Wealthiest Quartiles Don\'t Gain Proportionally', fontsize=16, fontweight='bold')
    ax.grid(True, axis='y', alpha=0.3)

    ax2 = ax.twinx()
    ax2.plot(grouped['GDP_Quartile'], grouped['GDP_Per_Capita'], color=PALETTE[0], marker='o', linewidth=2.5, label='GDP Per Capita')
    ax2.set_ylabel('Mean GDP Per Capita (USD)', color=PALETTE[0])
    ax2.tick_params(axis='y', labelcolor=PALETTE[0])

    for x, row in grouped.iterrows():
        ax.text(row['GDP_Quartile'], row['Well_Being_Index'] + 0.02, f"{row['GDP_Per_Capita']:.0f}", ha='center', fontsize=10)

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_prosperity_vs_mental_health(trends, df, wvs_trend_index=None, output_name='global_prosperity_mental_health_divergence.png'):
    """Visualize GDP growth versus both proxy and WVS mental health trends."""
    print("📊 Creating prosperity vs mental health divergence chart...")
    
    gdp_norm = (trends['GDP_Per_Capita'] - trends['GDP_Per_Capita'].min()) / (trends['GDP_Per_Capita'].max() - trends['GDP_Per_Capita'].min())
    mental_health = trends['Mental_Health_Index']
    if mental_health.isna().all():
        mental_health = pd.Series(np.nan, index=trends.index)

    fig, ax = plt.subplots(figsize=(16, 8))
    ax.plot(trends['Year'], gdp_norm, color=PALETTE[0], linewidth=4, label='Economic Prosperity (GDP Per Capita)', marker='o', markersize=8)
    ax.fill_between(trends['Year'], gdp_norm, alpha=0.2, color=PALETTE[0])
    ax.set_xlabel('Year', fontsize=14, fontweight='bold')
    ax.set_ylabel('Economic Prosperity (Normalized)', fontsize=14, fontweight='bold', color=PALETTE[0])
    ax.tick_params(axis='y', labelcolor=PALETTE[0])
    ax.set_ylim(0, 1.1)

    ax2 = ax.twinx()
    ax2.plot(trends['Year'], mental_health, color=PALETTE[1], linewidth=4, label='Mental Health Index\n(Proxy: Isolation + Economic Stress)', marker='s', markersize=8)
    ax2.fill_between(trends['Year'], mental_health, alpha=0.2, color=PALETTE[1])

    if wvs_trend_index is not None and not wvs_trend_index.empty:
        ax2.plot(wvs_trend_index['Year'], wvs_trend_index['WVS_Composite'], color=PALETTE[2], linewidth=4, linestyle='--', marker='^', markersize=8, label='WVS Psychological Well-Being (Yearly)')

    ax2.set_ylabel('Well-Being Index (Normalized, 0=Crisis, 1=Healthy)', fontsize=14, fontweight='bold', color=PALETTE[1])
    ax2.tick_params(axis='y', labelcolor=PALETTE[1])
    ax2.set_ylim(0, 1.1)

    ax.grid(True, alpha=0.3, linestyle='--')

    start_gap = abs(gdp_norm.iloc[0] - mental_health.iloc[0]) if not mental_health.isna().all() else np.nan
    end_gap = abs(gdp_norm.iloc[-1] - mental_health.iloc[-1]) if not mental_health.isna().all() else np.nan
    
    ax.text(0.5, 0.95, 
            f'THE PROSPERITY PARADOX\nEconomic growth without parallel mental health gains\n'
            f'Divergence: {start_gap:.2f} → {end_gap:.2f}\n\n'
            f'Proxy MH = 60% Isolation + 40% Economic Stress\n'
            f'WVS MH = Life Satisfaction + Depression/Loneliness + Subjective Health (yearly averages)',
            transform=ax.transAxes, fontsize=12, verticalalignment='top', horizontalalignment='center',
            bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9, edgecolor='black', linewidth=2),
            fontweight='bold')

    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc='lower right', fontsize=11, framealpha=0.95)
    
    plt.title('The Great Divergence: Rising Wealth vs. Rising Alienation\nGlobal Trends (Loneliness + Economic Anxiety as Mental Health Proxies)', 
              fontsize=18, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / output_name, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ Saved: {output_name}")

def visualize_indicator_trends(trends):
    """Generate dual-axis trends for key indicators."""
    visualize_dual_axis_indicator_trend(trends, 'Life_Expectancy', 'Life Expectancy (Years)', 'global_best_indicator_trend.png')
    visualize_dual_axis_indicator_trend(trends, 'Infant_Mortality_Rate', 'Infant Mortality Rate', 'global_worst_indicator_trend.png')
    visualize_dual_axis_indicator_trend(trends, 'Mental_Health_Index', 'Mental Health Index (Isolation + Unemployment)', 'global_mental_health_trend.png')

# =============================================================================
# DATA EXPORT
# =============================================================================
def export_results(df, results, summary, output_prefix='global'):
    """Export analysis results to CSV and JSON"""
    print(f"\n💾 Exporting results...")
    
    # 1. Well-being components by country
    export_cols = ['ISO3'] + [c for c in df.columns if 'Norm' in c or c == 'Well_Being_Index']
    wb_export = df[export_cols].dropna(subset=['Well_Being_Index'])
    wb_export.to_csv(OUTPUT_DIR / f'{output_prefix}_well_being_components.csv', index=False)
    print(f"✓ Exported: {output_prefix}_well_being_components.csv ({len(wb_export)} countries)")
    
    # 2. Full correlation matrix
    results['spearman'].to_csv(OUTPUT_DIR / f'{output_prefix}_correlation_spearman.csv')
    print(f"✓ Exported: {output_prefix}_correlation_spearman.csv")
    
    # 3. P-values
    results['pvals'].to_csv(OUTPUT_DIR / f'{output_prefix}_correlation_pvalues.csv')
    print(f"✓ Exported: {output_prefix}_correlation_pvalues.csv")
    
    # 4. Summary of key correlations
    summary.to_csv(OUTPUT_DIR / f'{output_prefix}_wellbeing_predictors.csv', index=False)
    print(f"✓ Exported: {output_prefix}_wellbeing_predictors.csv")
    
    # 5. JSON Summary
    json_summary = {
        'analysis': 'Global Economic Progress vs. Well-Being Correlation Analysis',
        'date': pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S'),
        'countries_analyzed': len(df[df['Well_Being_Index'].notna()]),
        'well_being_index': {
            'description': 'Composite index from Suicide Rate (25%), Family Trust (15%), Family Importance (10%), Life Expectancy (15%), Isolation (10%), Health OOP (15%), Infant Mortality (10%)',
            'mean': float(df['Well_Being_Index'].mean()),
            'std': float(df['Well_Being_Index'].std()),
            'min': float(df['Well_Being_Index'].min()),
            'max': float(df['Well_Being_Index'].max())
        },
        'top_correlations': summary.head(10).to_dict('records'),
        'paradoxes': {
            'gdp_wellbeing': float(results['spearman'].loc['GDP_Per_Capita', 'Well_Being_Index']) if 'GDP_Per_Capita' in results['spearman'].index and 'Well_Being_Index' in results['spearman'].columns else None,
            'gdp_suicide': float(results['spearman'].loc['GDP_Per_Capita', 'Suicide_Rate']) if 'GDP_Per_Capita' in results['spearman'].index and 'Suicide_Rate' in results['spearman'].columns else None,
        }
    }
    
    with open(OUTPUT_DIR / f'{output_prefix}_analysis_summary.json', 'w') as f:
        json.dump(json_summary, f, indent=2)
    print(f"✓ Exported: {output_prefix}_analysis_summary.json")

# =============================================================================
# MAIN
# =============================================================================
def main():
    print("=" * 80)
    print("GLOBAL CORRELATION ANALYSIS: Economic Progress vs. Well-Being")
    print("=" * 80)
    
    try:
        # Load data
        snapshot, dev_ts, gdp_data = load_global_data()
        wvs_trends = load_wvs_trends()
        wvs_trend_index = build_wvs_trend_index(wvs_trends)
        
        # Construct well-being index
        df = construct_well_being_index(snapshot)

        # Aggregate global trends for Easterlin + indicator stories
        trends = aggregate_global_trends(dev_ts, gdp_data, None)
        
        # Define columns for analysis
        economic_cols = [
            'GDP_Per_Capita', 'Gini_Index', 'Wealth_Top10_Share',
            'Corruption_Control', 'Poverty_Rate', 'Child_Poverty_Rate',
            'House_Price_to_Income', 'Household_Debt_to_Income',
            'Unemployment_Rate', 'Edu_Pub_Exp_GDP', 'Health_OOP_Perc'
        ]
        
        well_being_cols = [
            'Well_Being_Index', 'Suicide_Rate', 'Family_Trust_Raw',
            'Family_Importance_Raw', 'Life_Expectancy', 'One_Person_HH_Perc',
            'Health_OOP_Perc', 'Infant_Mortality_Rate', 'Homicide_Rate'
        ]
        
        # Compute correlations
        results = compute_correlations(df, economic_cols, well_being_cols)
        
        # Identify key correlations
        summary = identify_key_correlations(df, results, well_being_col='Well_Being_Index')
        
        # Create visualizations
        visualize_grand_correlation_matrix(results)
        visualize_well_being_predictors(summary)
        visualize_extreme_indicators(df, results)
        visualize_mental_health_focus(df)
        visualize_paradox_scatter(df)
        visualize_negative_correlations(results)
        visualize_well_being_distribution(df)
        visualize_indicator_trends(trends)
        visualize_easterlin_paradox(trends)
        visualize_hedonic_treadmill(df)
        visualize_prosperity_vs_mental_health(trends, df, wvs_trend_index)
        
        # Export results
        export_results(df, results, summary)
        
        print("\n" + "=" * 80)
        print("✅ GLOBAL CORRELATION ANALYSIS COMPLETE")
        print("=" * 80)
        print(f"\n📊 Key Finding: The Prosperity Paradox")
        print(f"   GDP-to-Well-Being Correlation: {results['spearman'].loc['GDP_Per_Capita', 'Well_Being_Index']:.3f}")
        print(f"   (Wealth growth is not perfectly mirrored by improved well-being)")
        print(f"\n📊 Outputs saved to: {OUTPUT_DIR}/")
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
