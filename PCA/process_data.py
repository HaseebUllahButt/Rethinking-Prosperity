import pandas as pd
import numpy as np
import os
import pycountry

# --- Configuration ---
WDI_PATH = 'data/raw/WDI/WDICSV.csv'
WVS_PATH = 'data/raw/WVS.csv'
HH_PATH = 'data/raw/undesa_pd_2022_hh-size-composition.xlsx'
SUICIDE_PATH = 'data/raw/suicide-rate-who-mdb.csv'
OUTPUT_PATH = 'PCA/output/merged_data.csv'

# Indicators
# Institutional
VAR_HEALTH_OOP = 'SH.XPD.OOPC.CH.ZS' # Out-of-pocket exp (% of current health exp) -> High = Low Support
VAR_EDU_PUB = 'SE.XPD.TOTL.GD.ZS'    # Gov exp on education (% of GDP) -> High = High Support
VAR_UNEMP = 'SL.UEM.TOTL.ZS'         # Unemployment (% of labor force) -> High = Low Support (or High Stress)
VAR_GINI = 'SI.POV.GINI'             # Gini Index -> High = Low Support
VAR_BEDS = 'SH.MED.BEDS.ZS'          # Hospital beds (per 1,000) -> High = High Support
VAR_HOMICIDE = 'VC.IHR.PSRC.P5'      # Intentional Homicides (per 100,000) -> High = Low Support
VAR_CORRUPTION = 'CC.EST'            # Control of Corruption (-2.5 to 2.5, higher = less corruption = better)
VAR_POVERTY = 'SI.POV.DDAY'          # Poverty headcount ratio at $2.15 a day -> High = Low Support
VAR_INFANT_MORT = 'SP.DYN.IMRT.IN'   # Infant mortality rate (per 1,000 live births) -> High = Low Support

# WDI Mapping
WDI_VARS = {
    VAR_HEALTH_OOP: 'Health_OOP_Perc',
    VAR_EDU_PUB: 'Edu_Pub_Exp_GDP',
    VAR_UNEMP: 'Unemployment_Rate',
    VAR_GINI: 'Gini_Index',
    VAR_BEDS: 'Hospital_Beds_Per_1000',
    VAR_HOMICIDE: 'Homicide_Rate',
    VAR_CORRUPTION: 'Corruption_Control',
    VAR_POVERTY: 'Poverty_Rate',
    VAR_INFANT_MORT: 'Infant_Mortality_Rate'
}

# WVS Mapping
WVS_COLS = ['COUNTRY_ALPHA', 'A001', 'D001']

def get_iso3_from_numeric(numeric_code):
    try:
        code_str = str(int(numeric_code)).zfill(3)
        country = pycountry.countries.get(numeric=code_str)
        if country:
            return country.alpha_3
    except:
        pass
    return None

def load_wdi():
    print("Loading WDI Data...")
    try:
        chunks = []
        for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
            mask = chunk['Indicator Code'].isin(WDI_VARS.keys())
        df = pd.read_csv(WDI_PATH, low_memory=False)
        df = df[df['Indicator Code'].isin(WDI_VARS.keys())]
        
        # Keep only recent years to capture Brexit/COVID era (2020-2023)
        year_cols = [str(y) for y in range(2020, 2024)]
        
        # Identify all year columns present in the DataFrame
        all_year_cols = [col for col in df.columns if col.isdigit()]
        
        # Filter to only include the desired year columns
        cols_to_melt = ['Country Code', 'Indicator Code'] + [y for y in year_cols if y in all_year_cols]
        df = df[cols_to_melt]

        # Melt
        df_long = df.melt(id_vars=['Country Code', 'Indicator Code'], var_name='Year', value_name='Value')
        
        # Filter to 2020-2023 only
        df_long = df_long[df_long['Year'].isin(year_cols)]
        
        # Apply exponential recency weighting (emphasize recent crisis)
        # 2023: 4x, 2022: 2x, 2021: 1x, 2020: 1x
        year_weights = {'2023': 4, '2022': 2, '2021': 1, '2020': 1}
        df_long['Weight'] = df_long['Year'].map(year_weights)
        
        # Group by Country and Indicator, take WEIGHTED Mean
        def weighted_mean(group):
            return np.average(group['Value'].dropna(), weights=group.loc[group['Value'].notna(), 'Weight'])
        
        df_grouped = df_long.groupby(['Country Code', 'Indicator Code']).apply(
            lambda g: weighted_mean(g) if len(g['Value'].dropna()) > 0 else np.nan
        ).reset_index(name='Value')
        
        # Pivot
        df_pivot = df_grouped.pivot(index='Country Code', columns='Indicator Code', values='Value').reset_index()
        df_pivot.rename(columns=WDI_VARS, inplace=True)
        df_pivot.rename(columns={'Country Code': 'ISO3'}, inplace=True)
        
        print(f"WDI Data: {len(df_pivot)} countries")
        return df_pivot
        
    except Exception as e:
        print(f"Error loading WDI: {e}")
        return pd.DataFrame()

