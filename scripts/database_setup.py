"""
Database setup for storing real Massachusetts company data.
Creates SQLite database with proper schema for company information.
"""
import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent
DB_FILE = BASE_DIR / "ma_companies.db"

def create_database():
    """Create SQLite database with company data schema."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Create companies table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            industry TEXT,
            county TEXT,
            city TEXT,
            business_type TEXT,
            year_established INTEGER,
            number_of_employees INTEGER,
            annual_revenue REAL,
            status TEXT,
            website TEXT,
            linkedin TEXT,
            data_source TEXT,
            data_source_link TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(company_name, year_established)
        )
    ''')
    
    # Create indexes for faster queries
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_industry ON companies(industry)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_county ON companies(county)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_year ON companies(year_established)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_status ON companies(status)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_company_name ON companies(company_name)')
    
    # Create data sources table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS data_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_name TEXT NOT NULL,
            source_url TEXT,
            last_updated TIMESTAMP,
            record_count INTEGER DEFAULT 0
        )
    ''')
    
    # Create import log table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS import_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            import_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            source TEXT,
            records_imported INTEGER,
            records_updated INTEGER,
            status TEXT,
            error_message TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print(f"✓ Database created successfully: {DB_FILE}")
    print(f"  Location: {DB_FILE.absolute()}")

def get_connection():
    """Get database connection."""
    return sqlite3.connect(DB_FILE)

if __name__ == "__main__":
    print("=" * 60)
    print("Setting up Massachusetts Companies Database")
    print("=" * 60)
    create_database()
    print("=" * 60)
    print("Database setup completed!")
    print("=" * 60)

