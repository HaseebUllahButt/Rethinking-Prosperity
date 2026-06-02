import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats

# -----------------------------------------------------------------------------
# CONFIGURATION & STYLE
# -----------------------------------------------------------------------------
OUTPUT_DIR = Path("outputs/global")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Premium "Semi-Transparent" Aesthetic
def setup_style():
    plt.style.use('default') # Switched to default white
    sns.set_context("talk")
    plt.rcParams['figure.figsize'] = (14, 8)
    plt.rcParams['axes.grid'] = True
    plt.rcParams['grid.alpha'] = 0.3 # Slightly stronger grid for white bg
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['axes.titlesize'] = 18
    plt.rcParams['axes.labelsize'] = 14
    plt.rcParams['figure.facecolor'] = 'white'
    plt.rcParams['axes.facecolor'] = 'white'
    
    # Custom color palette (Teal/Coral deviation) - Kept vibrant for white bg
    return ["#008B8B", "#FF4500", "#483D8B", "#DAA520", "#228B22"] # Slightly darker versions for contrast

PALETTE = setup_style()

# -----------------------------------------------------------------------------
# DATA LOADING
# -----------------------------------------------------------------------------
def load_data():
    print("Loading datasets from scripts/data/...")
    
    # 1. Global Time Series (Suicide)
    suicide_ts = pd.read_csv("scripts/data/global_suicide_timeseries.csv")
    suicide_ts = suicide_ts.rename(columns={"year": "Year", "mean_rate": "Suicide_Rate_Global"})
    
    # 2. Global Time Series (GDP)
    gdp_data = pd.read_csv("scripts/data/merged_country_data.csv")
    
    # MAP NAMES
    gdp_data = gdp_data.rename(columns={
        "GDP total": "GDP_Total", 
        "GDP per capita": "GDP_Per_Capita",
        "Code": "ISO3"
    })
    
    # Aggregating GDP to global level
    global_gdp = gdp_data.groupby("Year").agg({
        "GDP_Total": "sum",
        "GDP_Per_Capita": "mean" 
    }).reset_index()
    
    # 3. Development Time Series (New)
    dev_ts = pd.read_csv("scripts/data/wdi_extra_timeseries.csv")
    
    # 4. Cross-sectional Snapshot
    snapshot = pd.read_csv("scripts/data/merged_data.csv")
    
    # MERGE GDP INTO SNAPSHOT
    gdp_2020 = gdp_data[gdp_data['Year'] == 2020][['ISO3', 'GDP_Per_Capita']]
    snapshot = pd.merge(snapshot, gdp_2020, on='ISO3', how='left')
    
    # Merge latest life-expectancy data so the reality-check visual can render
    life_year = dev_ts[dev_ts['Life_Expectancy'].notna()]['Year'].max()
    life_latest = (
        dev_ts[(dev_ts['Year'] == life_year) & dev_ts['Life_Expectancy'].notna()]
        [['ISO3', 'Life_Expectancy']]
    )
    snapshot = pd.merge(snapshot, life_latest, on='ISO3', how='left')
    
    return suicide_ts, global_gdp, snapshot, dev_ts

