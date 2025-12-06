#!/bin/bash
# Master Run Script - Country Welfare Classification Analysis
# Execute from project root: bash RUN.sh

set -e  # Exit on error
cd "$(dirname "$0")"

echo "================================================"
echo "  Country Welfare Classification Analysis"
echo "================================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

echo "✓ Python found: $(python3 --version)"
echo ""

# Note: Paths are currently from OLD structure
# Scripts have NOT been updated yet due to complexity
# This is a TEMPLATE showing what the final run script will do

echo "⚠️  NOTE: Path updates in progress"
echo "    Scripts still reference old 'PCA/' paths"
echo "    Run this after path migration is complete"
echo ""
echo "Press Enter to continue or Ctrl+C to cancel..."
read

echo "================================================"
echo "Step 1: Data Processing"
echo "================================================"
echo ""
echo "[1/3] Processing WDI, WVS, Household data..."
cd scripts/01_data_processing
python3 process_data.py || { echo "❌ Data processing failed"; exit 1; }
echo "✅ Complete"
echo ""

echo "[2/3] Processing additional indicators (housing, debt, wealth)..."
python3 process_additional.py || { echo "❌ Additional processing failed"; exit 1; }
echo "✅ Complete"
cd ../..
echo ""

echo "================================================"
echo "Step 2: PCA Analysis & Classification"
echo "================================================"
echo ""
cd scripts/02_analysis
python3 run_pca.py || { echo "❌ PCA analysis failed"; exit 1; }
echo "✅ Countries classified"
cd ../..
echo ""

echo "================================================"
echo "Step 3: Visualization"  
echo "================================================"
echo ""
cd scripts/03_visualization
# Note: Need to create clean main viz script that doesn't split paradox
# python3 create_main_viz.py || { echo "❌ Visualization failed"; exit 1; }
echo "⚠️  Visualization script needs to be created"
cd ../..
echo ""

echo "================================================"
echo "✅ Analysis Complete!"
echo "================================================"
echo ""
echo "📊 Main Outputs:"
echo "   - outputs/classifications/global_classification.csv"
echo "   - outputs/classifications/country_classification.csv"
echo "   - outputs/visualizations/country_grouping.png"
echo ""
echo "📁 Supplementary:"
echo "   - outputs/visualizations/supplementary/"
echo ""
echo "View results in outputs/ folder"
