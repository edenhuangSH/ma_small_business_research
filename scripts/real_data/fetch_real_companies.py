"""
Fetch REAL Massachusetts company data from publicly available sources.
This script attempts to collect actual business data from free/public APIs.
"""
import sqlite3
import requests
import json
import time
import sys
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))
import sys
BASE_DIR = Path(__file__).parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from scripts.database_setup import get_connection

DB_FILE = BASE_DIR / "ma_companies.db"

class RealCompanyFetcher:
    """Fetches real company data from public sources."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def fetch_from_opencorporates(self, limit=1000):
        """
        Fetch real company data from OpenCorporates API.
        OpenCorporates has a free tier with rate limits.
        Documentation: https://opencorporates.com/api_docs
        """
        print("Fetching from OpenCorporates API...")
        
        # OpenCorporates API (free tier: 500 requests/day)
        # You can register for API token at: https://opencorporates.com/api_accounts/new
        # For now, we'll try without token (limited requests)
        
        base_url = "https://api.opencorporates.com/v0.4/companies/search"
        companies = []
        
        try:
            # Search for Massachusetts companies
            params = {
                'q': 'Massachusetts',
                'jurisdiction_code': 'us_ma',  # Massachusetts jurisdiction
                'per_page': 100,  # Max per page
                'format': 'json'
            }
            
            # Add API token if available
            api_token = None  # Set this if you have an API token
            if api_token:
                params['api_token'] = api_token
            
            print(f"  Fetching companies (this may take a while)...")
            
            for page in range(1, min(11, (limit // 100) + 1)):  # Max 10 pages without token
                params['page'] = page
                
                try:
                    response = self.session.get(base_url, params=params, timeout=30)
                    
                    if response.status_code == 429:
                        print("  ⚠️  Rate limit reached. Please wait or register for API token.")
                        break
                    
                    if response.status_code != 200:
                        print(f"  ✗ HTTP {response.status_code}: {response.text[:100]}")
                        break
                    
                    data = response.json()
                    
                    if 'results' not in data or 'companies' not in data['results']:
                        break
                    
                    for company_data in data['results']['companies']:
                        company = company_data.get('company', {})
                        
                        # Extract company information
                        company_record = {
                            'company_name': company.get('name', ''),
                            'business_type': self._extract_business_type(company.get('company_type', '')),
                            'year_established': self._extract_year(company.get('incorporation_date', '')),
                            'status': 'Active' if company.get('inactive', False) == False else 'Inactive',
                            'website': None,  # Not available in OpenCorporates
                            'linkedin': None,  # Not available in OpenCorporates
                            'industry': None,  # Would need additional data
                            'county': None,  # Would need to parse address
                            'city': None,  # Would need to parse address
                            'number_of_employees': None,  # Not available
                            'annual_revenue': None,  # Not available
                            'data_source': 'OpenCorporates',
                            'data_source_link': company.get('opencorporates_url', 'https://opencorporates.com')
                        }
                        
                        # Parse registered address if available
                        if 'registered_address' in company:
                            addr = company['registered_address']
                            company_record['city'] = addr.get('locality', '')
                            # Try to determine county from city (simplified)
                            company_record['county'] = self._city_to_county(addr.get('locality', ''))
                        
                        # Only include companies from 2021-2025
                        if company_record['year_established'] and 2021 <= company_record['year_established'] <= 2025:
                            companies.append(company_record)
                    
                    print(f"  ✓ Fetched page {page} ({len(companies)} companies so far)")
                    
                    # Rate limiting
                    time.sleep(1)  # Be respectful of API
                    
                    # Check if we have enough
                    if len(companies) >= limit:
                        break
                        
                except Exception as e:
                    print(f"  ✗ Error on page {page}: {str(e)}")
                    break
            
            print(f"  ✓ Total companies fetched: {len(companies)}")
            return companies
            
        except Exception as e:
            print(f"  ✗ Error: {str(e)}")
            print("  📝 Note: OpenCorporates free tier has rate limits.")
            print("  📝 Register for API token: https://opencorporates.com/api_accounts/new")
            return []
    
    def _extract_business_type(self, company_type):
        """Extract business type from company type string."""
        if not company_type:
            return None
        company_type_lower = company_type.lower()
        if 'llc' in company_type_lower:
            return 'LLC'
        elif 'corporation' in company_type_lower or 'corp' in company_type_lower:
            return 'Corporation'
        elif 'partnership' in company_type_lower:
            return 'Partnership'
        elif 'sole' in company_type_lower:
            return 'Sole Proprietorship'
        return company_type
    
    def _extract_year(self, date_string):
        """Extract year from date string."""
        if not date_string:
            return None
        try:
            # Try to parse various date formats
            if len(date_string) >= 4:
                year = int(date_string[:4])
                if 1900 <= year <= 2025:
                    return year
        except:
            pass
        return None
    
    def _city_to_county(self, city):
        """Map city to county (simplified mapping)."""
        city_county_map = {
            'Boston': 'Suffolk',
            'Cambridge': 'Middlesex',
            'Worcester': 'Worcester',
            'Springfield': 'Hampden',
            'Lowell': 'Middlesex',
            'New Bedford': 'Bristol',
            'Brockton': 'Plymouth',
            'Quincy': 'Norfolk',
            'Lynn': 'Essex',
            'Fall River': 'Bristol',
            'Newton': 'Middlesex',
            'Lawrence': 'Essex',
            'Somerville': 'Middlesex',
            'Framingham': 'Middlesex',
            'Haverhill': 'Essex',
            'Waltham': 'Middlesex',
            'Malden': 'Middlesex',
            'Brookline': 'Norfolk',
            'Plymouth': 'Plymouth',
            'Medford': 'Middlesex',
            'Taunton': 'Bristol',
            'Chicopee': 'Hampden',
            'Weymouth': 'Norfolk',
            'Revere': 'Suffolk',
            'Peabody': 'Essex',
            'Methuen': 'Essex',
            'Barnstable': 'Barnstable',
            'Pittsfield': 'Berkshire',
            'Attleboro': 'Bristol',
            'Everett': 'Middlesex',
            'Salem': 'Essex',
            'Westfield': 'Hampden',
            'Leominster': 'Worcester',
            'Fitchburg': 'Worcester',
            'Beverly': 'Essex',
            'Holyoke': 'Hampden',
            'Marlborough': 'Middlesex',
            'Woburn': 'Middlesex',
            'Chelsea': 'Suffolk',
            'Gloucester': 'Essex',
            'Shrewsbury': 'Worcester',
        }
        return city_county_map.get(city, None)
    
    def save_to_database(self, companies, source_name):
        """Save companies to database."""
        if not companies:
            return 0
        
        conn = get_connection()
        cursor = conn.cursor()
        
        saved = 0
        skipped = 0
        
        for company in companies:
            try:
                cursor.execute('''
                    INSERT OR IGNORE INTO companies (
                        company_name, industry, county, city, business_type,
                        year_established, number_of_employees, annual_revenue,
                        status, website, linkedin, data_source, data_source_link
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    company.get('company_name'),
                    company.get('industry'),
                    company.get('county'),
                    company.get('city'),
                    company.get('business_type'),
                    company.get('year_established'),
                    company.get('number_of_employees'),
                    company.get('annual_revenue'),
                    company.get('status', 'Active'),
                    company.get('website'),
                    company.get('linkedin'),
                    source_name,
                    company.get('data_source_link', '')
                ))
                
                if cursor.rowcount > 0:
                    saved += 1
                else:
                    skipped += 1
                    
            except Exception as e:
                print(f"  ✗ Error saving company: {str(e)}")
                skipped += 1
        
        # Log import
        cursor.execute('''
            INSERT INTO import_log (source, records_imported, status)
            VALUES (?, ?, ?)
        ''', (source_name, saved, 'success'))
        
        conn.commit()
        conn.close()
        
        return saved
    
    def fetch_all(self, limit=1000):
        """Fetch from all available sources."""
        print("=" * 60)
        print("Fetching REAL Massachusetts Company Data")
        print("=" * 60)
        print()
        
        total_saved = 0
        
        # Fetch from OpenCorporates
        companies = self.fetch_from_opencorporates(limit=limit)
        if companies:
            saved = self.save_to_database(companies, "OpenCorporates")
            total_saved += saved
            print(f"  ✓ Saved {saved} companies to database")
        
        print()
        print("=" * 60)
        print(f"Total companies saved: {total_saved}")
        print("=" * 60)
        print()
        print("📝 Note: This is a sample of real data.")
        print("   For more data:")
        print("   1. Register for OpenCorporates API token (free)")
        print("   2. Run script multiple times (respecting rate limits)")
        print("   3. Or use commercial data providers for bulk data")
        print("=" * 60)
        
        return total_saved

if __name__ == "__main__":
    # Ensure database exists
    import sys
    sys.path.insert(0, str(BASE_DIR))
    from scripts.database_setup import create_database
    create_database()
    
    fetcher = RealCompanyFetcher()
    fetcher.fetch_all(limit=500)  # Fetch up to 500 companies

