"""
Download REAL Massachusetts business data from public sources.
"""
import requests
import json
import csv
import pandas as pd
from pathlib import Path
import time
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data" / "real_downloads"
DATA_DIR.mkdir(parents=True, exist_ok=True)

class MADataDownloader:
    """Downloads real Massachusetts business data."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
    
    def download_from_socrata(self):
        """
        Download from Socrata (data.mass.gov uses Socrata platform).
        """
        print("Searching data.mass.gov for business datasets...")
        
        # Socrata API endpoint for Massachusetts
        base_url = "https://data.mass.gov/api/views"
        search_url = "https://data.mass.gov/api/catalog/v1"
        
        # Search for business-related datasets
        search_terms = ["business", "corporation", "LLC", "entity", "filing"]
        
        datasets_found = []
        
        for term in search_terms:
            try:
                params = {
                    'q': term,
                    'limit': 20,
                    'offset': 0
                }
                response = self.session.get(f"{search_url}", params=params, timeout=30)
                
                if response.status_code == 200:
                    data = response.json()
                    if 'results' in data:
                        for result in data['results']:
                            if 'resource' in result and 'name' in result['resource']:
                                datasets_found.append({
                                    'name': result['resource']['name'],
                                    'id': result['resource'].get('id'),
                                    'url': result.get('permalink', '')
                                })
                
                time.sleep(0.5)  # Rate limiting
                
            except Exception as e:
                print(f"  ✗ Error searching for '{term}': {str(e)}")
        
        print(f"  ✓ Found {len(datasets_found)} potential datasets")
        
        # Try to download data from found datasets
        downloaded_data = []
        for dataset in datasets_found[:5]:  # Try first 5
            try:
                print(f"  Trying dataset: {dataset['name']}")
                # Socrata data export URL format
                if dataset.get('id'):
                    export_url = f"https://data.mass.gov/api/views/{dataset['id']}/rows.csv"
                    response = self.session.get(export_url, timeout=30)
                    
                    if response.status_code == 200:
                        # Save raw CSV
                        filename = DATA_DIR / f"mass_data_{dataset['id']}.csv"
                        with open(filename, 'wb') as f:
                            f.write(response.content)
                        print(f"    ✓ Downloaded: {filename.name}")
                        downloaded_data.append(filename)
                    else:
                        print(f"    ✗ Failed: HTTP {response.status_code}")
                
            except Exception as e:
                print(f"    ✗ Error: {str(e)}")
        
        return downloaded_data
    
    def download_census_business_data(self):
        """
        Download Census Business Patterns data for Massachusetts.
        """
        print("Downloading Census Business Patterns data...")
        
        try:
            # Census Business Patterns - County Business Patterns
            # This is aggregate data, not individual companies, but it's real
            # We can use it to validate our data structure
            
            # County Business Patterns API (no key needed for basic queries)
            # State code 25 = Massachusetts
            url = "https://api.census.gov/data/2021/cbp"
            params = {
                'get': 'NAICS2017,ESTAB,EMPSZES,PAYANN',
                'for': 'state:25',
                'key': ''  # Can work without key for basic queries
            }
            
            response = self.session.get(url, params=params, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                # Save as CSV
                filename = DATA_DIR / "census_business_patterns_ma.csv"
                with open(filename, 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerows(data)
                print(f"  ✓ Downloaded: {filename.name}")
                return [filename]
            else:
                print(f"  ✗ Failed: HTTP {response.status_code}")
                return []
                
        except Exception as e:
            print(f"  ✗ Error: {str(e)}")
            return []
    
    def create_sample_from_public_sources(self):
        """
        Since direct downloads may be limited, create a structured approach
        to help user get real data from known sources.
        """
        print("\n" + "="*60)
        print("Real Data Download Guide")
        print("="*60)
        print("\nSince direct API access may be limited, here are the best")
        print("sources for REAL Massachusetts business data:\n")
        
        sources = [
            {
                'name': 'Massachusetts Open Data Portal',
                'url': 'https://data.mass.gov/browse',
                'instructions': [
                    '1. Visit the URL above',
                    '2. Search for: "business entity", "corporation", "LLC"',
                    '3. Click on relevant datasets',
                    '4. Click "Export" and download as CSV',
                    '5. Save file to project folder',
                    '6. Run: python3 scripts/import_real_data.py your_file.csv'
                ]
            },
            {
                'name': 'U.S. Census Bureau - County Business Patterns',
                'url': 'https://www.census.gov/data/datasets/time-series/econ/cbp.html',
                'instructions': [
                    '1. Visit the URL above',
                    '2. Select Massachusetts',
                    '3. Download Excel/CSV files',
                    '4. Import using import_real_data.py'
                ]
            },
            {
                'name': 'Massachusetts Secretary of State',
                'url': 'https://corp.sec.state.ma.us/corp/corpsearch/CorpSearch.aspx',
                'instructions': [
                    '1. Visit the URL above',
                    '2. Use search function to find companies',
                    '3. Export results (if available)',
                    '4. Or contact them for bulk data access'
                ]
            }
        ]
        
        for source in sources:
            print(f"\n📋 {source['name']}")
            print(f"   URL: {source['url']}")
            print("   Steps:")
            for step in source['instructions']:
                print(f"   {step}")
        
        print("\n" + "="*60)
    
    def download_all(self):
        """Attempt to download from all sources."""
        print("="*60)
        print("Downloading REAL Massachusetts Business Data")
        print("="*60)
        print()
        
        downloaded_files = []
        
        # Try Socrata/data.mass.gov
        socrata_files = self.download_from_socrata()
        downloaded_files.extend(socrata_files)
        
        # Try Census
        census_files = self.download_census_business_data()
        downloaded_files.extend(census_files)
        
        print()
        print("="*60)
        print(f"Download Summary: {len(downloaded_files)} files downloaded")
        print("="*60)
        
        if downloaded_files:
            print("\nDownloaded files:")
            for f in downloaded_files:
                print(f"  ✓ {f}")
            print("\nNext step: Review files and import using:")
            print("  python3 scripts/import_real_data.py <file.csv>")
        else:
            print("\n⚠️  No files downloaded automatically.")
            print("   This is common - many sources require manual download.")
            self.create_sample_from_public_sources()
        
        return downloaded_files

if __name__ == "__main__":
    downloader = MADataDownloader()
    downloader.download_all()

