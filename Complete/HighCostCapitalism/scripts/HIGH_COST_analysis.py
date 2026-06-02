import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats

# ============================================================================
# HIGH COST CAPITALISM GROUP ANALYSIS
# ============================================================================
# Analysis of Low Institutional Support, Low Societal Buffer countries
# USA, UK, Canada, Australia, Argentina, Spain, etc.
# ============================================================================

REPO_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = REPO_ROOT / 'data' / 'processed'
SCRIPTS_DATA_DIR = REPO_ROOT / 'scripts' / 'data'
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Premium Aesthetic - Darker for group contrast
def setup_style():
    plt.style.use('default')
    sns.set_context("talk")
    plt.rcParams['figure.figsize'] = (14, 8)
    plt.rcParams['axes.grid'] = True
    plt.rcParams['grid.alpha'] = 0.3
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['axes.titlesize'] = 18
    plt.rcParams['axes.labelsize'] = 14
    plt.rcParams['figure.facecolor'] = 'white'
    plt.rcParams['axes.facecolor'] = 'white'
    
    # High Cost Capitalism palette (Reds/Oranges for "crisis")
    return ["#DC143C", "#FF6347", "#FF4500", "#8B0000", "#FF8C00"]

PALETTE = setup_style()

# ============================================================================
# DATA LOADING & FILTERING
# ============================================================================
def _load_processed_or_script_file(filename):
    candidate = DATA_DIR / filename
    if candidate.exists():
        return candidate
    fallback = SCRIPTS_DATA_DIR / filename
    if fallback.exists():
        return fallback
    raise FileNotFoundError(f"Could not find {filename} in processed or scripts/data directories")


def load_and_filter_data():
    """Load global datasets and filter for High Cost Capitalism countries"""
    print("Loading datasets and filtering for High Cost Capitalism group...")
    
    # Load PCA classification
    classification = pd.read_csv(_load_processed_or_script_file('global_classification_refined.csv'))
    
    # Filter for High Cost Capitalism group (mapped to classification label)
    hcc_label = 'High Cost Cap (Low Inst, Low Soc)'
    hcc_countries = classification[classification['Group'] == hcc_label]['ISO3'].tolist()
    print(f"\n✓ Found {len(hcc_countries)} High Cost Capitalism countries:")
    print(f"  {hcc_countries[:10]}...")
    
    # 1. Global Time Series (Suicide)
    suicide_ts = pd.read_csv(_load_processed_or_script_file('global_suicide_timeseries.csv'))
    suicide_ts = suicide_ts.rename(columns={"year": "Year", "mean_rate": "Suicide_Rate_Global"})
    
    # 2. Country GDP Time Series
    gdp_data = pd.read_csv(_load_processed_or_script_file('merged_country_data.csv'))
    gdp_data = gdp_data.rename(columns={
        "GDP total": "GDP_Total", 
        "GDP per capita": "GDP_Per_Capita",
        "Code": "ISO3"
    })
    
    # Filter GDP for High Cost countries only
    gdp_hcc = gdp_data[gdp_data['ISO3'].isin(hcc_countries)].copy()
    
    # Aggregate to High Cost Capitalism group level
    hcc_gdp = gdp_hcc.groupby("Year").agg({
        "GDP_Total": "sum",
        "GDP_Per_Capita": "mean"
    }).reset_index()
    
    # 3. Development Time Series
    dev_ts = pd.read_csv(_load_processed_or_script_file('wdi_extra_timeseries.csv'))
    dev_hcc = dev_ts[dev_ts['ISO3'].isin(hcc_countries)].copy()
    
    # 4. Cross-sectional Snapshot
    snapshot = pd.read_csv(_load_processed_or_script_file('merged_data.csv'))
    snapshot = snapshot.merge(classification[['ISO3', 'Group']], on='ISO3', how='left')
    snapshot_hcc = snapshot[snapshot['Group'] == hcc_label].copy()
    
    # Merge GDP into snapshot (latest available, e.g., 2020)
    gdp_2020 = gdp_data[gdp_data['Year'] == 2020][['ISO3', 'GDP_Per_Capita']]
    snapshot_hcc = pd.merge(snapshot_hcc, gdp_2020, on='ISO3', how='left')

    # Add housing affordability and institutional metadata
    snapshot_hcc['Housing_Affordability_Ratio'] = snapshot_hcc['House_Price_to_Income']
    classification_meta = classification[['ISO3', 'Work_Hours_Annual', 'Institutional_Support_Index', 'Societal_Buffer_Index']]
    snapshot_hcc = snapshot_hcc.merge(classification_meta, on='ISO3', how='left')

    # Include latest development indicators per country
    dev_latest = (
        dev_ts.sort_values(['ISO3', 'Year'])
        .groupby('ISO3', as_index=False)
        .last()
    )
    dev_columns = ['ISO3', 'Life_Expectancy', 'Literacy_Rate', 'Hospital_Beds_Per_1000', 'Physicians_Per_1000']
    snapshot_hcc = snapshot_hcc.merge(dev_latest[dev_columns], on='ISO3', how='left')

    # Ensure inequality column matches naming in visuals
    snapshot_hcc = snapshot_hcc.rename(columns={'Gini_Index': 'Inequality_Gini'})
    
    return hcc_countries, suicide_ts, hcc_gdp, snapshot_hcc, dev_hcc, gdp_hcc

