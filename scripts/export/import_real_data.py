"""
Import REAL company data from CSV or Excel files.
Use this to import data you've downloaded from real sources.
"""
import sqlite3
import pandas as pd
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from scripts.database_setup import get_connection

DB_FILE = BASE_DIR / "ma_companies.db"

def import_from_csv(csv_file, mapping=None):
    """
    Import company data from CSV file.
    
    Args:
        csv_file: Path to CSV file
        mapping: Dictionary mapping CSV columns to database columns
                 Example: {'Company Name': 'company_name', 'City': 'city'}
    """
    print(f"Importing from CSV: {csv_file}")
    
    try:
        df = pd.read_csv(csv_file)
        print(f"  ✓ Loaded {len(df)} rows from CSV")
        print(f"  Columns: {list(df.columns)}")
        
        # Use internal import function
        return _import_from_dataframe(df, mapping, str(csv_file))
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        return 0

def import_from_excel(excel_file, sheet_name=0, mapping=None):
    """
    Import company data from Excel file.
    
    Args:
        excel_file: Path to Excel file
        sheet_name: Sheet name or index (default: first sheet)
        mapping: Dictionary mapping Excel columns to database columns
    """
    print(f"Importing from Excel: {excel_file}")
    
    try:
        df = pd.read_excel(excel_file, sheet_name=sheet_name)
        print(f"  ✓ Loaded {len(df)} rows from Excel")
        print(f"  Columns: {list(df.columns)}")
        
        # Use same import logic as CSV
        return _import_from_dataframe(df, mapping, str(excel_file))
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        return 0

def _import_from_dataframe(df, mapping, source_file):
    """Internal function to import from DataFrame."""
    # Default mapping if not provided
    if not mapping:
        mapping = {
            'Company Name': 'company_name',
            'company_name': 'company_name',
            'Name': 'company_name',
            'Business Name': 'company_name',
            'Industry': 'industry',
            'industry': 'industry',
            'County': 'county',
            'county': 'county',
            'City': 'city',
            'city': 'city',
            'Business Type': 'business_type',
            'business_type': 'business_type',
            'Type': 'business_type',
            'Year Established': 'year_established',
            'year_established': 'year_established',
            'Year': 'year_established',
            'Incorporation Date': 'year_established',
            'Number of Employees': 'number_of_employees',
            'Employees': 'number_of_employees',
            'Annual Revenue': 'annual_revenue',
            'Revenue': 'annual_revenue',
            'Status': 'status',
            'status': 'status',
            'Website': 'website',
            'website': 'website',
            'LinkedIn': 'linkedin',
            'linkedin': 'linkedin',
        }
    
    conn = get_connection()
    cursor = conn.cursor()
    
    saved = 0
    skipped = 0
    
    for _, row in df.iterrows():
        try:
            # Map columns
            company = {}
            for csv_col, db_col in mapping.items():
                if csv_col in df.columns:
                    value = row[csv_col]
                    # Handle NaN values
                    if pd.isna(value):
                        value = None
                    company[db_col] = value
            
            # Ensure required fields
            if not company.get('company_name'):
                skipped += 1
                continue
            
            # Extract year from date if needed
            if company.get('year_established') and isinstance(company['year_established'], str):
                try:
                    # Try to extract year from date string
                    year = int(str(company['year_established'])[:4])
                    if 1900 <= year <= 2025:
                        company['year_established'] = year
                    else:
                        company['year_established'] = None
                except:
                    company['year_established'] = None
            
            # Only import companies from 2021-2025
            if company.get('year_established'):
                if not (2021 <= company['year_established'] <= 2025):
                    skipped += 1
                    continue
            
            # Insert into database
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
                'Imported File',
                source_file
            ))
            
            if cursor.rowcount > 0:
                saved += 1
            else:
                skipped += 1
                
        except Exception as e:
            print(f"  ✗ Error processing row: {str(e)}")
            skipped += 1
    
    # Log import
    cursor.execute('''
        INSERT INTO import_log (source, records_imported, status)
        VALUES (?, ?, ?)
    ''', ('File Import', saved, 'success'))
    
    conn.commit()
    conn.close()
    
    print(f"  ✓ Saved {saved} companies to database")
    print(f"  ⚠️  Skipped {skipped} companies (duplicates or invalid data)")
    return saved

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Import real company data from CSV/Excel')
    parser.add_argument('file', help='Path to CSV or Excel file')
    parser.add_argument('--sheet', help='Excel sheet name or index', default=0)
    
    args = parser.parse_args()
    
    file_path = Path(args.file)
    
    if not file_path.exists():
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    # Ensure database exists
    from scripts.database_setup import create_database
    create_database()
    
    if file_path.suffix.lower() == '.csv':
        import_from_csv(file_path)
    elif file_path.suffix.lower() in ['.xlsx', '.xls']:
        import_from_excel(file_path, sheet_name=args.sheet)
    else:
        print(f"Error: Unsupported file format: {file_path.suffix}")
        print("Supported formats: .csv, .xlsx, .xls")

