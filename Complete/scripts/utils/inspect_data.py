import csv
import sys

files = {
    'OECD': '../data/raw/OECD-WellBeing.csv',
    'Suicide': '../data/raw/suicide-rate-who-mdb.csv',
    'WVS': '../data/raw/WVS.csv'
}

print("--- OECD Well-Being Measures ---")
try:
    with open(files['OECD'], 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        headers = next(reader)
        # Find 'Measure' column index
        try:
            measure_idx = headers.index('Measure')
            measures = set()
            for i, row in enumerate(reader):
                if len(row) > measure_idx:
                    measures.add(row[measure_idx])
                if i > 100000: # Limit to avoid reading whole huge file if sorted
                    pass 
            print(sorted(list(measures)))
        except ValueError:
            print("'Measure' column not found in OECD headers:", headers)
except Exception as e:
    print(f"Error reading OECD: {e}")

print("\n--- Suicide Data Columns ---")
try:
    with open(files['Suicide'], 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        headers = next(reader)
        print(headers)
except Exception as e:
    print(f"Error reading Suicide: {e}")

print("\n--- WVS Data Columns ---")
try:
    with open(files['WVS'], 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        headers = next(reader)
        print(headers)
except Exception as e:
    print(f"Error reading WVS: {e}")
