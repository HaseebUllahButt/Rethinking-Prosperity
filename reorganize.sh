#!/bin/bash
# Reorganization script - Execute all moves systematically

set -e  # Exit on error

echo "=== Project Reorganization ==="
cd /home/haseeb/Downloads/WDI_CSV

echo "Step 1: Creating folder structure..."
mkdir -p data/raw/{WDI,OECD,WVS,other}
mkdir -p data/processed
mkdir -p data/manual
mkdir -p scripts/{01_data_processing,02_analysis,03_visualization,04_utilities}
mkdir -p outputs/{classifications,visualizations/supplementary,reports}

echo "Step 2: Moving raw data..."
# Move OECD data
if [ -d "PCA/no" ]; then
    mv PCA/no/* data/raw/OECD/ 2>/dev/null || true
    rmdir PCA/no 2>/dev/null || true
fi

echo "Step 3: Copying processed data..."
cp PCA/output/*.csv data/processed/ 2>/dev/null || true

echo "Step 4: Moving visualizations..."
cp PCA/output/country_grouping.png outputs/visualizations/ 2>/dev/null || true
cp PCA/output/category_distribution.png outputs/visualizations/ 2>/dev/null || true
# Strain visualizations to supplementary
cp PCA/output/*refined*.png outputs/visualizations/supplementary/ 2>/dev/null || true
cp PCA/output/fertility*.png outputs/visualizations/supplementary/ 2>/dev/null || true

echo "Step 5: Moving classification CSVs..."
cp data/processed/global_classification.csv outputs/classifications/ 2>/dev/null || true
cp data/processed/country_classification.csv outputs/classifications/ 2>/dev/null || true
cp data/processed/global_classification_refined.csv outputs/classifications/supplementary_5category.csv 2>/dev/null || true

echo "Step 6: Organizing scripts..."
# Data processing
mv PCA/process_data.py scripts/01_data_processing/ 2>/dev/null || true
mv PCA/process_debt_wealth.py scripts/01_data_processing/process_additional.py 2>/dev/null || true
mv PCA/parse_wealth.py scripts/01_data_processing/ 2>/dev/null || true
mv PCA/process_additional_data.py scripts/01_data_processing/ 2>/dev/null || true
mv PCA/process_strain_indicators.py scripts/01_data_processing/ 2>/dev/null || true

# Analysis
mv PCA/run_pca.py scripts/02_analysis/ 2>/dev/null || true
mv PCA/split_paradox.py scripts/02_analysis/ 2>/dev/null || true

# Visualization
mv PCA/create_clean_viz.py scripts/03_visualization/ 2>/dev/null || true
mv PCA/create_remaining_viz.py scripts/03_visualization/ 2>/dev/null || true
mv PCA/visualize_refined.py scripts/03_visualization/ 2>/dev/null || true

# Utilities
mv PCA/check_*.py scripts/04_utilities/ 2>/dev/null || true
mv PCA/debug_*.py scripts/04_utilities/ 2>/dev/null || true
mv PCA/examine_*.py scripts/04_utilities/ 2>/dev/null || true
mv PCA/parse_working_age_gini.py scripts/04_utilities/ 2>/dev/null || true

# Manual data
mv PCA/output/child_poverty.csv data/manual/ 2>/dev/null || true

echo "Step 7: Cleaning up old PCA folder..."
# Keep only .venv
rm -rf PCA/output 2>/dev/null || true

echo "✅ Reorganization complete!"
echo ""
echo "New structure:"
tree -L 2 -d data scripts outputs 2>/dev/null || find data scripts outputs -type d | head -20
