import pandas as pd

WDI_PATH = 'data/raw/WDI/WDICSV.csv'

# World Bank Governance Indicators related to corruption:
# CC.EST - Control of Corruption (estimate, -2.5 to 2.5, higher = less corruption)
# CC.PER.RNK - Control of Corruption (percentile rank, 0-100, higher = less corruption)

corruption_vars = [
    'CC.EST',           # Control of Corruption: Estimate
    'CC.PER.RNK',       # Control of Corruption: Percentile Rank
    'CC.NO.SRC',        # Control of Corruption: Number of Sources
    'IQ.CPA.TRAN.XQ'    # CPIA transparency, accountability index (1=low to 6=high)
]

print("Checking corruption-related indicators in WDI...")
print("=" * 70)

for var in corruption_vars:
    try:
        chunks = []
        for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
            mask = chunk['Indicator Code'] == var
            filtered = chunk[mask]
            if not filtered.empty:
                chunks.append(filtered)
        
        if not chunks:
            print(f"{var:<20} NOT FOUND")
        else:
            df = pd.concat(chunks)
            # Check recent year
            cols = [c for c in df.columns if c.isdigit() and int(c) >= 2015]
            if cols:
                recent_col = max(cols)
                valid_count = df[recent_col].notna().sum()
                print(f"{var:<20} Found! Recent year: {recent_col}, Valid: {valid_count}")
            else:
                print(f"{var:<20} Found but no recent data")
    except Exception as e:
        print(f"{var:<20} Error: {e}")

# Check specific countries
print("\nSample values for key countries (latest available):")
print("=" * 70)

var = 'CC.EST'  # Control of Corruption
chunks = []
for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
    mask = chunk['Indicator Code'] == var
    filtered = chunk[mask]
    if not filtered.empty:
        chunks.append(filtered)

if chunks:
    df = pd.concat(chunks)
    year_cols = [c for c in df.columns if c.isdigit()]
    latest_year = max(year_cols)
    
    key_countries = ['USA', 'GBR', 'DEU', 'IND', 'PAK', 'CHN', 'NGA', 'SWE']
    sample = df[df['Country Code'].isin(key_countries)][['Country Code', latest_year]]
    print(f"Control of Corruption ({latest_year}):")
    print(sample.to_string(index=False))
