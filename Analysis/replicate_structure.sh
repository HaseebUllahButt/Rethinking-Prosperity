#!/bin/bash
# Replication script to setup HighCostCapitalism and DevelopmentalStrain folders
# Run from: /home/haseeb/Downloads/WDI_CSV

set -e  # Exit on error

echo "=========================================="
echo "Replicating Analysis Structure"
echo "=========================================="

# 1. Copy scripts to other folders
echo -e "\n1. Copying utility scripts..."
cp -v Analysis/Global/scripts/*.py Analysis/HighCostCapitalism/scripts/
cp -v Analysis/Global/scripts/*.py Analysis/DevelopmentalStrain/scripts/

# 2. Filter and copy data for HighCostCapitalism
echo -e "\n2. Filtering data for HighCostCapitalism (~50 countries)..."
source .venv/bin/activate
python3 << 'EOF'
import pandas as pd
from pathlib import Path

# Load classification
classification = pd.read_csv('Complete/PCA/data/global_classification_refined.csv')

# Get HCC countries
hcc_countries = classification[
    classification['Group'] == 'High Cost Cap (Low Inst, Low Soc)'
]['ISO3'].tolist()

print(f"HighCostCapitalism: {len(hcc_countries)} countries")

# Filter each data file
data_files = [
    'merged_country_data.csv',
    'wdi_extra_timeseries.csv',
    'merged_data.csv',
    'wealth_inequality.csv',
    'urban_timeseries.csv'
]

for filename in data_files:
    global_file = Path(f'Analysis/Global/data/raw/{filename}')
    if global_file.exists():
        df = pd.read_csv(global_file)
        
        # Find country column
        country_col = None
        for col in ['ISO3', 'Code', 'Country_Code']:
            if col in df.columns:
                country_col = col
                break
        
        if country_col:
            # Filter to HCC countries
            df_filtered = df[df[country_col].isin(hcc_countries)]
            
            # Save to HCC folder
            output_file = Path(f'Analysis/HighCostCapitalism/data/raw/{filename}')
            df_filtered.to_csv(output_file, index=False)
            print(f"  ✓ {filename}: {len(df_filtered):,} rows")

# Copy classification file (full, will filter in notebooks)
import shutil
shutil.copy(
    'Analysis/Global/data/raw/global_classification_refined.csv',
    'Analysis/HighCostCapitalism/data/raw/'
)
shutil.copy(
    'Analysis/Global/data/raw/global_suicide_timeseries.csv',
    'Analysis/HighCostCapitalism/data/raw/'
)

print(f"\n✓ HighCostCapitalism data ready")
EOF

# 3. Filter and copy data for DevelopmentalStrain
echo -e "\n3. Filtering data for DevelopmentalStrain (~22 countries)..."
python3 << 'EOF'
import pandas as pd
from pathlib import Path

# Load classification
classification = pd.read_csv('Complete/PCA/data/global_classification_refined.csv')

# Get DS countries
ds_countries = classification[
    classification['Group'] == 'Developmental Strain (Compressed Modernization)'
]['ISO3'].tolist()

print(f"DevelopmentalStrain: {len(ds_countries)} countries")

# Filter each data file
data_files = [
    'merged_country_data.csv',
    'wdi_extra_timeseries.csv',
    'merged_data.csv',
    'wealth_inequality.csv',
    'urban_timeseries.csv'
]

for filename in data_files:
    global_file = Path(f'Analysis/Global/data/raw/{filename}')
    if global_file.exists():
        df = pd.read_csv(global_file)
        
        # Find country column
        country_col = None
        for col in ['ISO3', 'Code', 'Country_Code']:
            if col in df.columns:
                country_col = col
                break
        
        if country_col:
            # Filter to DS countries
            df_filtered = df[df[country_col].isin(ds_countries)]
            
            # Save to DS folder
            output_file = Path(f'Analysis/DevelopmentalStrain/data/raw/{filename}')
            df_filtered.to_csv(output_file, index=False)
            print(f"  ✓ {filename}: {len(df_filtered):,} rows")

# Copy classification file
import shutil
shutil.copy(
    'Analysis/Global/data/raw/global_classification_refined.csv',
    'Analysis/DevelopmentalStrain/data/raw/'
)
shutil.copy(
    'Analysis/Global/data/raw/global_suicide_timeseries.csv',
    'Analysis/DevelopmentalStrain/data/raw/'
)

print(f"\n✓ DevelopmentalStrain data ready")
EOF

# 4. Copy notebook generator
echo -e "\n4. Copying notebook generator..."
# (Notebooks can be run from Global folder and adapted)

echo -e "\n=========================================="
echo "✓ Replication Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. cd Analysis/HighCostCapitalism"
echo "2. Run: python scripts/generate_notebooks.py"
echo "3. Open notebooks and run analysis"
echo ""
echo "Repeat for DevelopmentalStrain folder"
echo "=========================================="
