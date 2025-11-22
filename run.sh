#!/bin/bash
# Startup script for Massachusetts Small Business Research Dashboard

echo "Massachusetts Small Business Research Dashboard"
echo "================================================"
echo ""

# Check if data exists, if not collect it
if [ ! -f "data/processed/complete_analysis.json" ]; then
    echo "Data not found. Collecting and analyzing data..."
    python3 scripts/data_processing/collect_data.py
    python3 scripts/data_processing/analyze_data.py
    echo ""
fi

echo "Starting web application..."
echo "Open your browser to: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py