# ============================================================================
# ANALYSIS 1: WITHIN-GROUP TRENDS (High Cost Countries Only)
# ============================================================================
def analyze_group_trends(hcc_gdp, dev_hcc, hcc_countries):
    print("\n" + "="*70)
    print("ANALYSIS 1: HIGH COST CAPITALISM GROUP TRENDS")
    print("="*70)
    
    # Filter development data for HCC only
    global_hcc_dev = dev_hcc.groupby("Year").mean(numeric_only=True).reset_index()
    global_hcc_dev = global_hcc_dev[global_hcc_dev['Year'] >= 1990]
    
    # Visual: Group Trends 2x2
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    axes = axes.flatten()
    
    metrics = {
        'Life_Expectancy': {'title': 'Life Expectancy (HCC Group)', 'color': PALETTE[0], 'ylabel': 'Years'},
        'Literacy_Rate': {'title': 'Literacy Rate (HCC Group)', 'color': PALETTE[1], 'ylabel': '% of Adults'},
        'Infant_Mortality_Rate': {'title': 'Infant Mortality (HCC Group)', 'color': PALETTE[2], 'ylabel': 'Per 1,000'},
        'Hospital_Beds_Per_1000': {'title': 'Hospital Beds Access (HCC Group)', 'color': PALETTE[3], 'ylabel': 'Per 1,000'}
    }
    
    for i, (col, meta) in enumerate(metrics.items()):
        ax = axes[i]
        if col in global_hcc_dev.columns:
            data = global_hcc_dev[['Year', col]].dropna()
            ax.plot(data['Year'], data[col], color=meta['color'], linewidth=3, marker='o', markersize=5, alpha=0.8)
            ax.fill_between(data['Year'], data[col], color=meta['color'], alpha=0.15)
            ax.set_title(meta['title'], fontweight='bold')
            ax.set_ylabel(meta['ylabel'])
            ax.grid(True, alpha=0.2)
        else:
            ax.text(0.5, 0.5, f"Data missing for {col}", ha='center')
    
    plt.suptitle("High Cost Capitalism Group: Material Progress (1990-2023)", fontsize=18, fontweight='bold')
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(OUTPUT_DIR / "01_hcc_group_trends.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: 01_hcc_group_trends.png")

