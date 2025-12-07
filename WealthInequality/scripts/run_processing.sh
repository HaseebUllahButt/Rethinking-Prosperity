#!/bin/bash

echo "======================================"
echo "Processing WID Data"
echo "======================================"
echo ""
echo "This will process the World Inequality Database"
echo "(5.7 GB, 849 files) to extract key metrics."
echo ""

cd scripts

if [ -f "process_wid.py" ]; then
    python3 process_wid.py
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ WID data processing complete!"
        echo "📁 Check data/ folder for processed files"
    else
        echo ""
        echo "❌ Processing failed. Check error messages above."
        exit 1
    fi
else
    echo "❌ process_wid.py not found in scripts/"
    exit 1
fi
