#!/bin/bash
# Startup script for Massachusetts Company Data Dashboard

echo "Massachusetts Company Data Dashboard"
echo "===================================="
echo ""

# Check if company data exists
if [ ! -f "ma_companies_data.xlsx" ]; then
    echo "Company data not found. Generating company data..."
    python3 scripts/export/generate_company_data.py
    echo ""
fi

echo "Starting company dashboard web application..."
echo "Open your browser to: http://localhost:5001"
echo "Press Ctrl+C to stop the server"
echo ""

python3 company_app.py