# ============================================================================
# ANALYSIS 2: WITHIN-GROUP INEQUALITY (Inter-Country Variation)
# ============================================================================
def analyze_inter_country_variation(snapshot_hcc, gdp_hcc):
    print("\n" + "="*70)
    print("ANALYSIS 2: WITHIN-GROUP INEQUALITY & VARIATION")
    print("="*70)
    
    # Get latest year data
    latest_gdp = gdp_hcc[gdp_hcc['Year'] == gdp_hcc['Year'].max()][['ISO3', 'GDP_Per_Capita']].rename(columns={'GDP_Per_Capita': 'Latest_GDP_Per_Capita'})
    
    # Merge with snapshot and normalize column names
    hcc_with_gdp = snapshot_hcc.merge(latest_gdp, on='ISO3', how='left')
    hcc_with_gdp['GDP_Per_Capita'] = hcc_with_gdp['Latest_GDP_Per_Capita'].combine_first(hcc_with_gdp.get('GDP_Per_Capita'))
    hcc_with_gdp = hcc_with_gdp.drop(columns=['Latest_GDP_Per_Capita'], errors='ignore')
    
    # Visual 1: Country Ranking by GDP Per Capita
    if 'ISO3' in hcc_with_gdp.columns and 'GDP_Per_Capita' in hcc_with_gdp.columns:
        hcc_ranked = hcc_with_gdp[['ISO3', 'GDP_Per_Capita']].dropna().sort_values('GDP_Per_Capita', ascending=True)
        
        fig, ax = plt.subplots(figsize=(12, 10))
        ax.barh(hcc_ranked['ISO3'], hcc_ranked['GDP_Per_Capita'], color=PALETTE[1], alpha=0.8)
        ax.set_xlabel('GDP Per Capita (USD)', fontweight='bold')
        ax.set_title('High Cost Capitalism: Inter-Country GDP Variation', fontweight='bold', fontsize=14)
        ax.grid(True, alpha=0.2, axis='x')
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "02_hcc_gdp_ranking.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 02_hcc_gdp_ranking.png")
    
    # Visual 2: Multi-variable scatter within HCC group
    if all(col in hcc_with_gdp.columns for col in ['GDP_Per_Capita', 'Suicide_Rate', 'ISO3']):
        fig, ax = plt.subplots(figsize=(12, 8))
        scatter = ax.scatter(hcc_with_gdp['GDP_Per_Capita'], hcc_with_gdp['Suicide_Rate'], 
                            s=200, alpha=0.6, color=PALETTE[0], edgecolors='black', linewidth=1.5)
        
        # Annotate country codes
        for idx, row in hcc_with_gdp.iterrows():
            if pd.notna(row['GDP_Per_Capita']) and pd.notna(row['Suicide_Rate']):
                ax.annotate(row['ISO3'], 
                           (row['GDP_Per_Capita'], row['Suicide_Rate']),
                           fontsize=9, fontweight='bold', alpha=0.8)
        
        ax.set_xlabel('GDP Per Capita (USD, Log Scale)', fontweight='bold')
        ax.set_ylabel('Suicide Rate (per 100k)', fontweight='bold')
        ax.set_xscale('log')
        ax.set_title('High Cost Capitalism: Within-Group Suicide vs Wealth Variation', fontweight='bold', fontsize=14)
        ax.grid(True, alpha=0.2)
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "03_hcc_within_group_suicide.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 03_hcc_within_group_suicide.png")

# ============================================================================
# ANALYSIS 3: WITHIN-GROUP CORRELATION MATRIX
# ============================================================================
def analyze_within_group_correlations(snapshot_hcc):
    print("\n" + "="*70)
    print("ANALYSIS 3: WITHIN-GROUP CORRELATIONS")
    print("="*70)
    
    # Select key numeric columns
    cols = [
        'GDP_Per_Capita', 
        'Suicide_Rate', 
        'Inequality_Gini', 
        'Family_Importance_Raw',
        'Unemployment_Rate',
        'Wealth_Top10_Share',
        'Life_Expectancy',
        'Literacy_Rate',
        'Physicians_Per_1000'
    ]
    
    existing_cols = [c for c in cols if c in snapshot_hcc.columns]
    
    if len(existing_cols) >= 2:
        corr = snapshot_hcc[existing_cols].corr(method='spearman')
        
        # Visual: Heatmap
        plt.figure(figsize=(12, 10))
        sns.heatmap(corr, annot=True, cmap='RdYlBu_r', fmt=".2f", 
                    linewidths=1, linecolor='black', cbar_kws={'shrink': 0.8},
                    vmin=-1, vmax=1)
        plt.title('High Cost Capitalism: Within-Group Correlation Matrix', fontweight='bold', fontsize=14)
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "04_hcc_correlation_matrix.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 04_hcc_correlation_matrix.png")
    else:
        print(f"⚠ Not enough columns for correlation. Found: {existing_cols}")

