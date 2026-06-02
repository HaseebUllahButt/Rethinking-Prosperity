import pandas as pd

WDI_PATH = 'data/raw/WDI/WDICSV.csv'
VAR_UNEMP_BEN = 'SI.POV.GINI'

def check_var():
    print(f"Checking {VAR_UNEMP_BEN}...")
    try:
        chunks = []
        for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
            mask = chunk['Indicator Code'] == VAR_UNEMP_BEN
            filtered = chunk[mask]
            if not filtered.empty:
                chunks.append(filtered)
        
        if not chunks:
            print("No data found.")
            return

        df = pd.concat(chunks)
        print(f"Total Rows: {len(df)}")
        print(f"Unique Countries: {df['Country Code'].nunique()}")
        
        # Check recent years
        cols = [c for c in df.columns if c.isdigit() and int(c) >= 2010]
        df_recent = df[['Country Code'] + cols].dropna(thresh=2) # At least Country + 1 year
        print(f"Countries with data since 2010: {df_recent['Country Code'].nunique()}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_var()
