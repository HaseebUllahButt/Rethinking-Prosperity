#!/bin/bash

# High Cost Capitalism Analysis Runner
echo "======================================"
echo "High Cost Capitalism Group Analysis"
echo "======================================"
echo ""

# Get folder name
FOLDER=$(basename $(pwd))

# Create output directories
mkdir -p data
mkdir -p outputs

echo "🏛️  Analyzing High Cost Capitalism Countries..."
echo "   • USA, UK, Canada, Australia, Argentina, etc."
echo "   • Low Institutional Support + Low Societal Buffer"
echo ""

echo "1️⃣  Loading and filtering group data..."
echo "2️⃣  Analyzing group trends (1990-2023)..."
echo "3️⃣  Inter-country variation analysis..."
echo "4️⃣  Within-group correlations..."
echo "5️⃣  Creating comprehensive visualizations..."
echo "6️⃣  Extracting distinct characteristics..."

python3 scripts/HIGH_COST_analysis.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ HIGH COST CAPITALISM ANALYSIS COMPLETE!"
    echo ""
    echo "📊 Generated Visualizations:"
    echo "   • Group trends and material progress"
    echo "   • GDP rankings and within-group variation"
    echo "   • Inequality-suicide relationship deep dive"
    echo "   • Mental health comprehensive analysis"
    echo "   • Economic vulnerability matrix"
    echo "   • Within-group clustering analysis"
    echo ""
    echo "📁 Outputs saved to:"
    echo "   • outputs/ (12+ visualization files)"
    echo "   • data/ (processed data and characteristics)"
    echo ""
    echo "🔍 Key Insights Available:"
    echo "   • Crisis indicators and mental health patterns"
    echo "   • Distinct group characteristics extraction"
    echo "   • Housing affordability crisis analysis"
    echo "   • Work-life balance vs family values"
else
    echo ""
    echo "❌ Analysis failed. Check error messages above."
fi