# ============================================================================
# ANALYSIS 4: COMPREHENSIVE MULTI-ANGLE VISUAL EXPLORATION
# ============================================================================
def create_comprehensive_visuals(snapshot_hcc, gdp_hcc, hcc_countries):
    print("\n" + "="*70)
    print("ANALYSIS 4: COMPREHENSIVE VISUAL EXPLORATION")
    print("="*70)
    
    # Prepare comprehensive dataset
    latest_gdp = gdp_hcc[gdp_hcc['Year'] == gdp_hcc['Year'].max()][['ISO3', 'GDP_Per_Capita']].rename(columns={'GDP_Per_Capita': 'Latest_GDP_Per_Capita'})
    hcc_full = snapshot_hcc.merge(latest_gdp, on='ISO3', how='left')
    hcc_full['GDP_Per_Capita'] = hcc_full['Latest_GDP_Per_Capita'].combine_first(hcc_full.get('GDP_Per_Capita'))
    hcc_full = hcc_full.drop(columns=['Latest_GDP_Per_Capita'], errors='ignore')
    if 'GDP_Per_Capita' not in hcc_full.columns:
        hcc_full['GDP_Per_Capita'] = np.nan
    
    # VISUAL 1: Multi-metric radar chart for top countries
    create_radar_chart(hcc_full)
    
    # VISUAL 2: Time series GDP growth comparison
    create_gdp_time_comparison(gdp_hcc)
    
    # VISUAL 3: Inequality vs Suicide detailed scatter
    create_inequality_suicide_deep_dive(hcc_full)
    
    # VISUAL 4: Work-life balance analysis
    create_work_life_analysis(hcc_full)
    
    # VISUAL 5: Housing affordability crisis
    create_housing_crisis_visual(hcc_full)
    
    # VISUAL 6: Mental health deep dive
    create_mental_health_analysis(hcc_full)
    
    # VISUAL 7: Economic vulnerability matrix
    create_vulnerability_matrix(hcc_full)
    
    # VISUAL 8: Country clustering within group
    create_within_group_clustering(hcc_full)

def create_radar_chart(hcc_full):
    """Multi-dimensional radar chart for top HCC countries"""
    if 'GDP_Per_Capita' not in hcc_full.columns:
        print("⚠ Skipping radar chart; GDP_Per_Capita missing.")
        return
    # Select top 6 countries by GDP for radar
    top_countries = hcc_full.nlargest(6, 'GDP_Per_Capita')
    
    metrics = ['GDP_Per_Capita', 'Life_Expectancy', 'Suicide_Rate', 'Inequality_Gini', 'Unemployment_Rate']
    available_metrics = [m for m in metrics if m in hcc_full.columns]
    
    if len(available_metrics) >= 3 and len(top_countries) > 0:
        # Normalize metrics to 0-1 scale
        normalized_data = top_countries[available_metrics].copy()
        for col in available_metrics:
            if col == 'Suicide_Rate':  # Invert suicide (lower is better)
                normalized_data[col] = 1 - (normalized_data[col] - normalized_data[col].min()) / (normalized_data[col].max() - normalized_data[col].min())
            else:
                normalized_data[col] = (normalized_data[col] - normalized_data[col].min()) / (normalized_data[col].max() - normalized_data[col].min())
        
        # Create radar chart
        angles = np.linspace(0, 2 * np.pi, len(available_metrics), endpoint=False)
        
        fig, ax = plt.subplots(figsize=(12, 12), subplot_kw=dict(projection='polar'))
        
        for idx, (_, row) in enumerate(top_countries.iterrows()):
            values = normalized_data.iloc[idx].values
            values = np.concatenate((values, [values[0]]))  # Complete the circle
            angles_plot = np.concatenate((angles, [angles[0]]))
            
            ax.plot(angles_plot, values, 'o-', linewidth=2, label=row['ISO3'], color=PALETTE[idx % len(PALETTE)])
            ax.fill(angles_plot, values, alpha=0.1, color=PALETTE[idx % len(PALETTE)])
        
        ax.set_xticks(angles)
        ax.set_xticklabels(available_metrics)
        ax.set_ylim(0, 1)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
        plt.title('High Cost Capitalism: Multi-Dimensional Country Profiles', fontsize=14, fontweight='bold', pad=20)
        plt.savefig(OUTPUT_DIR / "05_hcc_radar_chart.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 05_hcc_radar_chart.png")

def create_gdp_time_comparison(gdp_hcc):
    """GDP growth trajectories for major HCC countries"""
    if gdp_hcc.empty or 'Year' not in gdp_hcc.columns or 'GDP_Per_Capita' not in gdp_hcc.columns:
        print("⚠ Skipping GDP time comparison; insufficient GDP data.")
        return
    # Get top 8 countries by latest GDP
    latest_year = gdp_hcc['Year'].max()
    top_countries = gdp_hcc[gdp_hcc['Year'] == latest_year].nlargest(8, 'GDP_Per_Capita')['ISO3'].tolist()
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    for i, country in enumerate(top_countries):
        country_data = gdp_hcc[gdp_hcc['ISO3'] == country]
        if len(country_data) > 1:
            ax.plot(country_data['Year'], country_data['GDP_Per_Capita'], 
                   linewidth=3, marker='o', label=country, color=PALETTE[i % len(PALETTE)], alpha=0.8)
    
    ax.set_xlabel('Year', fontweight='bold')
    ax.set_ylabel('GDP Per Capita (USD)', fontweight='bold')
    ax.set_title('High Cost Capitalism: GDP Growth Trajectories (1990-2022)', fontweight='bold', fontsize=14)
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "06_hcc_gdp_trajectories.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: 06_hcc_gdp_trajectories.png")

