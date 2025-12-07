import pandas as pd
import os

WDI_PATH = 'data/raw/WDI/WDICSV.csv'
WVS_PATH = 'data/raw/WVS.csv'
WDI_SERIES_PATH = 'data/raw/WDI/WDISeries.csv'

def check_wdi():
    print("Checking WDI Indicators...")
    try:
        # Load just the Indicator Name and Code to search
        # WDICSV.csv usually has 'Indicator Name', 'Indicator Code'
        # But it's large, so let's read the Series file if available, or just scan the CSV
        series_path = WDI_SERIES_PATH
        if os.path.exists(series_path):
            df = pd.read_csv(series_path)
            print(f"Loaded {len(df)} series from {series_path}")
            
            keywords = ['transport', 'unemployment', 'debt', 'family', 'household', 'isolation', 'social']
            for kw in keywords:
                print(f"\n--- Searching for '{kw}' ---")
                matches = df[df['Indicator Name'].str.contains(kw, case=False, na=False)]
                for _, row in matches.head(10).iterrows():
                    print(f"{row['Series Code']}: {row['Indicator Name']}")
        else:
            print("WDISeries.csv not found, scanning WDICSV.csv...")
            # This might be slow
            pass
            
    except Exception as e:
        print(f"Error checking WDI: {e}")

def check_wvs():
    print("\nChecking WVS Data...")
    try:
        # Read just header
        df = pd.read_csv(WVS_PATH, nrows=5)
        print(f"WVS Columns: {len(df.columns)}")
        print("First few columns:", list(df.columns[:20]))
        
        # Check for specific variables
        target_vars = ['A001', 'D001', 'A165', 'X013', 'A124_06', 'A043']
        found = [c for c in target_vars if c in df.columns]
        print(f"Found target vars: {found}")
        
    except Exception as e:
        print(f"Error checking WVS: {e}")

if __name__ == "__main__":
    check_wdi()
    check_wvs()
