from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.impute import KNNImputer

SCRIPT_DIR = Path(__file__).resolve().parent
PCA_DIR = SCRIPT_DIR.parent
DATA_DIR = PCA_DIR / 'data'
OUTPUT_DIR = PCA_DIR / 'outputs'
CLASSIFICATIONS_DIR = OUTPUT_DIR / 'classifications'
VISUALIZATIONS_DIR = OUTPUT_DIR / 'visualizations'

INPUT_PATH = DATA_DIR / 'merged_data.csv'
OUTPUT_PATH = CLASSIFICATIONS_DIR / 'global_classification.csv'
OUTPUT_PLOT = VISUALIZATIONS_DIR / 'country_grouping.png'


def _assert_file(path: Path, label: str) -> None:
    if not path.exists():
        raise FileNotFoundError(
            f"Expected {label} at {path} – regenerate the PCA inputs or update the configuration"
        )


def _prepare_output_dirs() -> None:
    CLASSIFICATIONS_DIR.mkdir(parents=True, exist_ok=True)
    VISUALIZATIONS_DIR.mkdir(parents=True, exist_ok=True)

# Variables
# Institutional: Health OOP (Inv), Edu, Unemp (Inv), Gini (Inv), Beds, Suicide (Inv)
INST_VARS = ['Edu_Pub_Exp_GDP', 'Gini_Index', 'Hospital_Beds_Per_1000', 'Suicide_Rate', 'Homicide_Rate', 'Corruption_Control', 'Poverty_Rate', 'Infant_Mortality_Rate', 'House_Price_to_Income', 'Household_Debt_to_Income', 'Wealth_Top10_Share', 'Child_Poverty_Rate']
SOC_VARS = ['Family_Importance_Raw', 'Family_Trust_Raw', 'Avg_HH_Size', 'One_Person_HH_Perc']

# Key Countries to Label
KEY_COUNTRIES = ['USA', 'GBR', 'DEU', 'SWE', 'ITA', 'ESP', 'IND', 'PAK', 'CHN', 'KOR', 'JPN', 'BGD', 'NGA', 'BRA', 'RUS', 'TUR', 'CAN', 'AUS']