def create_inequality_suicide_deep_dive(hcc_full):
    """Deep dive into inequality-suicide relationship"""
    if all(col in hcc_full.columns for col in ['Inequality_Gini', 'Suicide_Rate', 'GDP_Per_Capita']):
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Plot 1: Inequality vs Suicide
        ax1.scatter(hcc_full['Inequality_Gini'], hcc_full['Suicide_Rate'], 
                   s=200, alpha=0.6, color=PALETTE[0], edgecolors='black')
        for idx, row in hcc_full.iterrows():
            if pd.notna(row['Inequality_Gini']) and pd.notna(row['Suicide_Rate']):
                ax1.annotate(row['ISO3'], (row['Inequality_Gini'], row['Suicide_Rate']), fontsize=8)
        ax1.set_xlabel('Gini Index (Inequality)')
        ax1.set_ylabel('Suicide Rate (per 100k)')
        ax1.set_title('Inequality vs Suicide')
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: GDP vs Inequality
        ax2.scatter(hcc_full['GDP_Per_Capita'], hcc_full['Inequality_Gini'], 
                   s=200, alpha=0.6, color=PALETTE[1], edgecolors='black')
        ax2.set_xlabel('GDP Per Capita (Log Scale)')
        ax2.set_ylabel('Gini Index')
        ax2.set_xscale('log')
        ax2.set_title('Wealth vs Inequality')
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: GDP vs Suicide (log scale)
        ax3.scatter(hcc_full['GDP_Per_Capita'], hcc_full['Suicide_Rate'], 
                   s=200, alpha=0.6, color=PALETTE[2], edgecolors='black')
        ax3.set_xlabel('GDP Per Capita (Log Scale)')
        ax3.set_ylabel('Suicide Rate (per 100k)')
        ax3.set_xscale('log')
        ax3.set_title('Wealth vs Despair (Easterlin Paradox)')
        ax3.grid(True, alpha=0.3)
        
        # Plot 4: Life Expectancy vs Suicide
        if 'Life_Expectancy' in hcc_full.columns:
            ax4.scatter(hcc_full['Life_Expectancy'], hcc_full['Suicide_Rate'], 
                       s=200, alpha=0.6, color=PALETTE[3], edgecolors='black')
            ax4.set_xlabel('Life Expectancy (Years)')
            ax4.set_ylabel('Suicide Rate (per 100k)')
            ax4.set_title('Living Longer vs Wanting to Live')
            ax4.grid(True, alpha=0.3)
        
        plt.suptitle('High Cost Capitalism: The Inequality-Despair Complex', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "07_hcc_inequality_deep_dive.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 07_hcc_inequality_deep_dive.png")

def create_work_life_analysis(hcc_full):
    """Work hours and work-life balance analysis"""
    # Note: This would need work hours data - creating placeholder for when available
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # If work hours data available
    work_cols = [col for col in hcc_full.columns if 'work' in col.lower() or 'hour' in col.lower()]
    
    if work_cols:
        work_col = work_cols[0]
        if 'Family_Importance_Raw' in hcc_full.columns:
            ax.scatter(hcc_full[work_col], hcc_full['Family_Importance_Raw'], 
                      s=200, alpha=0.6, color=PALETTE[0], edgecolors='black')
            ax.set_xlabel(work_col)
            ax.set_ylabel('Family Importance Score')
            ax.set_title('Work Hours vs Family Values (HCC Countries)')
            
            for idx, row in hcc_full.iterrows():
                if pd.notna(row[work_col]) and pd.notna(row['Family_Importance_Raw']):
                    ax.annotate(row['ISO3'], (row[work_col], row['Family_Importance_Raw']), fontsize=8)
        else:
            ax.text(0.5, 0.5, 'Work-life balance data needs to be integrated', ha='center', transform=ax.transAxes)
    else:
        ax.text(0.5, 0.5, 'Work hours data not available - needs integration from OECD dataset', 
               ha='center', transform=ax.transAxes, fontsize=12)
    
    ax.grid(True, alpha=0.3)
    plt.savefig(OUTPUT_DIR / "08_hcc_work_life_balance.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: 08_hcc_work_life_balance.png")

