#!/bin/bash

# Get folder name
FOLDER=$(basename $(pwd))

echo "======================================"
echo "Running ${FOLDER} Analysis"
echo "======================================"
echo ""

mkdir -p outputs
mkdir -p outputs/classifications
mkdir -p outputs/supplementary

echo "1️⃣  Running Data Processing..."
if [ -f "scripts/process_strain_indicators.py" ]; then
    python3 scripts/process_strain_indicators.py
    echo "   ✅ Strain indicators processed"
fi

echo "2️⃣  Running PCA Classification..."
if [ -f "scripts/run_pca.py" ]; then
    python3 scripts/run_pca.py
    echo "   ✅ PCA analysis complete"
fi

echo "3️⃣  Refining Classifications..."
if [ -f "scripts/split_paradox.py" ]; then
    python3 scripts/split_paradox.py
    echo "   ✅ Paradox group refined"
fi

echo "4️⃣  Generating Visualizations..."
if [ -f "scripts/create_clean_viz.py" ]; then
    python3 scripts/create_clean_viz.py
    echo "   ✅ Visualizations generated"
fi
echo ""
echo "✅ PCA Classification Pipeline Complete!"
echo "📁 Outputs in outputs/classifications/ and outputs/supplementary/"