# -----------------------------------------------------------------------------
# ANALYSIS 1: THE GREAT DECOUPLING (TIME SERIES)
# -----------------------------------------------------------------------------
def analyze_decoupling(suicide_ts, global_gdp):
    print("Analyzing 'The Great Decoupling'...")
    
    # Merge on Year
    df = pd.merge(suicide_ts, global_gdp, on="Year", how="inner")
    df = df[(df['Year'] >= 1990) & (df['Year'] <= 2022)] # Focus on modern era
    
    # Normalize for comparison (Index 1990 = 100)
    base_year = 1990
    try:
        base_gdp = df.loc[df['Year'] == base_year, 'GDP_Total'].values[0]
        base_suicide = df.loc[df['Year'] == base_year, 'Suicide_Rate_Global'].values[0]
        
        df['GDP_Index'] = (df['GDP_Total'] / base_gdp) * 100
        df['Suicide_Index'] = (df['Suicide_Rate_Global'] / base_suicide) * 100
    except (IndexError, KeyError):
        print("Warning: 1990 data missing or validation failed, skipping indexing")
    
    # Visual: Dual Axis Plot
    fig, ax1 = plt.subplots(figsize=(14, 8))
    
    # Plot GDP (Area chart preferred for "Foundation")
    color_gdp = PALETTE[0]
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Global GDP (Trillions)', color=color_gdp)
    ax1.fill_between(df['Year'], df['GDP_Total'], color=color_gdp, alpha=0.2)
    ax1.plot(df['Year'], df['GDP_Total'], color=color_gdp, linewidth=3, label='Global GDP')
    ax1.tick_params(axis='y', labelcolor=color_gdp)
    
    # Create second axis for Suicide
    ax2 = ax1.twinx()
    color_suicide = PALETTE[1]
    ax2.set_ylabel('Global Suicide Rate (per 100k)', color=color_suicide)
    ax2.plot(df['Year'], df['Suicide_Rate_Global'], color=color_suicide, linewidth=4, linestyle='--', label='Suicide Rate')
    ax2.tick_params(axis='y', labelcolor=color_suicide)
    
    plt.title("The Prosperity Paradox: Global Wealth vs. Mental Health (1990-2022)", pad=20)
    
    # Add critical annotation
    correlation = df['GDP_Total'].corr(df['Suicide_Rate_Global'])
    plt.figtext(0.15, 0.8, f"Correlation: r = {correlation:.2f}\nDecoupling evident post-2000", 
                bbox=dict(facecolor='black', alpha=0.5, edgecolor='none', boxstyle='round,pad=0.5'), color='white')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "global_decoupling_trend.png", dpi=300, bbox_inches='tight')
    plt.close()
    
    return df

# -----------------------------------------------------------------------------
# ANALYSIS 2: CROSS-SECTIONAL CORRELATIONS (SNAPSHOT)
# -----------------------------------------------------------------------------
def analyze_snapshot_correlations(snapshot):
    print("Analyzing Cross-sectional Correlations...")
    
    # RENAME for Analysis
    snapshot = snapshot.rename(columns={
        'Gini_Index': 'Inequality_Gini',
        'Family_Trust_Raw': 'Social_Support',
        'Corruption_Control': 'Perceptions_Corruption'
    })

    # Select key numeric columns
    cols = [
        'GDP_Per_Capita', 
        'Suicide_Rate', 
        'Inequality_Gini', 
        'Social_Support', 
        'Family_Importance_Raw',
        'Perceptions_Corruption',
        'Unemployment_Rate',
        'Wealth_Top10_Share',
        'Life_Expectancy',
        'Literacy_Rate',
        'Physicians_Per_1000'
    ]
    
    # Check which exist
    existing_cols = [c for c in cols if c in snapshot.columns]
    
    if len(existing_cols) < 2:
        print(f"Not enough columns for correlation matrix. Found: {existing_cols}")
        print(f"Available cols: {snapshot.columns.tolist()}")
        return

    corr = snapshot[existing_cols].corr(method='spearman') # Spearman for non-linear rank
    
    # Visual: Heatmap with semi-transparent look
    plt.figure(figsize=(14, 12)) # Larger for more vars
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", 
                linewidths=0.5, linecolor='black', alpha=0.9, cbar_kws={'shrink': 0.8})
    plt.title("Extended Global Correlation Matrix (Spearman)", pad=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "global_correlation_matrix.png", dpi=300, bbox_inches='tight')
    plt.close()
    
    # Scatter: GDP vs Suicide
    if 'GDP_Per_Capita' in snapshot.columns and 'Suicide_Rate' in snapshot.columns:
        plt.figure(figsize=(12, 8))
        sns.regplot(data=snapshot, x='GDP_Per_Capita', y='Suicide_Rate', 
                    scatter_kws={'alpha':0.5, 'color': PALETTE[2], 's': 80}, 
                    line_kws={'color': PALETTE[1], 'linewidth': 3})
        plt.xscale('log')
        plt.xlabel('GDP Per Capita (Log Scale)')
        plt.ylabel('Suicide Rate (per 100k)')
        plt.title("Wealth vs Despair: No Linear Fix (Global Snapshot)", pad=20)
        plt.grid(True, alpha=0.1)
        
        # Annotate Top Outliers
        if 'ISO3' in snapshot.columns:
             top_suicide = snapshot.nlargest(5, 'Suicide_Rate')
             for _, row in top_suicide.iterrows():
                 plt.text(row['GDP_Per_Capita'], row['Suicide_Rate'], row['ISO3'], 
                          fontsize=9, alpha=0.9, color='black', fontweight='bold')
                 
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "gdp_suicide_scatter.png", dpi=300, bbox_inches='tight')
        plt.close()
        
    # NEW VISUAL: Reality Check (Life Exp vs Suicide)
    if 'Life_Expectancy' in snapshot.columns and 'Suicide_Rate' in snapshot.columns:
        fig, ax = plt.subplots(figsize=(12, 8))
        ax.set_facecolor('white')
        sns.scatterplot(data=snapshot, x='Life_Expectancy', y='Suicide_Rate', 
                        hue='GDP_Per_Capita', palette='viridis', size='GDP_Per_Capita', sizes=(20, 300), alpha=0.7, ax=ax)
        ax.set_xlabel('Life Expectancy (Years)')
        ax.set_ylabel('Suicide Rate (per 100k)')
        ax.set_title("The Reality Check: Living Longer ≠ Wanting to Live", pad=20)
        
        # Add trend line
        sns.regplot(data=snapshot, x='Life_Expectancy', y='Suicide_Rate', scatter=False, color=PALETTE[3], ci=None, ax=ax)
        
        ax.grid(True, alpha=0.2)
        plt.tight_layout()
        fig.savefig(OUTPUT_DIR / "reality_check_life_suicide.png", dpi=300, bbox_inches='tight')
        plt.close(fig)