def load_wvs():
    print("Loading WVS Data...")
    try:
        df = pd.read_csv(WVS_PATH, usecols=lambda c: c in WVS_COLS, low_memory=False)
        df = df.dropna(subset=['COUNTRY_ALPHA'])
        
        # Convert to numeric
        for col in ['A001', 'D001']:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
        # Filter invalid values for A001 (Family Importance)
        # 1-4 are valid. Negative are missing.
        df = df[df['A001'] > 0]
        
        # For D001 (Trust Family), keep even if missing (NaN or <0)
        df.loc[df['D001'] <= 0, 'D001'] = np.nan
        
        # Group by Country
        df_grouped = df.groupby('COUNTRY_ALPHA')[['A001', 'D001']].mean().reset_index()
        df_grouped.rename(columns={'COUNTRY_ALPHA': 'ISO3', 'A001': 'Family_Importance_Raw', 'D001': 'Family_Trust_Raw'}, inplace=True)
        
        print(f"WVS Data: {len(df_grouped)} countries")
        return df_grouped
        
    except Exception as e:
        print(f"Error loading WVS: {e}")
        return pd.DataFrame()

def load_hh():
    print("Loading Household Data...")
    try:
        # Read with header=4
        df = pd.read_excel(HH_PATH, sheet_name='HH size and composition 2022', header=4)
        
        target_cols = ['ISO Code', 'Average household size (number of members)', '1 member']
        
        missing = [c for c in target_cols if c not in df.columns]
        if missing:
            print(f"HH Data missing columns: {missing}")
            return pd.DataFrame()
            
        df_sel = df[target_cols].copy()
        df_sel.columns = ['ISO_Numeric', 'Avg_HH_Size', 'One_Person_HH_Perc']
        
        df_sel = df_sel.dropna(subset=['ISO_Numeric'])
        
        # Convert numeric
        df_sel['ISO_Numeric'] = pd.to_numeric(df_sel['ISO_Numeric'], errors='coerce')
        df_sel = df_sel.dropna(subset=['ISO_Numeric'])
        
        # Convert to ISO3 Alpha
        print("Converting HH ISO codes...")
        df_sel['ISO3'] = df_sel['ISO_Numeric'].apply(get_iso3_from_numeric)
        
        # Drop unmapped
        df_sel = df_sel.dropna(subset=['ISO3'])
        
        # Convert values
        for col in ['Avg_HH_Size', 'One_Person_HH_Perc']:
            df_sel[col] = pd.to_numeric(df_sel[col], errors='coerce')
        
        # Group by ISO3
        df_grouped = df_sel.groupby('ISO3')[['Avg_HH_Size', 'One_Person_HH_Perc']].mean().reset_index()
        
        print(f"HH Data: {len(df_grouped)} countries")
        return df_grouped
        
    except Exception as e:
        print(f"Error loading HH: {e}")
        return pd.DataFrame()

def load_suicide():
    print("Loading Suicide Data...")
    try:
        df = pd.read_csv(SUICIDE_PATH)
        # Columns: Entity, Code, Year, Rate
        # Rename columns for easier access
        df.columns = ['Entity', 'Code', 'Year', 'Suicide_Rate']
        
        # Filter recent years only (2020+)
        df = df[df['Year'] >= 2020]
        
        # Apply exponential recency weighting
        year_weights = {2023: 4, 2022: 2, 2021: 1, 2020: 1}
        df['Weight'] = df['Year'].map(year_weights).fillna(1)
        
        # Group by Code (ISO3) and take weighted mean
        def weighted_mean(group):
            return np.average(group['Suicide_Rate'].dropna(), weights=group.loc[group['Suicide_Rate'].notna(), 'Weight'])
        
        df_grouped = df.groupby('Code').apply(
            lambda g: weighted_mean(g) if len(g['Suicide_Rate'].dropna()) > 0 else np.nan
        ).reset_index(name='Suicide_Rate')
        df_grouped.rename(columns={'Code': 'ISO3'}, inplace=True)
        
        print(f"Suicide Data: {len(df_grouped)} countries")
        return df_grouped
    except Exception as e:
        print(f"Error loading Suicide: {e}")
        return pd.DataFrame()

def load_additional():
    """Load housing affordability, household debt, and wealth inequality"""
    print("Loading Additional Indicators...")
    try:
        df = pd.read_csv('PCA/output/additional_indicators.csv')
        
        # Load Child Poverty
        try:
            df_cp = pd.read_csv('PCA/output/child_poverty.csv')
            df = df.merge(df_cp, on='ISO3', how='outer')
        except Exception as e:
            print(f"Note: Could not load child_poverty.csv: {e}")

        # Keep all available columns
        available_cols = ['ISO3']
        for col in ['House_Price_to_Income', 'Household_Debt_to_Income', 'Wealth_Top10_Share', 'Child_Poverty_Rate']:
            if col in df.columns:
                available_cols.append(col)
        df = df[available_cols].dropna(subset=['ISO3'])
        print(f"Additional Data: {len(df)} countries with {len(available_cols)-1} indicators")
        return df
    except Exception as e:
        print(f"Error loading additional: {e}")
        return pd.DataFrame()

def process():
    df_wdi = load_wdi()
    df_wvs = load_wvs()
    df_hh = load_hh()
    df_suicide = load_suicide()
    df_add = load_additional()
    
    print("Merging Data...")
    df_merged = pd.merge(df_wdi, df_wvs, on='ISO3', how='outer')
    df_merged = pd.merge(df_merged, df_hh, on='ISO3', how='outer')
    df_merged = pd.merge(df_merged, df_suicide, on='ISO3', how='outer')
    df_merged = pd.merge(df_merged, df_add, on='ISO3', how='outer')
    
    print(f"Merged Shape: {df_merged.shape}")
    
    df_merged = df_merged.dropna(subset=['ISO3'])
    
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df_merged.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    process()
