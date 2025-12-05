import pandas as pd
import os

data_dir = 'collected_data'
files = [
    'household_size.csv',
    'fertility_rates.csv',
    'marriage_divorce_rates.csv',
    'cohabitation_rates.csv',
    'living_arrangements_children.csv'
]

print("Inspecting data files in", data_dir)

for f in files:
    path = os.path.join(data_dir, f)
    if os.path.exists(path):
        print(f"\n--- {f} ---")
        try:
            # Try reading with default settings
            df = pd.read_csv(path)
            print("Columns (default):", df.columns.tolist())
            print("First 3 rows:")
            print(df.head(3))
            
            # Check if it looks like the header is further down
            if len(df) > 0:
                print("\nChecking for potential headers in first 10 rows:")
                for i, row in df.head(10).iterrows():
                    print(f"Row {i}: {row.values[:5]}")
        except Exception as e:
            print(f"Error reading {f}: {e}")
    else:
        print(f"\n--- {f} NOT FOUND ---")