# -----------------------------------------------------------------------------
# ANALYSIS 3: MATERIAL PROGRESS TRENDS (REALITY CHECK)
# -----------------------------------------------------------------------------
def analyze_development_trends(dev_ts):
    print("Analyzing Material Progress Trends...")
    
    # Aggregate to Global Mean per Year
    global_dev = dev_ts.groupby("Year").mean(numeric_only=True).reset_index()
    global_dev = global_dev[global_dev['Year'] >= 1990] # Focus on recent history
    
    # Visual: 2x2 Grid
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    axes = axes.flatten()
    
    metrics = {
        'Life_Expectancy': {'title': 'Global Life Expectancy', 'color': PALETTE[0], 'ylabel': 'Years'},
        'Literacy_Rate': {'title': 'Global Literacy Rate', 'color': PALETTE[4], 'ylabel': '% of Adults'},
        'Infant_Mortality_Rate': {'title': 'Global Infant Mortality', 'color': PALETTE[1], 'ylabel': 'Per 1,000 live births'},
        'Hospital_Beds_Per_1000': {'title': 'Hospital Beds Access', 'color': PALETTE[2], 'ylabel': 'Per 1,000 people'}
    }
    
    for i, (col, meta) in enumerate(metrics.items()):
        ax = axes[i]
        if col in global_dev.columns:
            # Drop NAs for clean lines
            data = global_dev[['Year', col]].dropna()
            
            ax.plot(data['Year'], data[col], color=meta['color'], linewidth=3, marker='o', markersize=4, alpha=0.8)
            ax.set_title(meta['title'])
            ax.set_ylabel(meta['ylabel'])
            ax.grid(True, alpha=0.2)
            
            # Trend Line or Shade
            ax.fill_between(data['Year'], data[col], color=meta['color'], alpha=0.1)
        else:
            ax.text(0.5, 0.5, f"Data missing for {col}", ha='center')
            
    plt.suptitle("The Economic Reality: Material Conditions Are Improving", fontsize=20)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(OUTPUT_DIR / "global_material_progress.png", dpi=300, bbox_inches='tight')
    plt.close()

# -----------------------------------------------------------------------------
# MAIN
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    try:
        suicide_ts, global_gdp, snapshot, dev_ts = load_data()
        
        # Run Analyses
        analyze_decoupling(suicide_ts, global_gdp)
        analyze_snapshot_correlations(snapshot)
        analyze_development_trends(dev_ts)
        
        print("Global Analysis Complete. Visualizations saved to outputs/global/")
        
    except Exception as e:
        print(f"Error during analysis: {e}")