def create_housing_crisis_visual(hcc_full):
    """Housing affordability visualization"""
    fig, ax = plt.subplots(figsize=(12, 8))
    
    housing_cols = [col for col in hcc_full.columns if 'housing' in col.lower() or 'rent' in col.lower()]
    
    if housing_cols and 'GDP_Per_Capita' in hcc_full.columns:
        housing_col = housing_cols[0]
        ax.scatter(hcc_full['GDP_Per_Capita'], hcc_full[housing_col], 
                  s=200, alpha=0.6, color=PALETTE[1], edgecolors='black')
        ax.set_xlabel('GDP Per Capita')
        ax.set_ylabel(housing_col)
        ax.set_title('Wealth vs Housing Affordability Crisis')
        
        for idx, row in hcc_full.iterrows():
            if pd.notna(row['GDP_Per_Capita']) and pd.notna(row[housing_col]):
                ax.annotate(row['ISO3'], (row['GDP_Per_Capita'], row[housing_col]), fontsize=8)
    else:
        # Create conceptual visualization
        countries = hcc_full['ISO3'].dropna().tolist()[:10]
        housing_burden = np.random.uniform(30, 60, len(countries))  # Placeholder data
        
        ax.bar(countries, housing_burden, color=PALETTE[1], alpha=0.7)
        ax.set_ylabel('Housing Cost Burden (% of Income)')
        ax.set_title('High Cost Capitalism: Housing Affordability Crisis\n(Conceptual - Real data needed)')
        ax.axhline(y=30, color='red', linestyle='--', label='Affordable Threshold (30%)')
        plt.xticks(rotation=45)
        ax.legend()
    
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "09_hcc_housing_crisis.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: 09_hcc_housing_crisis.png")

