#!/bin/bash

# Developmental Strain Analysis Runner
echo "======================================"
echo "Developmental Strain Group Analysis"
echo "======================================"
echo ""

# Get folder name
FOLDER=$(basename $(pwd))

# Create output directories
mkdir -p data
mkdir -p outputs

echo "🚀 Analyzing Developmental Strain Countries..."
echo "   • China, South Korea, Japan, Vietnam, Poland, etc."
echo "   • Rapid Modernization + Demographic Transition Stress"
echo ""

echo "1️⃣  Loading and filtering group data..."
echo "2️⃣  Rapid growth trajectory analysis..."
echo "3️⃣  Inter-country variation within group..."
echo "4️⃣  Within-group correlations..."
echo "5️⃣  Creating comprehensive visualizations..."
echo "6️⃣  Extracting distinct characteristics..."

python3 scripts/DEVELOPMENTAL_STRAIN_analysis.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ DEVELOPMENTAL STRAIN ANALYSIS COMPLETE!"
    echo ""
    echo "📊 Generated Visualizations:"
    echo "   • Rapid growth vs demographic crisis"
    echo "   • Fertility collapse comprehensive analysis"
    echo "   • Work-family time competition"
    echo "   • Economic miracle vs social cost"
    echo "   • Mental health across development stages"
    echo "   • Growth vs inequality dynamics"
    echo "   • Modernization stress matrix"
    echo "   • Demographic future projections"
    echo ""
    echo "📁 Outputs saved to:"
    echo "   • outputs/ (13+ visualization files)"
    echo "   • data/ (processed data and characteristics)"
    echo ""
    echo "🔑 Key Focus Areas Analyzed:"
    echo "   • GDP growth trajectories and CAGR calculations"
    echo "   • Fertility rates and demographic future"
    echo "   • Work hours vs family formation trade-offs"
    echo "   • Social costs of rapid economic development"
    echo "   • Within-group clustering and sub-types"
else
    echo ""
    echo "❌ Analysis failed. Check error messages above."
fi