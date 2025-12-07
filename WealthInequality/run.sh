#!/bin/bash

# Get folder name
FOLDER=$(basename $(pwd))

echo "======================================"
echo "Running ${FOLDER} Analysis"
echo "======================================"
echo ""

mkdir -p outputs

# Check if processed data exists, if not, run preprocessing
if [ ! -f "data/inequality_timeseries.csv" ]; then
    echo "📊 Processed data not found. Running preprocessing..."
    echo ""
    bash scripts/run_processing.sh
    echo ""
fi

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
    echo "💡 Check existing notebooks:"
    ls notebooks/ 2>/dev/null || echo "  (no notebooks directory)"
fi
