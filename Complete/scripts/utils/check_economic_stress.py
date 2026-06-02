import pandas as pd

WDI_PATH = 'data/raw/WDI/WDICSV.csv'

# Potential indicators for economic stress/high cost
stress_indicators = {
    'DT.DOD.DECT.GN.ZS': 'External debt stocks (% of GNI)',
    'FS.AST. PRVT.GD.ZS': 'Domestic credit to private sector (% of GDP)',
    'GC.DOD.TOTL.GD.ZS': 'Central government debt (% of GDP)',
    'SH.XPD.OOPC.CH.ZS': 'Out-of-pocket health expenditure (% of current health)',
    'SH.XPD.CHEX.PC.CD': 'Current health expenditure per capita (USD)',
    'NY.ADJ.SVNX.GN.ZS': 'Adjusted net savings excluding particulate emission damage (% of GNI)',
    'NY.GNS.ICTR.ZS': 'Gross savings (% of GNI)',
    'NE.CON.PRVT.ZS': 'Households and NPISHs final consumption expenditure (% of GDP)',
    'NE.CON.GOVT.ZS': 'General government final consumption expenditure (% of GDP)'
}

print("Checking economic stress indicators in WDI...")
print("=" * 80)

for code, name in stress_indicators.items():
    try:
        chunks = []
        for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
            mask = chunk['Indicator Code'] == code
            filtered = chunk[mask]
            if not filtered.empty:
                chunks.append(filtered)
        
        if not chunks:
            print(f"{code:<25} NOT FOUND")
        else:
            df = pd.concat(chunks)
            year_cols = [c for c in df.columns if c.isdigit() and 2015 <= int(c) <= 2022]
            if year_cols:
                recent = max(year_cols)
                valid = df[recent].notna().sum()
                print(f"{code:<25} {valid:>4} countries ({recent})")
    except Exception as e:
        print(f"{code:<25} Error")

# Check specific indicator: Domestic credit to private sector
print("\n" + "=" * 80)
print("Domestic credit to private sector (% of GDP) - Sample values:")
print("=" * 80)

code = 'FS.AST.RVT.GD.ZS'
chunks = []
for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
    mask = chunk['Indicator Code'] == code
    filtered = chunk[mask]
    if not filtered.empty:
        chunks.append(filtered)

if chunks:
    df = pd.concat(chunks)
    year_cols = [c for c in df.columns if c.isdigit() and 2015 <= int(c) <= 2022]
    latest = max(year_cols)
    
    key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'IND', 'PAK', 'CHN']
    sample = df[df['Country Code'].isin(key)][['Country Code', latest]]
    print(f"Year: {latest}")
    print(sample.sort_values(latest, ascending=False).to_string(index=False))

# Check OOP health
print("\n" + "=" * 80)
print("Out-of-pocket health expenditure (% of current health) - Sample values:")
print("=" * 80)

code = 'SH.XPD.OOPC.CH.ZS'
chunks = []
for chunk in pd.read_csv(WDI_PATH, chunksize=50000):
    mask = chunk['Indicator Code'] == code
    filtered = chunk[mask]
    if not filtered.empty:
        chunks.append(filtered)

if chunks:
    df = pd.concat(chunks)
    year_cols = [c for c in df.columns if c.isdigit() and 2015 <= int(c) <= 2022]
    latest = max(year_cols)
    
    key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'IND', 'PAK', 'CHN', 'ITA', 'ESP']
    sample = df[df['Country Code'].isin(key)][['Country Code', latest]]
    print(f"Year: {latest}")
    print(sample.sort_values(latest, ascending=False).to_string(index=False))
