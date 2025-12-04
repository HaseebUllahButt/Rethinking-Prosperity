import csv

wdi_series_path = '/home/haseeb/Downloads/WDI_CSV/data/raw/WDI/WDISeries.csv'

keywords = {
    'Health': ['out-of-pocket', 'health expenditure', 'private health'],
    'Education': ['public expenditure on education', 'education expenditure', '% of GDP'],
    'Unemployment': ['unemployment', 'benefits', 'replacement rate', 'social protection'],
    'Household': ['household size', 'living alone', 'single person'],
    'Elderly': ['long-term care', 'beds', 'elderly'],
    'Mental': ['antidepressant', 'suicide', 'mental health']
}

found_codes = {k: [] for k in keywords}

try:
    with open(wdi_series_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row['Indicator Name'].lower()
            desc = row['Long definition'].lower()
            
            for category, keys in keywords.items():
                for key in keys:
                    if key in name or key in desc:
                        found_codes[category].append((row['Series Code'], row['Indicator Name']))
                        break

    for cat, items in found_codes.items():
        print(f"--- {cat} ---")
        for code, name in items[:10]: # Limit to 10 per category
            print(f"{code}: {name}")
        print()

except Exception as e:
    print(f"Error: {e}")
