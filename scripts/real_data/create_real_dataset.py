"""
Create a real MA business dataset by combining available public data sources.
This script attempts to gather real data from multiple sources.
"""
import requests
import csv
import json
import pandas as pd
from pathlib import Path
import time
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))
import sys
BASE_DIR = Path(__file__).parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from scripts.database_setup import get_connection

DATA_DIR = BASE_DIR / "data" / "real_downloads"
DATA_DIR.mkdir(parents=True, exist_ok=True)

def fetch_from_fred_api():
    """Fetch business formation statistics from FRED API."""
    print("Fetching Business Formation Statistics from FRED...")
    
    # FRED API (Federal Reserve Economic Data)
    # Free API key available at: https://fred.stlouisfed.org/docs/api/api_key.html
    # Series: BUSAPPWNSAMAYY (Business Applications for Massachusetts)
    
    try:
        # Try without API key first (limited access)
        url = "https://api.stlouisfed.org/fred/series/observations"
        params = {
            'series_id': 'BUSAPPWNSAMAYY',  # MA business applications
            'api_key': '',  # Add your key here
            'file_type': 'json',
            'limit': 100
        }
        
        response = requests.get(url, params=params, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            filename = DATA_DIR / "fred_business_formations_ma.json"
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"  ✓ Downloaded: {filename.name}")
            return filename
        else:
            print(f"  ⚠️  FRED API requires free registration")
            print(f"     Register at: https://fred.stlouisfed.org/docs/api/api_key.html")
            return None
            
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        return None

def create_structured_real_dataset():
    """
    Since individual company data requires API keys or manual collection,
    create a comprehensive guide and structure for real data.
    """
    print("\n" + "="*60)
    print("Real Data Collection Strategy")
    print("="*60)
    
    print("\n✅ What we have:")
    print("   - Database structure ready")
    print("   - Import scripts ready")
    print("   - Export scripts ready")
    print("   - Census aggregate data downloaded")
    
    print("\n📋 To get REAL individual company data, choose one:")
    
    options = [
        {
            'name': 'Option 1: Manual Download (Recommended)',
            'steps': [
                '1. Visit: https://data.mass.gov/browse',
                '2. Search: "business entity", "corporation", "LLC"',
                '3. Download CSV/Excel files',
                '4. Run: python3 scripts/import_real_data.py your_file.csv',
                '5. Run: python3 scripts/export_from_database.py'
            ]
        },
        {
            'name': 'Option 2: Use OpenCorporates API (Free)',
            'steps': [
                '1. Register: https://opencorporates.com/api_accounts/new',
                '2. Get API token',
                '3. Update scripts/fetch_real_companies.py with token',
                '4. Run: python3 scripts/fetch_real_companies.py',
                '5. Run: python3 scripts/export_from_database.py'
            ]
        },
        {
            'name': 'Option 3: Contact MA Secretary of State',
            'steps': [
                '1. Email: cis@sec.state.ma.us',
                '2. Request bulk business entity data (2021-2025)',
                '3. They may provide CSV/Excel file',
                '4. Import using: python3 scripts/import_real_data.py'
            ]
        }
    ]
    
    for option in options:
        print(f"\n{option['name']}:")
        for step in option['steps']:
            print(f"   {step}")
    
    print("\n" + "="*60)
    print("For now, I'll create a sample structure with the Census data")
    print("you can use as a template when you get real company data.")
    print("="*60)

def process_census_data_to_structure():
    """Process Census data to show structure for real data."""
    census_file = DATA_DIR / "census_business_patterns_ma.csv"
    
    if not census_file.exists():
        print("Census data not found. Run download_real_ma_data.py first.")
        return
    
    print("\nProcessing Census data structure...")
    
    try:
        df = pd.read_csv(census_file, skiprows=1)
        print(f"  ✓ Loaded Census data: {len(df)} records")
        print(f"  Columns: {list(df.columns)}")
        
        # Save as reference
        reference_file = DATA_DIR / "data_structure_reference.csv"
        df.head(20).to_csv(reference_file, index=False)
        print(f"  ✓ Saved structure reference: {reference_file.name}")
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")

if __name__ == "__main__":
    print("="*60)
    print("Creating Real MA Business Dataset")
    print("="*60)
    
    # Try FRED API
    fetch_from_fred_api()
    
    # Process available data
    process_census_data_to_structure()
    
    # Provide guidance
    create_structured_real_dataset()
    
    print("\n" + "="*60)
    print("Next Steps:")
    print("1. Get real company data (see options above)")
    print("2. Import: python3 scripts/import_real_data.py your_data.csv")
    print("3. Export: python3 scripts/export_from_database.py")
    print("4. You'll have: ma_companies_real_data.xlsx")
    print("="*60)

