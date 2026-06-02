"""
Stream WVS subset (or raw) and compute per-country means and counts for key variables
without loading the entire dataset into memory.

Outputs:
  WVS/outputs/wvs_country_summary_stream.csv

Usage:
  /home/haseeb/Downloads/WDI_CSV/.venv/bin/python wvs_country_summary_stream.py

This script reads `filtered_wvs_variables.csv` to find available variables to summarize,
then reads the (large) CSV in chunks, computing incremental sums and counts per country.
"""
import os
import pandas as pd
import numpy as np
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(BASE_DIR, '..', 'data', 'raw', 'WVS.csv')
SUBSET_PATH = os.path.join(BASE_DIR, '..', 'data', 'WVS.csv')  # fallback location; often raw is in data/raw
FILTERED_VARS_PATH = os.path.join(BASE_DIR, 'data', 'filtered_wvs_variables.csv')
OUTPUT_DIR = os.path.join(BASE_DIR, '..', 'WVS', 'outputs')
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'wvs_country_summary_stream.csv')
CHUNK_SIZE = 100000

# Key variables to summarize (common WVS codes). Add/remove as needed.
KEY_VARS = ['A165', 'A001', 'E117', 'E035', 'D060']
ESSENTIAL_COL = 'COUNTRY_ALPHA'


def resolve_input_path():
    # Prefer the extracted subset if present (smaller), otherwise raw
    subset_candidate = os.path.join(BASE_DIR, 'data', 'wvs_subset.csv')
    raw_candidate = os.path.join(BASE_DIR, '..', 'data', 'raw', 'WVS.csv')
    if os.path.exists(subset_candidate):
        return subset_candidate
    if os.path.exists(raw_candidate):
        return raw_candidate
    # Last resort: look at known paths
    if os.path.exists(INPUT_PATH):
        return INPUT_PATH
    return None


def main():
    input_path = resolve_input_path()
    if input_path is None:
        print('ERROR: Could not find WVS CSV input file. Please place it in data/ or data/raw/.')
        return
    print(f"Reading from: {input_path}")

    if not os.path.exists(FILTERED_VARS_PATH):
        print(f"Warning: filtered vars file not found at {FILTERED_VARS_PATH}. Using default key list: {KEY_VARS}")
        var_codes = KEY_VARS
    else:
        df_vars = pd.read_csv(FILTERED_VARS_PATH)
        # Keep only key vars but ensure they exist in filtered list (helps label mapping later)
        var_codes = [v for v in KEY_VARS if v in df_vars['code'].values]
        if not var_codes:
            var_codes = KEY_VARS

    # We'll compute per-country sum and count for each var
    sums = defaultdict(lambda: defaultdict(float))
    counts = defaultdict(lambda: defaultdict(int))
    country_set = set()

    # Read header first to determine which columns exist
    try:
        header = pd.read_csv(input_path, nrows=0).columns.tolist()
    except Exception as e:
        print(f"Error reading header from {input_path}: {e}")
        return

    wanted_cols = [ESSENTIAL_COL] + [c for c in var_codes if c in header]
    if ESSENTIAL_COL not in header:
        print(f"ERROR: essential column {ESSENTIAL_COL} not found in input header.")
        return

    print(f"Summarizing columns: {wanted_cols}")

    for i, chunk in enumerate(pd.read_csv(input_path, usecols=wanted_cols, chunksize=CHUNK_SIZE)):
        # Normalize country column
        chunk = chunk.rename(columns={ESSENTIAL_COL: 'Country'})
        # Drop rows without country
        chunk = chunk[chunk['Country'].notna()]
        # Track seen countries
        country_set.update(chunk['Country'].unique())

        for var in wanted_cols:
            if var == ESSENTIAL_COL:
                continue
            # Convert to numeric, coerce errors to NaN
            ser = pd.to_numeric(chunk[var], errors='coerce')
            # Group by country
            grp = chunk[['Country']].copy()
            grp[var] = ser
            grouped = grp.groupby('Country')[var].agg(['sum', 'count'])
            for country, row in grouped.iterrows():
                sums[country][var] += row['sum']
                counts[country][var] += int(row['count'])

        print(f"Processed chunk {i+1}, countries so far: {len(country_set)}")

    # Build output DataFrame
    rows = []
    for country in sorted(country_set):
        row = {'Country': country}
        total_responses = 0
        for var in wanted_cols:
            if var == ESSENTIAL_COL:
                continue
            s = sums[country].get(var, 0.0)
            c = counts[country].get(var, 0)
            mean = s / c if c > 0 else np.nan
            row[f'{var}_mean'] = mean
            row[f'{var}_count'] = c
            total_responses = max(total_responses, c)
        row['Response_Count'] = total_responses
        rows.append(row)

    df_out = pd.DataFrame(rows)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df_out.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved summary to: {OUTPUT_FILE} (rows: {len(df_out)})")


if __name__ == '__main__':
    main()
