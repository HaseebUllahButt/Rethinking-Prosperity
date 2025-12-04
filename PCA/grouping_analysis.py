import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

print("Starting analysis...")

# 1. Load Data
# Load WVS Data
wvs_path = '../data/processed/wvs_country_year.csv'
try:
    wvs = pd.read_csv(wvs_path)
except FileNotFoundError:
    # Fallback if running from a different directory
    wvs = pd.read_csv('data/processed/wvs_country_year.csv')

print(f"WVS Data Loaded: {wvs.shape}")

# Load WDI Data
wdi_path = '../data/raw/WDI/WDICSV.csv'
try:
    wdi = pd.read_csv(wdi_path)
except FileNotFoundError:
    # Fallback
    wdi = pd.read_csv('data/raw/WDI/WDICSV.csv')

print(f"WDI Data Loaded: {wdi.shape}")

# 2. Process WDI Data (Institutional Support)
inst_indicators = [
    'SH.UHC.SRVS.CV.XD', # UHC service coverage index (Legitimacy)
    'SI.POV.GINI',        # Gini index (Legitimacy - Equity)
    'SL.UEM.TOTL.NE.ZS',  # Unemployment rate (Performance/Stress)
    'FS.AST.PRVT.GD.ZS'   # Domestic credit to private sector % GDP (Performance/Stress)
]

# Check if ISL is in WDI and WVS
print(f"ISL in WDI: {'ISL' in wdi['Country Code'].values}")
print(f"ISL in WVS: {'ISL' in wvs['country'].values}")

# Filter WDI for indicators
wdi_filtered = wdi[wdi['Indicator Code'].isin(inst_indicators)].copy()

# Identify year columns (columns that are numeric)
year_cols = [col for col in wdi.columns if col.isdigit()]
id_vars = ['Country Code', 'Indicator Code']

# Melt to long format
wdi_long = wdi_filtered.melt(id_vars=id_vars, value_vars=year_cols, var_name='Year', value_name='Value')

# Convert Year to numeric
wdi_long['Year'] = pd.to_numeric(wdi_long['Year'])

# Filter for recent years
wdi_recent = wdi_long[wdi_long['Year'] >= 2010].copy()

# Pivot to have indicators as columns
wdi_pivot = wdi_recent.pivot_table(index=['Country Code', 'Year'], 
                                     columns='Indicator Code', 
                                     values='Value').reset_index()

# ----------------------------------------------------
# ADJUSTMENT 1: Linear Weighting
# Give more weight to recent years, but not exponentially
# ----------------------------------------------------
wdi_pivot['weight'] = wdi_pivot['Year'] - 2009  # 2010=1, 2020=11

def weighted_mean(df, col, weight_col='weight'):
    d = df[col]
    w = df[weight_col]
    mask = ~d.isna()
    if mask.sum() == 0:
        return np.nan
    return np.average(d[mask], weights=w[mask])

# Aggregate by Country using weighted mean
wdi_agg = wdi_pivot.groupby('Country Code').apply(
    lambda x: pd.Series({
        col: weighted_mean(x, col) for col in inst_indicators
    })
).reset_index()

# Rename columns
wdi_agg.rename(columns={
    'SH.UHC.SRVS.CV.XD': 'uhc_coverage',
    'SI.POV.GINI': 'gini_index',
    'SL.UEM.TOTL.NE.ZS': 'unemployment_rate',
    'FS.AST.PRVT.GD.ZS': 'private_credit_gdp'
}, inplace=True)

print(f"WDI Aggregated (Unweighted Mean 2010+): {wdi_agg.shape}")

# 3. Process WVS Data (Societal Support)
soc_cols = ['country', 'year', 'family_importance', 'religion_importance', 'child_needs_both_parents', 'social_trust']
# Check if columns exist
available_soc_cols = [c for c in soc_cols if c in wvs.columns]
wvs_subset = wvs[available_soc_cols].copy()

# Filter for recent years (relaxed to include more Nordic countries)
wvs_recent = wvs_subset[wvs_subset['year'] >= 2000].copy()

# Aggregate by Country
wvs_agg = wvs_recent.groupby('country')[available_soc_cols[2:]].mean().reset_index()

print(f"WVS Aggregated: {wvs_agg.shape}")

# 4. Merge and Create Scores
merged = pd.merge(wdi_agg, wvs_agg, left_on='Country Code', right_on='country', how='inner')
print(f"Merged Data: {merged.shape}")

# Normalize
scaler = StandardScaler()
cols_to_scale = ['uhc_coverage', 'gini_index', 'unemployment_rate', 'private_credit_gdp', 'family_importance', 'religion_importance', 'social_trust']
# Check availability and drop rows with any missing data for scaling
merged.dropna(subset=cols_to_scale, inplace=True)
cols_to_scale = [c for c in cols_to_scale if c in merged.columns]

