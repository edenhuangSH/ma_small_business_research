"""
Actually download real MA business data from public APIs.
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

def search_and_download_socrata_datasets():
    """Search and download from Socrata (data.mass.gov platform)."""
    print("Searching data.mass.gov for business datasets...")
    
    # Socrata Discovery API
    discovery_url = "https://data.mass.gov/api/catalog/v1"
    
    search_terms = ["business", "corporation", "LLC", "entity", "filing", "license"]
    all_datasets = []
    
    for term in search_terms:
        try:
            params = {
                'q': term,
                'limit': 50,
                'offset': 0
            }
            response = requests.get(discovery_url, params=params, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                if 'results' in data:
                    for result in data['results']:
                        resource = result.get('resource', {})
                        if resource.get('type') == 'dataset':
                            dataset_info = {
                                'id': resource.get('id'),
                                'name': resource.get('name', ''),
                                'description': resource.get('description', ''),
                                'permalink': result.get('permalink', '')
                            }
                            # Avoid duplicates
                            if dataset_info['id'] and dataset_info not in all_datasets:
                                all_datasets.append(dataset_info)
            
            time.sleep(0.5)  # Rate limiting
            
        except Exception as e:
            print(f"  ✗ Error searching '{term}': {str(e)}")
    
    print(f"  ✓ Found {len(all_datasets)} potential datasets")
    
    # Try to download data from promising datasets
    downloaded_files = []
    for dataset in all_datasets[:10]:  # Try first 10
        try:
            dataset_id = dataset.get('id')
            if not dataset_id:
                continue
            
            print(f"  Trying: {dataset['name'][:50]}...")
            
            # Try CSV export
            csv_url = f"https://data.mass.gov/api/views/{dataset_id}/rows.csv"
            response = requests.get(csv_url, timeout=30, stream=True)
            
            if response.status_code == 200:
                filename = DATA_DIR / f"mass_{dataset_id}.csv"
                with open(filename, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                
                # Check if file has useful data
                try:
                    df = pd.read_csv(filename, nrows=5)
                    if len(df.columns) > 2:  # Has multiple columns
                        print(f"    ✓ Downloaded: {filename.name} ({len(df)} rows preview)")
                        downloaded_files.append(filename)
                    else:
                        filename.unlink()  # Delete if not useful
                except:
                    filename.unlink()  # Delete if can't read
            else:
                print(f"    ✗ Failed: HTTP {response.status_code}")
            
            time.sleep(1)  # Rate limiting
            
        except Exception as e:
            print(f"    ✗ Error: {str(e)}")
    
    return downloaded_files

def process_and_import_downloaded_data():
    """Process downloaded files and import to database."""
    print("\nProcessing downloaded files...")
    
    csv_files = list(DATA_DIR.glob("*.csv"))
    
    if not csv_files:
        print("  No CSV files found to process")
        return 0
    
    total_imported = 0
    
    for csv_file in csv_files:
        print(f"\nProcessing: {csv_file.name}")
        
        try:
            # Try to read and understand the structure
            df = pd.read_csv(csv_file, nrows=100)  # Preview first 100 rows
            print(f"  Columns: {list(df.columns)}")
            print(f"  Rows: {len(df)} (preview)")
            
            # Try to identify if this looks like company data
            company_indicators = ['name', 'company', 'business', 'entity', 'corporation', 'llc']
            has_company_data = any(indicator in ' '.join(df.columns).lower() for indicator in company_indicators)
            
            if has_company_data:
                print(f"  ✓ Looks like company data - attempting import...")
                # Import using the import script
                import subprocess
                result = subprocess.run(
                    [sys.executable, str(BASE_DIR / "scripts" / "import_real_data.py"), str(csv_file)],
                    capture_output=True,
                    text=True
                )
                print(result.stdout)
                if result.returncode == 0:
                    # Count imported
                    conn = get_connection()
                    cursor = conn.cursor()
                    cursor.execute('SELECT COUNT(*) FROM companies')
                    count = cursor.fetchone()[0]
                    conn.close()
                    total_imported = count
            else:
                print(f"  ⚠️  Doesn't appear to be individual company data (may be aggregate)")
                
        except Exception as e:
            print(f"  ✗ Error processing: {str(e)}")
    
    return total_imported

def main():
    """Main download function."""
    print("="*60)
    print("Downloading REAL Massachusetts Business Data")
    print("="*60)
    print()
    
    # Search and download
    files = search_and_download_socrata_datasets()
    
    print(f"\n✓ Downloaded {len(files)} files")
    
    # Process and import
    if files:
        imported = process_and_import_downloaded_data()
        print(f"\n✓ Imported {imported} companies to database")
        
        if imported > 0:
            print("\nExporting to Excel...")
            import subprocess
            subprocess.run([sys.executable, str(BASE_DIR / "scripts" / "export_from_database.py")])
            print("\n✅ Real data spreadsheet created: ma_companies_real_data.xlsx")
    else:
        print("\n⚠️  No individual company datasets found automatically.")
        print("   This is common - most sources require manual download.")
        print("\n📋 Next steps:")
        print("   1. Visit: https://data.mass.gov/browse")
        print("   2. Search for business datasets")
        print("   3. Download CSV/Excel files manually")
        print("   4. Run: python3 scripts/import_real_data.py your_file.csv")
        print("   5. Run: python3 scripts/export_from_database.py")
    
    print("="*60)

if __name__ == "__main__":
    main()

