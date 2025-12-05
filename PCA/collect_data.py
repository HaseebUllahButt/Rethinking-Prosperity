"""
Data Collection Script for PCA Analysis
Collects all required institutional support, family support, and demographic data
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("DATA COLLECTION FOR PCA ANALYSIS")
print("=" * 80)

# Set paths
base_dir = Path('/home/haseeb/Downloads/WDI_CSV')
pca_dir = base_dir / 'PCA'
data_dir = base_dir / 'data'
raw_dir = data_dir / 'raw'
processed_dir = data_dir / 'processed'

# Create output directory
output_dir = pca_dir / 'collected_data'
output_dir.mkdir(exist_ok=True)

print(f"\n✓ Output directory: {output_dir}")

# ============================================================================
# 1. EXTRACT WDI INDICATORS
# ============================================================================
print("\n" + "=" * 80)
print("1. EXTRACTING WDI INDICATORS")
print("=" * 80)

wdi_file = raw_dir / 'WDI' / 'WDICSV.csv'
print(f"Reading: {wdi_file}")

# Read WDI data
wdi = pd.read_csv(wdi_file)
print(f"✓ Loaded WDI data: {wdi.shape[0]:,} rows")

# WDI indicators we need
wdi_indicators = {
    'SE.XPD.TOTL.GD.ZS': 'PublicEducationExpenditure',
    'SP.POP.TOTL': 'PopulationTotal',
    'SP.POP.0014.TO': 'Age0_14',
    'SP.POP.1564.TO': 'Age15_64', 
    'SP.POP.65UP.TO': 'Age65Plus',
    'SP.URB.TOTL.IN.ZS': 'Urbanization',
    'NY.GDP.PCAP.PP.KD': 'GDPperCapita_PPP',
    'NY.GDP.PCAP.KD': 'GDPperCapita_Constant',
    'SL.UEM.TOTL.ZS': 'UnemploymentRate',
    'SI.SPR.PCAP': 'SocialSpendingPerCapita',
    'SH.XPD.GHED.GD.ZS': 'PublicHealthExpenditure'
}

# Filter WDI data for our indicators
wdi_filtered = wdi[wdi['Indicator Code'].isin(wdi_indicators.keys())].copy()
print(f"✓ Filtered to {len(wdi_indicators)} indicators: {wdi_filtered.shape[0]:,} rows")

# Reshape to long format if needed
year_cols = [col for col in wdi.columns if col.isdigit()]
print(f"✓ Found year columns: {year_cols[0]} to {year_cols[-1]}")

# Melt to long format
id_vars = ['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code']
wdi_long = wdi_filtered.melt(
    id_vars=id_vars,
    value_vars=year_cols,
    var_name='Year',
    value_name='Value'
)

# Convert year to integer
wdi_long['Year'] = wdi_long['Year'].astype(int)

# Pivot to wide format with indicator codes as columns
wdi_wide = wdi_long.pivot_table(
    index=['Country Code', 'Country Name', 'Year'],
    columns='Indicator Code',
    values='Value'
).reset_index()

# Rename columns
wdi_wide.rename(columns=wdi_indicators, inplace=True)

print(f"✓ Reshaped WDI data: {wdi_wide.shape}")
print(f"  Countries: {wdi_wide['Country Code'].nunique()}")
print(f"  Years: {wdi_wide['Year'].min()} - {wdi_wide['Year'].max()}")

# Save WDI extract
wdi_output = output_dir / 'wdi_indicators_extracted.csv'
wdi_wide.to_csv(wdi_output, index=False)
print(f"✓ Saved: {wdi_output}")

# ============================================================================
# 2. LOAD PUBLIC HEALTH EXPENDITURE
# ============================================================================
print("\n" + "=" * 80)
print("2. LOADING PUBLIC HEALTH EXPENDITURE")
print("=" * 80)

health_file = pca_dir / 'API_SH.XPD.GHED.GD.ZS_DS2_en_csv_v2_376.csv'
print(f"Reading: {health_file}")

try:
    # Try reading with different skip rows to find the header
    health_data = pd.read_csv(health_file, skiprows=4)
    print(f"✓ Loaded health data: {health_data.shape}")
    
    # Melt to long format
    year_cols = [col for col in health_data.columns if str(col).isdigit()]
    health_long = health_data.melt(
        id_vars=['Country Name', 'Country Code'],
        value_vars=year_cols,
        var_name='Year',
        value_name='PublicHealthExpenditure'
    )
    health_long['Year'] = pd.to_numeric(health_long['Year'], errors='coerce')
    
    health_output = output_dir / 'health_expenditure.csv'
    health_long.to_csv(health_output, index=False)
    print(f"✓ Saved: {health_output}")
    
except Exception as e:
    print(f"⚠ Warning: Could not process health data: {e}")
    print("  (Will use WDI version instead)")

# ============================================================================
# 3. LOAD OECD FAMILY DATA
# ============================================================================
print("\n" + "=" * 80)
print("3. LOADING OECD FAMILY/SOCIETAL SUPPORT DATA")
print("=" * 80)

# 3.1 Fertility Rates
print("\n3.1 Fertility Rates")
fertility_file = pca_dir / 'SF_2_1_Fertility_rates.xlsx'
try:
    fertility = pd.read_excel(fertility_file, sheet_name=0)
    print(f"✓ Loaded fertility data: {fertility.shape}")
    fertility_output = output_dir / 'fertility_rates.csv'
    fertility.to_csv(fertility_output, index=False)
    print(f"✓ Saved: {fertility_output}")
except Exception as e:
    print(f"⚠ Error loading fertility data: {e}")

# 3.2 Marriage & Divorce Rates
print("\n3.2 Marriage & Divorce Rates")
marriage_file = pca_dir / 'SF_3_1_Marriage_divorce_rates.xlsx'
try:
    marriage = pd.read_excel(marriage_file, sheet_name=0)
    print(f"✓ Loaded marriage/divorce data: {marriage.shape}")
    marriage_output = output_dir / 'marriage_divorce_rates.csv'
    marriage.to_csv(marriage_output, index=False)
    print(f"✓ Saved: {marriage_output}")
except Exception as e:
    print(f"⚠ Error loading marriage data: {e}")

# 3.3 Cohabitation Rates
print("\n3.3 Cohabitation Rates")
cohab_file = pca_dir / 'SF_3-3-Cohabitation-forms-partnership.xlsx'
try:
    cohabitation = pd.read_excel(cohab_file, sheet_name=0)
    print(f"✓ Loaded cohabitation data: {cohabitation.shape}")
    cohab_output = output_dir / 'cohabitation_rates.csv'
    cohabitation.to_csv(cohab_output, index=False)
    print(f"✓ Saved: {cohab_output}")
except Exception as e:
    print(f"⚠ Error loading cohabitation data: {e}")

# 3.4 Living Arrangements of Children
print("\n3.4 Living Arrangements of Children")
living_file = pca_dir / 'SF_1_3_Living-arrangements-children.xls'
try:
    living = pd.read_excel(living_file, sheet_name=0)
    print(f"✓ Loaded living arrangements data: {living.shape}")
    living_output = output_dir / 'living_arrangements_children.csv'
    living.to_csv(living_output, index=False)
    print(f"✓ Saved: {living_output}")
except Exception as e:
    print(f"⚠ Error loading living arrangements data: {e}")

# ============================================================================
# 4. LOAD HOUSEHOLD SIZE DATA
# ============================================================================
print("\n" + "=" * 80)
print("4. LOADING UN DESA HOUSEHOLD SIZE DATA")
print("=" * 80)

household_file = pca_dir / 'undesa_pd_2022_hh-size-composition.xlsx'
try:
    household = pd.read_excel(household_file, sheet_name=0)
    print(f"✓ Loaded household data: {household.shape}")
    household_output = output_dir / 'household_size.csv'
    household.to_csv(household_output, index=False)
    print(f"✓ Saved: {household_output}")
except Exception as e:
    print(f"⚠ Error loading household data: {e}")

# ============================================================================
# 5. LOAD WEF GLOBAL COMPETITIVENESS INDEX
# ============================================================================
print("\n" + "=" * 80)
print("5. LOADING WEF GLOBAL COMPETITIVENESS INDEX")
print("=" * 80)

wef_file = pca_dir / 'WEF_GCI.csv'
try:
    wef = pd.read_csv(wef_file)
    print(f"✓ Loaded WEF data: {wef.shape}")
    wef_output = output_dir / 'wef_infrastructure.csv'
    wef.to_csv(wef_output, index=False)
    print(f"✓ Saved: {wef_output}")
except Exception as e:
    print(f"⚠ Error loading WEF data: {e}")

# ============================================================================
# 6. LOAD SUICIDE DATA
# ============================================================================
print("\n" + "=" * 80)
print("6. LOADING SUICIDE DATA (FOR DEPRESSION PROXY)")
print("=" * 80)

# WHO suicide data
suicide_who_file = raw_dir / 'suicide-rate-who-mdb.csv'
try:
    suicide_who = pd.read_csv(suicide_who_file)
    print(f"✓ Loaded WHO suicide data: {suicide_who.shape}")
    suicide_output = output_dir / 'suicide_rates_who.csv'
    suicide_who.to_csv(suicide_output, index=False)
    print(f"✓ Saved: {suicide_output}")
except Exception as e:
    print(f"⚠ Error loading WHO suicide data: {e}")

# GBD suicide data
gbd_dir = raw_dir / 'suicide GBD'
try:
    gbd_file = gbd_dir / 'IHME_GBD_2021_SUICIDE_1990_2021_TAB_2_ASMR_PERCENT_CHANGE_Y2025M02D12.CSV'
    if gbd_file.exists():
        suicide_gbd = pd.read_csv(gbd_file)
        print(f"✓ Loaded GBD suicide data: {suicide_gbd.shape}")
        gbd_output = output_dir / 'suicide_rates_gbd.csv'
        suicide_gbd.to_csv(gbd_output, index=False)
        print(f"✓ Saved: {gbd_output}")
except Exception as e:
    print(f"⚠ Error loading GBD suicide data: {e}")

# ============================================================================
# 7. LOAD EXISTING PROCESSED DATA
# ============================================================================
print("\n" + "=" * 80)
print("7. LOADING EXISTING PROCESSED DATA")
print("=" * 80)

processed_file = processed_dir / 'final_dataset_global.csv'
try:
    processed = pd.read_csv(processed_file)
    print(f"✓ Loaded processed data: {processed.shape}")
    print(f"  Columns: {list(processed.columns)}")
    processed_output = output_dir / 'existing_processed_data.csv'
    processed.to_csv(processed_output, index=False)
    print(f"✓ Saved: {processed_output}")
except Exception as e:
    print(f"⚠ Error loading processed data: {e}")

# ============================================================================
# 8. LOAD GDP DATA (MADDISON)
# ============================================================================
print("\n" + "=" * 80)
print("8. LOADING MADDISON GDP DATA")
print("=" * 80)

maddison_file = raw_dir / 'gdp-per-capita-maddison-project-database.csv'
try:
    maddison = pd.read_csv(maddison_file)
    print(f"✓ Loaded Maddison GDP data: {maddison.shape}")
    maddison_output = output_dir / 'gdp_maddison.csv'
    maddison.to_csv(maddison_output, index=False)
    print(f"✓ Saved: {maddison_output}")
except Exception as e:
    print(f"⚠ Error loading Maddison data: {e}")

# ============================================================================
# 9. LOAD POPULATION DATA
# ============================================================================
print("\n" + "=" * 80)
print("9. LOADING POPULATION DATA")
print("=" * 80)

pop_file = raw_dir / 'pop.csv'
try:
    population = pd.read_csv(pop_file)
    print(f"✓ Loaded population data: {population.shape}")
    pop_output = output_dir / 'population.csv'
    population.to_csv(pop_output, index=False)
    print(f"✓ Saved: {pop_output}")
except Exception as e:
    print(f"⚠ Error loading population data: {e}")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("DATA COLLECTION COMPLETE")
print("=" * 80)

collected_files = list(output_dir.glob('*.csv'))
print(f"\n✓ Total files collected: {len(collected_files)}")
print(f"✓ Output directory: {output_dir}")
print("\nCollected files:")
for i, f in enumerate(sorted(collected_files), 1):
    size = f.stat().st_size / 1024  # KB
    print(f"  {i:2d}. {f.name:40s} ({size:>8.1f} KB)")

print("\n" + "=" * 80)
print("NEXT STEP: Run the merge script to combine all data")
print("=" * 80)