merged_scaled = merged.copy()
merged_scaled[cols_to_scale] = scaler.fit_transform(merged[cols_to_scale])

# Create Composite Scores
# Institutional Buffer
# Goal: High Score = High Protection (High UHC, Low Gini, Low Unemployment, Low Debt)

# ----------------------------------------------------
# ADJUSTMENT 2: Stronger Gini & Debt Penalty
# Weights
w_uhc = 1.0
w_gini = 2.5   # High penalty for inequality (US/UK/AUS)
w_unemp = 1.0  # Lower than Gini
w_debt = 1.5   # Penalty for private debt (US/CAN/AUS)
# ----------------------------------------------------

# Calculate weighted sum
# Note: variables are already Z-scaled in merged_scaled
if 'private_credit_gdp' in merged_scaled.columns:
    merged['inst_score'] = (
        w_uhc * merged_scaled['uhc_coverage'] 
        - w_gini * merged_scaled['gini_index'] 
        - w_unemp * merged_scaled['unemployment_rate'] 
        - w_debt * merged_scaled['private_credit_gdp']
    ) / (w_uhc + w_gini + w_unemp + w_debt)
else:
    merged['inst_score'] = (
        w_uhc * merged_scaled['uhc_coverage'] 
        - w_gini * merged_scaled['gini_index'] 
        - w_unemp * merged_scaled['unemployment_rate']
    ) / (w_uhc + w_gini + w_unemp)

# Societal Buffer
# Goal: High Score = High Cohesion (High Family, High Religion, High Trust)
soc_vars = ['family_importance', 'religion_importance', 'social_trust']
# Filter for available
soc_vars = [c for c in soc_vars if c in merged_scaled.columns]

merged['soc_score'] = merged_scaled[soc_vars].mean(axis=1)

# 5. Grouping
def get_group(row):
    inst = row['inst_score']
    soc = row['soc_score']
    
    # Thresholds (Raised to restrict "Ideal" group)
    inst_thresh = 0.2
    soc_thresh = 0.2
    
    if inst > inst_thresh and soc > soc_thresh:
        return 'Ideal (High Inst, High Soc)'
    elif inst > inst_thresh and soc <= soc_thresh:
        return 'Nordic/German (High Inst, Low Soc)'
    elif inst <= inst_thresh and soc > soc_thresh:
        return 'Developing (Low Inst, High Soc)'
    else:
        return 'Anglo/Low (Low Inst, Low Soc)'

merged['group'] = merged.apply(get_group, axis=1)

# Save results
merged.to_csv('country_groups.csv', index=False)

# Create comprehensive export with country names
# Load country names from WDI
country_names = wdi[['Country Code', 'Country Name']].drop_duplicates()

# Merge with results
final_export = merged.merge(country_names, on='Country Code', how='left')

# Reorder columns for better readability
export_cols = ['Country Code', 'Country Name', 'group', 'inst_score', 'soc_score', 
               'uhc_coverage', 'gini_index', 'unemployment_rate', 'private_credit_gdp',
               'family_importance', 'religion_importance', 'social_trust']
final_export = final_export[export_cols]

# Sort by group and then by institutional score
final_export = final_export.sort_values(['group', 'inst_score'], ascending=[True, False])

# Save comprehensive CSV
final_export.to_csv('country_groups_final_adjusted.csv', index=False)
print(f"\nExported {len(final_export)} countries to country_groups_final_adjusted.csv")

# Visualization
plt.figure(figsize=(14, 11))
ax = sns.scatterplot(data=merged, x='soc_score', y='inst_score', hue='group', style='group', s=100)

plt.axhline(0, color='gray', linestyle='--', alpha=0.5)
plt.axvline(0, color='gray', linestyle='--', alpha=0.5)

# Add labels for ALL countries
for i, row in merged.iterrows():
    plt.text(row['soc_score']+0.05, row['inst_score']+0.02, row['Country Code'], 
             fontsize=7, alpha=0.7)

plt.title('Institutional vs. Societal Support (Adjusted Weights)')
plt.xlabel('Societal Support (Family/Religion/Trust)')
plt.ylabel('Institutional Support (Stronger Gini Penalty & Unweighted Data)')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('grouping_plot_adjusted.png')
print("Plot saved to grouping_plot_adjusted.png")

# Print Scores for Key Countries
print("\n=== Scores for Key Countries (Adjusted) ===")
key_countries_list = ['ISR', 'DEU', 'PAK', 'IND', 'USA', 'GBR', 'SWE', 'NOR', 'NGA', 'CHN', 'AUS', 'CAN']
print(merged[merged['Country Code'].isin(key_countries_list)][['Country Code', 'inst_score', 'soc_score', 'group']])

# Print summary by group
print("\n=== Summary by Group (Adjusted) ===")
for group in sorted(merged['group'].unique()):
    countries = merged[merged['group'] == group]['Country Code'].tolist()
    print(f"\n{group} ({len(countries)} countries):")
    print(", ".join(countries))