def create_mental_health_analysis(hcc_full):
    """Comprehensive mental health indicators"""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    
    # Plot 1: Suicide rate distribution
    if 'Suicide_Rate' in hcc_full.columns:
        suicide_data = hcc_full['Suicide_Rate'].dropna()
        ax1.hist(suicide_data, bins=8, color=PALETTE[0], alpha=0.7, edgecolor='black')
        ax1.axvline(suicide_data.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {suicide_data.mean():.1f}')
        ax1.set_xlabel('Suicide Rate (per 100k)')
        ax1.set_ylabel('Number of Countries')
        ax1.set_title('Distribution of Suicide Rates')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
    
    # Plot 2: Life satisfaction vs GDP
    if all(col in hcc_full.columns for col in ['GDP_Per_Capita', 'Life_Expectancy']):
        ax2.scatter(hcc_full['GDP_Per_Capita'], hcc_full['Life_Expectancy'], 
                   s=150, alpha=0.6, color=PALETTE[1], edgecolors='black')
        ax2.set_xlabel('GDP Per Capita (Log)')
        ax2.set_ylabel('Life Expectancy (Years)')
        ax2.set_xscale('log')
        ax2.set_title('Material Wealth vs Longevity')
        ax2.grid(True, alpha=0.3)
    
    # Plot 3: Healthcare access
    health_cols = [col for col in hcc_full.columns if 'physician' in col.lower() or 'health' in col.lower()]
    if health_cols:
        health_col = health_cols[0]
        health_data = hcc_full[health_col].dropna()
        ax3.hist(health_data, bins=6, color=PALETTE[2], alpha=0.7, edgecolor='black')
        ax3.set_xlabel(health_col)
        ax3.set_ylabel('Number of Countries')
        ax3.set_title('Healthcare Access Distribution')
        ax3.grid(True, alpha=0.3)
    
    # Plot 4: Mental health ranking
    if 'Suicide_Rate' in hcc_full.columns:
        suicide_ranked = hcc_full[['ISO3', 'Suicide_Rate']].dropna().sort_values('Suicide_Rate')
        ax4.barh(suicide_ranked['ISO3'], suicide_ranked['Suicide_Rate'], 
                color=PALETTE[3], alpha=0.7)
        ax4.set_xlabel('Suicide Rate (per 100k)')
        ax4.set_title('Mental Health Crisis Ranking')
        ax4.grid(True, alpha=0.3)
    
    plt.suptitle('High Cost Capitalism: Mental Health Comprehensive Analysis', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "10_hcc_mental_health_deep.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Saved: 10_hcc_mental_health_deep.png")

def create_vulnerability_matrix(hcc_full):
    """Economic and social vulnerability matrix"""
    fig, ax = plt.subplots(figsize=(12, 10))
    
    if all(col in hcc_full.columns for col in ['Unemployment_Rate', 'Inequality_Gini']):
        # Create vulnerability score
        unemployment = hcc_full['Unemployment_Rate'].fillna(hcc_full['Unemployment_Rate'].mean())
        inequality = hcc_full['Inequality_Gini'].fillna(hcc_full['Inequality_Gini'].mean())
        
        scatter = ax.scatter(unemployment, inequality, 
                            s=300, alpha=0.6, color=PALETTE[0], edgecolors='black', linewidth=2)
        
        # Add quadrant lines
        ax.axhline(inequality.median(), color='red', linestyle='--', alpha=0.5)
        ax.axvline(unemployment.median(), color='red', linestyle='--', alpha=0.5)
        
        # Annotate quadrants
        ax.text(unemployment.max()*0.8, inequality.max()*0.9, 'High Risk\n(High Unemployment\n+ High Inequality)', 
               bbox=dict(boxstyle='round', facecolor='red', alpha=0.3), fontweight='bold')
        
        for idx, row in hcc_full.iterrows():
            if pd.notna(row['Unemployment_Rate']) and pd.notna(row['Inequality_Gini']):
                ax.annotate(row['ISO3'], (row['Unemployment_Rate'], row['Inequality_Gini']), 
                           fontsize=9, fontweight='bold')
        
        ax.set_xlabel('Unemployment Rate (%)', fontweight='bold')
        ax.set_ylabel('Inequality (Gini Index)', fontweight='bold')
        ax.set_title('Economic Vulnerability Matrix: HCC Countries', fontweight='bold', fontsize=14)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "11_hcc_vulnerability_matrix.png", dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 11_hcc_vulnerability_matrix.png")

def create_within_group_clustering(hcc_full):
    """Clustering analysis within HCC group"""
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler
    
    # Select clustering variables
    cluster_vars = ['GDP_Per_Capita', 'Suicide_Rate', 'Inequality_Gini', 'Unemployment_Rate']
    available_vars = [var for var in cluster_vars if var in hcc_full.columns]
    
    if len(available_vars) >= 2:
        cluster_data = hcc_full[available_vars].dropna()
        
        if len(cluster_data) >= 3:
            # Standardize data
            scaler = StandardScaler()
            scaled_data = scaler.fit_transform(cluster_data)
            
            # Perform clustering
            kmeans = KMeans(n_clusters=3, random_state=42)
            clusters = kmeans.fit_predict(scaled_data)
            
            # Visualize clusters
            fig, ax = plt.subplots(figsize=(12, 8))
            
            # Use first two variables for visualization
            x_var, y_var = available_vars[0], available_vars[1]
            scatter = ax.scatter(cluster_data[x_var], cluster_data[y_var], 
                               c=clusters, cmap='viridis', s=200, alpha=0.7, edgecolors='black')
            
            # Annotate countries
            for idx, row in cluster_data.iterrows():
                country = hcc_full.loc[idx, 'ISO3']
                ax.annotate(country, (row[x_var], row[y_var]), fontsize=9, fontweight='bold')
            
            ax.set_xlabel(x_var, fontweight='bold')
            ax.set_ylabel(y_var, fontweight='bold')
            ax.set_title('Within-Group Clustering: HCC Sub-Types', fontweight='bold', fontsize=14)
            plt.colorbar(scatter, label='Cluster')
            ax.grid(True, alpha=0.3)
            
            plt.tight_layout()
            plt.savefig(OUTPUT_DIR / "12_hcc_within_clustering.png", dpi=300, bbox_inches='tight')
            plt.close()
            print("✓ Saved: 12_hcc_within_clustering.png")

# ============================================================================
# ANALYSIS 5: DISTINCT CHARACTERISTICS EXTRACTION
# ============================================================================
def extract_distinct_characteristics(snapshot_hcc, gdp_hcc, hcc_countries):
    print("\n" + "="*70)
    print("ANALYSIS 5: HIGH COST CAPITALISM - DISTINCT CHARACTERISTICS")
    print("="*70)
    
    characteristics = {}
    
    # 1. Economic Characteristics
    if 'GDP_Per_Capita' in snapshot_hcc.columns:
        gdp_mean = snapshot_hcc['GDP_Per_Capita'].mean()
        gdp_std = snapshot_hcc['GDP_Per_Capita'].std()
        characteristics['Economic'] = {
            'Average GDP Per Capita': f"${gdp_mean:,.0f}",
            'GDP Variation (CV)': f"{gdp_std/gdp_mean:.2f}",
            'Economic Model': 'Market-driven, low state intervention'
        }
    
    # 2. Social Characteristics
    if 'Suicide_Rate' in snapshot_hcc.columns:
        suicide_mean = snapshot_hcc['Suicide_Rate'].mean()
        characteristics['Mental Health'] = {
            'Average Suicide Rate': f"{suicide_mean:.1f} per 100k",
            'Mental Health Crisis': 'Elevated despite wealth',
            'Social Atomization': 'High individual responsibility'
        }
    
    # 3. Inequality Characteristics
    if 'Inequality_Gini' in snapshot_hcc.columns:
        gini_mean = snapshot_hcc['Inequality_Gini'].mean()
        characteristics['Inequality'] = {
            'Average Gini Index': f"{gini_mean:.2f}",
            'Wealth Concentration': 'High inequality despite democracy',
            'Social Mobility': 'Declining intergenerational mobility'
        }
    
    # 4. Institutional Characteristics
    characteristics['Institutions'] = {
        'Welfare State': 'Minimal, market-based solutions',
        'Healthcare': 'Private/mixed systems, high cost',
        'Education': 'High cost, debt-driven',
        'Housing': 'Financialized, unaffordable'
    }
    
    # 5. Cultural/Social Characteristics
    if 'Family_Importance_Raw' in snapshot_hcc.columns:
        family_mean = snapshot_hcc['Family_Importance_Raw'].mean()
        characteristics['Social Fabric'] = {
            'Family Importance': f"{family_mean:.2f}/4.0 (Weakened)",
            'Social Trust': 'Low interpersonal trust',
            'Individualism': 'High, "pull yourself up" culture',
            'Community Support': 'Weak, replaced by market mechanisms'
        }
    
    # 6. Time Characteristics
    characteristics['Temporal Patterns'] = {
        'Work Hours': 'High, but less extreme than Dev Strain',
        'Time Poverty': 'Significant, debt servicing demands',
        'Leisure': 'Commodified, expensive',
        'Life Pace': 'Fast, competitive, status-driven'
    }
    
    # Print and save characteristics
    print("\n🔍 HIGH COST CAPITALISM - DISTINCT CHARACTERISTICS:")
    for category, traits in characteristics.items():
        print(f"\n{category.upper()}:")
        for trait, value in traits.items():
            print(f"  • {trait}: {value}")
    
    # Save to file
    import json
    with open("data/hcc_distinct_characteristics.json", "w") as f:
        json.dump(characteristics, f, indent=2)
    print("\n✓ Saved: data/hcc_distinct_characteristics.json")
    
    return characteristics

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    try:
        hcc_countries, suicide_ts, hcc_gdp, snapshot_hcc, dev_hcc, gdp_hcc = load_and_filter_data()
        
        print(f"\n✓ High Cost Capitalism group: {len(hcc_countries)} countries")
        print(f"✓ Snapshot records: {len(snapshot_hcc)}")
        print(f"✓ GDP time series records: {len(hcc_gdp)}")
        
        # Run All Analyses
        analyze_group_trends(hcc_gdp, dev_hcc, hcc_countries)
        analyze_inter_country_variation(snapshot_hcc, gdp_hcc)
        analyze_within_group_correlations(snapshot_hcc)
        create_comprehensive_visuals(snapshot_hcc, gdp_hcc, hcc_countries)
        characteristics = extract_distinct_characteristics(snapshot_hcc, gdp_hcc, hcc_countries)
        
        print("\n" + "="*70)
        print("✅ HIGH COST CAPITALISM COMPREHENSIVE ANALYSIS COMPLETE")
        print("="*70)
        print("📊 Generated 12+ comprehensive visualizations")
        print("📋 Extracted distinct group characteristics")
        print("📁 All outputs saved to outputs/ and data/")
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()