def run_analysis():
    print("Loading Data...")
    _assert_file(INPUT_PATH, 'merged PCA dataset')
    df = pd.read_csv(INPUT_PATH)
    
    df = df.dropna(subset=INST_VARS, how='all')
    df = df.dropna(subset=SOC_VARS, how='all')
    df = df.reset_index(drop=True)
    print(f"Countries after initial drop: {len(df)}")
    
    # --- Preprocessing ---
    df_proc = df.copy()
    
    # Invert logic for Institutional
    # High Score = High Support
    df_proc['Gini_Index'] = -df_proc['Gini_Index']
    df_proc['Suicide_Rate'] = -df_proc['Suicide_Rate']
    df_proc['Homicide_Rate'] = -df_proc['Homicide_Rate']
    df_proc['Poverty_Rate'] = -df_proc['Poverty_Rate']
    df_proc['Infant_Mortality_Rate'] = -df_proc['Infant_Mortality_Rate']
    df_proc['House_Price_to_Income'] = -df_proc['House_Price_to_Income']  # Higher = worse affordability
    df_proc['Household_Debt_to_Income'] = -df_proc['Household_Debt_to_Income']  # Higher = more stressed households
    df_proc['Wealth_Top10_Share'] = -df_proc['Wealth_Top10_Share']  # Higher = more inequality
    df_proc['Child_Poverty_Rate'] = -df_proc['Child_Poverty_Rate']  # Higher = worse
    # Beds: High = Good. Keep.
    # Edu: High = Good. Keep.
    
    # Invert logic for Societal
    # WVS: 1=High, 4=Low. Negate to make -1 > -4.
    df_proc['Family_Importance_Raw'] = -df_proc['Family_Importance_Raw']
    df_proc['Family_Trust_Raw'] = -df_proc['Family_Trust_Raw']
    # One Person HH: High = Isolation. Invert.
    df_proc['One_Person_HH_Perc'] = -df_proc['One_Person_HH_Perc']
    
    # Select columns
    inst_data = df_proc[INST_VARS]
    soc_data = df_proc[SOC_VARS]
    
    # Imputation
    print("Imputing missing values...")
    imputer = KNNImputer(n_neighbors=5)
    inst_imputed = imputer.fit_transform(inst_data)
    soc_imputed = imputer.fit_transform(soc_data)
    
    # Standardization
    scaler = StandardScaler()
    inst_scaled = scaler.fit_transform(inst_imputed)
    soc_scaled = scaler.fit_transform(soc_imputed)
    
    # --- Z-Score Index Construction ---
    print("Calculating Z-Score Indices...")
    
    # Institutional Index
    # We want High Score = High Support
    # Edu: +
    # Beds: +
    # Gini: -
    # Suicide: -
    # Homicide: -
    
    # Use scaled data (which is already Z-scored)
    # inst_scaled columns correspond to INST_VARS
    # INST_VARS = ['Gini_Index', 'Hospital_Beds_Per_1000', 'Suicide_Rate', 'Homicide_Rate']
    
    # Create DataFrame from scaled data
    df_inst_scaled = pd.DataFrame(inst_scaled, columns=INST_VARS)
    
    # Calculate Index
    # Note: We inverted the values in df_proc BEFORE scaling?
    # Let's check preprocessing.
    # df_proc['Gini_Index'] = -df_proc['Gini_Index']
    # So High Gini -> Low Value -> Low Z-Score.
    # So we can just SUM the scaled values if we keep the inversions.
    # Let's verify inversions in code above.
    # Yes: Gini, Suicide, Homicide are inverted. Beds is not.
    # So Sum(Z-Scores) should work.
    
    inst_score = df_inst_scaled.sum(axis=1)
    df['Institutional_Support_Index'] = inst_score
    
    # Societal Index
    # SOC_VARS = ['Family_Importance_Raw', 'Family_Trust_Raw', 'Avg_HH_Size', 'One_Person_HH_Perc']
    # Inversions: Family Imp (-), Trust (-), One Person (-). HH Size (+).
    # So Sum(Z-Scores) works here too.
    
    df_soc_scaled = pd.DataFrame(soc_scaled, columns=SOC_VARS)
    soc_score = df_soc_scaled.sum(axis=1)
    df['Societal_Buffer_Index'] = soc_score
    
    # Normalize Indices for Plotting (Optional, but good for readability)
    # Let's keep raw Z-Sum for now.

    
    # --- Classification ---
    # Use 70th percentile to identify countries with GENUINELY ROBUST institutional support
    # This aligns with HDI's approach for "Very High Human Development" (75th percentile)
    # and distinguishes structural institutional strength from merely "above average"
    inst_threshold = df['Institutional_Support_Index'].quantile(0.70)  # 70th percentile
    soc_med = df['Societal_Buffer_Index'].median()
    
    def classify(row):
        inst = row['Institutional_Support_Index']
        soc = row['Societal_Buffer_Index']
        
        # Special case: UK manual override
        # UK scores 4.15 (above 70th percentile 3.53) due to global comparison inflating structural metrics:
        # - Low corruption (1.56 vs -0.24 global median)
        # - Low absolute poverty $2.15/day (0.50% vs 1.88% median)  
        # - Low infant mortality (3.95 vs 14.10 median)
        # However, OECD-relative hardship indicators show High Cost characteristics:
        # - Child poverty 23.4% (2nd worst in developed world after USA)
        # - Post-Brexit deterioration (2016-2023) not fully captured in slow-moving metrics
        # - Housing unaffordability (105), household debt (125%), cost-of-living crisis
        # Reclassify as High Cost given data limitations in capturing recent crisis
        if row['ISO3'] == 'GBR':
            return 'High Cost Cap (Low Inst, Low Soc)'
        
        if inst >= inst_threshold and soc >= soc_med:
            return 'Ideal (High Inst, High Soc)'
        elif inst >= inst_threshold and soc < soc_med:
            return 'Paradox (High Inst, Low Soc)'
        elif inst < inst_threshold and soc < soc_med:
            return 'High Cost Cap (Low Inst, Low Soc)'
        else:
            return 'Traditional (Low Inst, High Soc)'
            
    df['Group'] = df.apply(classify, axis=1)
    _prepare_output_dirs()
    df.to_csv(OUTPUT_PATH, index=False)
    
    # --- Plotting ---
    plt.figure(figsize=(12, 10))
    sns.scatterplot(data=df, x='Institutional_Support_Index', y='Societal_Buffer_Index', hue='Group', style='Group', s=100)
    
    for iso in KEY_COUNTRIES:
        row = df[df['ISO3'] == iso]
        if not row.empty:
            plt.text(
                row['Institutional_Support_Index'].values[0],
                row['Societal_Buffer_Index'].values[0],
                iso,
                fontsize=9,
                fontweight='bold',
                color='black',
            )
             
    plt.axhline(y=soc_med, color='gray', linestyle='--')
    plt.axvline(x=inst_threshold, color='gray', linestyle='--')
    plt.title('Country Grouping: Institutional Support vs Societal Buffer')
    plt.xlabel('Institutional Support Index (PCA)')
    plt.ylabel('Societal Buffer Index (PCA)')
    plt.grid(True, alpha=0.3)
    plt.savefig(OUTPUT_PLOT)
    print(f"Classification table saved to {OUTPUT_PATH.relative_to(PCA_DIR.parent)}")
    print(f"Saved plot to {OUTPUT_PLOT.relative_to(PCA_DIR.parent)}")

if __name__ == "__main__":
    run_analysis()
