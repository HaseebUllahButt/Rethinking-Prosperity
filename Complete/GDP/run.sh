#!/bin/bash

# Get folder name
FOLDER=$(basename $(pwd))

echo "======================================"
echo "Running ${FOLDER} Analysis"
echo "======================================"
echo ""

mkdir -p outputs

if [ -f "notebooks/EDA.ipynb" ]; then
    echo "📊 Executing EDA notebook..."
    jupyter nbconvert --to notebook --execute notebooks/EDA.ipynb \
        --output ../outputs/EDA_executed.ipynb 2>&1
    
    if [ $? -eq 0 ]; then
        echo "✅ Analysis complete!"
        echo "📁 Outputs: outputs/"
    else
        echo "❌ Notebook execution failed"
        exit 1
    fi
else
    echo "⚠️  No EDA.ipynb found in notebooks/"
fi

echo "📊 Generating corrected visualizations (script)..."
if [ -f "scripts/gdp_eda.py" ]; then
    python3 scripts/gdp_eda.py
    echo "✅ Visualizations updated"
fi
