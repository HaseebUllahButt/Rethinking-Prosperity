import pandas as pd

WDI_PATH = 'data/raw/WDI/WDICSV.csv'
SUICIDE_PATH = 'data/raw/suicide-rate-who-mdb.csv'
VAR_UHC = 'VC.IHR.PSRC.P5' # Intentional Homicides

def check_uhc():
    print(f"Checking {VAR_UHC}...")
    try:
        chunks = []
        for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
            mask = chunk['Indicator Code'] == VAR_UHC
            filtered = chunk[mask]
            if not filtered.empty:
                chunks.append(filtered)
        
        if not chunks:
            print("No UHC data found.")
        else:
            df = pd.concat(chunks)
            print(f"UHC Total Rows: {len(df)}")
            # Check recent years
            cols = [c for c in df.columns if c.isdigit() and int(c) >= 2015]
            df_recent = df[['Country Code'] + cols].dropna(thresh=2)
            print(f"UHC Countries (2015+): {df_recent['Country Code'].nunique()}")
    except Exception as e:
        print(f"Error UHC: {e}")

def check_suicide():
    print("\nChecking Suicide Data...")
    try:
        df = pd.read_csv(SUICIDE_PATH)
        print("Columns:", df.columns)
        print(df.head())
        print(f"Total Rows: {len(df)}")
        print(f"Unique Countries: {df['Entity'].nunique()}") # Assuming 'Entity' is country
    except Exception as e:
        print(f"Error Suicide: {e}")

if __name__ == "__main__":
    check_uhc()
    check_suicide()
