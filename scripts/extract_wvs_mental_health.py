#!/usr/bin/env python3
"""
Fast WVS Mental Health Extraction & Aggregation
Extracts depression, loneliness, life satisfaction from wvs_subset.csv
Aggregates by country and creates CSV for merging into global analysis
"""

import csv
import sys
from collections import defaultdict
from pathlib import Path

print("=" * 70)
print("WVS MENTAL HEALTH EXTRACTION - FAST MODE")
print("=" * 70)

# Paths
wvs_file = Path("data/processed/wvs_subset.csv")
output_file = Path("scripts/data/wvs_mental_health_country.csv")

if not wvs_file.exists():
    print(f"ERROR: {wvs_file} not found")
    sys.exit(1)

print(f"\n[1] Reading WVS header to identify mental health columns...")

# Read header
with open(wvs_file, 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.reader(f)
    header = next(reader)

# Find key columns
col_indices = {}
target_cols = ['COUNTRY_ALPHA', 'A006', 'A007', 'A008', 'A009', 'A010', 'A011', 'A012', 
               'A013', 'A014', 'A015', 'A169', 'A170']  # A006-A015 are typical emotion questions
year_col = 'S020'

for target in target_cols:
    try:
        col_indices[target] = header.index(target)
        print(f"  ✓ Found '{target}' at column {col_indices[target]}")
    except ValueError:
        print(f"  ✗ Column '{target}' not found")

year_idx = None
if year_col in header:
    year_idx = header.index(year_col)
    print(f"  ✓ Found survey year column '{year_col}' at index {year_idx}")
else:
    print(f"  ✗ Survey year column '{year_col}' not found")

# Check what we actually found
if 'COUNTRY_ALPHA' not in col_indices:
    print("ERROR: COUNTRY_ALPHA not found in header")
    sys.exit(1)

print(f"\n[2] Aggregating mental health data by country...")

# Data structure: country -> {metric -> [values]}
country_data = defaultdict(lambda: defaultdict(list))
year_data = defaultdict(lambda: defaultdict(list))

# Read data
row_count = 0
with open(wvs_file, 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    
    for row_idx, row in enumerate(reader):
        if row_idx % 50000 == 0:
            print(f"  Processing row {row_idx}...", end='\r')
        
        try:
            country = row[col_indices['COUNTRY_ALPHA']]
            if not country or country == '':
                continue

            year_value = None
            if year_idx is not None:
                try:
                    year_value = int(float(row[year_idx]))
                    if year_value <= 0:
                        year_value = None
                except (ValueError, IndexError):
                    year_value = None
            
            # Extract emotion scores (A006-A015 typically scale 1-4)
            for col in ['A006', 'A007', 'A008', 'A009', 'A010', 'A011', 'A012', 'A013', 'A014', 'A015']:
                if col in col_indices:
                    try:
                        val = float(row[col_indices[col]])
                        if -4 < val < 10:  # Valid range (exclude missing codes like -4, -5)
                            country_data[country]['emotions'].append(val)
                            if year_value is not None:
                                year_data[year_value]['emotions'].append(val)
                    except (ValueError, IndexError):
                        pass
            
            # Life satisfaction (A169 typically)
                if 'A169' in col_indices:
                    try:
                        val = float(row[col_indices['A169']])
                        if 0 <= val <= 10:
                            country_data[country]['life_satisfaction'].append(val)
                            if year_value is not None:
                                year_data[year_value]['life_satisfaction'].append(val)
                    except (ValueError, IndexError):
                        pass
            
            # Health subjective (A170 or similar)
                if 'A170' in col_indices:
                    try:
                        val = float(row[col_indices['A170']])
                        if 1 <= val <= 5:
                            country_data[country]['health_subjective'].append(val)
                            if year_value is not None:
                                year_data[year_value]['health_subjective'].append(val)
                    except (ValueError, IndexError):
                        pass
            
            row_count += 1
        except (IndexError, ValueError):
            pass

print(f"  ✓ Processed {row_count} rows")
print(f"  ✓ Found data for {len(country_data)} countries")

print(f"\n[3] Computing country-level aggregates...")

# Compute aggregates
country_aggregates = {}
for country, metrics in country_data.items():
    agg = {'ISO3': country}
    
    # Average emotional state (lower = worse, 1=very bad, 4=very good)
    if metrics['emotions']:
        avg_emotions = sum(metrics['emotions']) / len(metrics['emotions'])
        # Invert so lower = better mental health (1-avg) for correlation
        agg['Depression_Loneliness_Index'] = max(0, 5 - avg_emotions)  # Rough proxy
    
    # Life satisfaction (higher = better)
    if metrics['life_satisfaction']:
        agg['Life_Satisfaction'] = sum(metrics['life_satisfaction']) / len(metrics['life_satisfaction'])
    
    # Health perception (higher = better)
    if metrics['health_subjective']:
        agg['Health_Subjective'] = sum(metrics['health_subjective']) / len(metrics['health_subjective'])
    
    # Only keep countries with sufficient data
    if len(agg) > 1:
        country_aggregates[country] = agg

print(f"  ✓ Aggregated {len(country_aggregates)} countries with valid data")

# Yearly aggregates
trend_output = []
for year in sorted(year_data.keys()):
    metrics = year_data[year]
    if not metrics:
        continue
    row = {'Year': year}
    if metrics['emotions']:
        avg_emotions = sum(metrics['emotions']) / len(metrics['emotions'])
        row['Depression_Loneliness_Index'] = max(0, 5 - avg_emotions)
    if metrics['life_satisfaction']:
        row['Life_Satisfaction'] = sum(metrics['life_satisfaction']) / len(metrics['life_satisfaction'])
    if metrics['health_subjective']:
        row['Health_Subjective'] = sum(metrics['health_subjective']) / len(metrics['health_subjective'])
    row['Sample_Count'] = sum(len(metrics[key]) for key in ['emotions', 'life_satisfaction', 'health_subjective'])
    if len(row) > 1:
        trend_output.append(row)

trend_output_file = Path("scripts/data/wvs_mental_health_trends.csv")
print(f"  ✓ Aggregated {len(trend_output)} years of WVS data")

print(f"\n[4] Writing output CSV...")

# Write CSV
with open(output_file, 'w', newline='') as f:
    fieldnames = ['ISO3', 'Depression_Loneliness_Index', 'Life_Satisfaction', 'Health_Subjective']
    writer = csv.DictWriter(f, fieldnames=fieldnames, restval='')
    writer.writeheader()
    
    for country in sorted(country_aggregates.keys()):
        agg = country_aggregates[country]
        row = {'ISO3': country}
        for field in fieldnames[1:]:
            if field in agg:
                row[field] = round(agg[field], 4)
        writer.writerow(row)

print(f"  ✓ Saved to {output_file}")

with open(trend_output_file, 'w', newline='') as f:
    fieldnames = ['Year', 'Depression_Loneliness_Index', 'Life_Satisfaction', 'Health_Subjective', 'Sample_Count']
    writer = csv.DictWriter(f, fieldnames=fieldnames, restval='')
    writer.writeheader()
    for row in trend_output:
        writer.writerow({k: round(v, 4) if isinstance(v, float) else v for k, v in row.items()})

print(f"  ✓ Saved yearly trends to {trend_output_file}")
print(f"\n[5] Sample output:")
with open(output_file, 'r') as f:
    for i, line in enumerate(f):
        if i < 6:
            print(f"  {line.rstrip()}")
        else:
            break

print("\n" + "=" * 70)
print("✓ DONE! WVS mental health data extracted and aggregated.")
print(f"  Output: {output_file}")
print("=" * 70)
