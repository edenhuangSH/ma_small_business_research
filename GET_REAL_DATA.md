# How to Get REAL Massachusetts Company Data

## Quick Start: Get Real Data Now

### Option 1: Download from Public Sources (Recommended)

1. **Massachusetts Secretary of State Business Registry**
   - Visit: https://corp.sec.state.ma.us/corp/corpsearch/CorpSearch.aspx
   - Search for companies
   - Export results (if export feature available)
   - Or contact them for bulk data access

2. **Data.Mass.Gov (Massachusetts Open Data)**
   - Visit: https://data.mass.gov/browse
   - Search for: "business", "corporation", "LLC", "entity"
   - Download available datasets as CSV/Excel
   - Import using: `python3 scripts/import_real_data.py your_file.csv`

3. **U.S. Census Bureau - County Business Patterns**
   - Visit: https://www.census.gov/data/datasets/time-series/econ/cbp.html
   - Download Massachusetts business data
   - Available in Excel format

### Option 2: Use Free APIs (Requires Registration)

1. **OpenCorporates API** (Free tier available)
   - Register: https://opencorporates.com/api_accounts/new
   - Get API token
   - Update `scripts/fetch_real_companies.py` with your token
   - Run: `python3 scripts/fetch_real_companies.py`

2. **Census Bureau API** (Free)
   - Register: https://api.census.gov/data/key_signup.html
   - Get API key
   - Set: `export CENSUS_API_KEY='your_key'`
   - Use in collection scripts

### Option 3: Import Your Own Data

If you have company data in CSV or Excel:

```bash
# Import from CSV
python3 scripts/import_real_data.py your_data.csv

# Import from Excel
python3 scripts/import_real_data.py your_data.xlsx --sheet "Sheet1"
```

The script will automatically map common column names.

### Option 4: Commercial Data Providers

For comprehensive, validated data:
- **Data Axle** (formerly InfoGroup)
- **ZoomInfo**
- **Clearbit**
- **Apollo.io**

## After Getting Data

1. **Import to database:**
   ```bash
   python3 scripts/import_real_data.py your_file.csv
   ```

2. **Export to Excel:**
   ```bash
   python3 scripts/export_from_database.py
   ```

3. **View in web app:**
   ```bash
   python3 company_app.py
   ```

## Column Mapping

When importing, the script looks for these column names:

| Database Column | CSV/Excel Column Names (any of these) |
|----------------|--------------------------------------|
| company_name | Company Name, Name, Business Name |
| industry | Industry |
| county | County |
| city | City |
| business_type | Business Type, Type |
| year_established | Year Established, Year, Incorporation Date |
| number_of_employees | Number of Employees, Employees |
| annual_revenue | Annual Revenue, Revenue |
| status | Status |
| website | Website |
| linkedin | LinkedIn |

## Next Steps

1. Download real data from one of the sources above
2. Import using `scripts/import_real_data.py`
3. Export to Excel using `scripts/export_from_database.py`
4. You'll have a real data spreadsheet!

