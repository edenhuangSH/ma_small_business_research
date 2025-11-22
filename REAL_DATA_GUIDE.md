# Guide to Collecting REAL Massachusetts Company Data

This guide explains how to collect **REAL** company data from actual data sources.

## ⚠️ Important: Current Status

The current dataset contains **SYNTHETIC/SAMPLE data** for demonstration purposes. To get real data, you need to:

1. Set up the database
2. Collect data from real sources
3. Use the database instead of generated Excel files

## Step 1: Set Up Database

```bash
python3 database_setup.py
```

This creates a SQLite database (`ma_companies.db`) with the proper schema.

## Step 2: Collect Real Data

### Option A: Massachusetts Open Data Portal (Free, Public)

The easiest starting point is data.mass.gov:

1. Visit: https://data.mass.gov/browse
2. Search for: "business", "corporation", "LLC", "entity filings"
3. Find relevant datasets
4. Update `scripts/collect_real_data.py` with actual dataset IDs

**Example datasets to look for:**
- Business Entity Filings
- Corporation Registrations
- LLC Registrations
- Business Licenses

### Option B: Massachusetts Secretary of State Business Registry

**URL:** https://corp.sec.state.ma.us/corp/corpsearch/CorpSearch.aspx

**Options:**
1. **Web Scraping** (requires careful rate limiting and compliance)
2. **API Access** (contact MA Secretary of State for API access)
3. **Data Purchase** (some commercial providers offer bulk data)

**Legal Considerations:**
- Check robots.txt and terms of service
- Implement proper rate limiting
- Respect copyright and usage restrictions

### Option C: U.S. Census Bureau API (Free, Requires Registration)

1. **Register for free API key:**
   - Visit: https://api.census.gov/data/key_signup.html
   - Get your API key

2. **Set environment variable:**
   ```bash
   export CENSUS_API_KEY='your_api_key_here'
   ```

3. **Use Census Business Builder:**
   - Documentation: https://www.census.gov/data/developers/data-sets.html
   - API endpoint: https://api.census.gov/data/2021/cbp

### Option D: SBA API (Free, Requires Registration)

1. **Register for API key:**
   - Visit: https://api.sba.gov/
   - Get your API key

2. **Set environment variable:**
   ```bash
   export SBA_API_KEY='your_api_key_here'
   ```

### Option E: Commercial Data Providers

Consider purchasing data from:
- **Data Axle** (formerly InfoGroup)
- **ZoomInfo**
- **Clearbit**
- **Apollo.io**
- **LinkedIn Sales Navigator** (for LinkedIn data)

## Step 3: Update Collection Script

Edit `scripts/collect_real_data.py` to:

1. Add your API keys
2. Update dataset URLs/endpoints
3. Process the actual data format from each source
4. Map fields to your database schema

## Step 4: Run Data Collection

```bash
python3 scripts/collect_real_data.py
```

This will:
- Connect to real data sources
- Collect actual company data
- Save to SQLite database
- Log all imports

## Step 5: Export to Excel

```bash
python3 scripts/export_from_database.py
```

This exports real data from the database to Excel.

## Step 6: Update Web App

The web app (`company_app.py`) can be updated to read from the database instead of Excel:

```python
# In company_app.py, replace load_company_data() with:
def load_company_data():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM companies WHERE year_established >= 2021')
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return data
```

## Database Schema

The database includes:

- **companies** table: All company information
- **data_sources** table: Track data sources
- **import_log** table: Track data imports

## Legal and Ethical Considerations

1. **Terms of Service:** Always check and comply with ToS
2. **Rate Limiting:** Don't overload servers
3. **Data Privacy:** Respect privacy laws (GDPI, CCPA)
4. **Copyright:** Some data may be copyrighted
5. **Commercial Use:** Check if commercial use is allowed

## Recommended Approach

1. **Start with public APIs** (data.mass.gov, Census)
2. **Request API access** for official registries
3. **Use web scraping** only if allowed and with proper rate limiting
4. **Consider commercial providers** for comprehensive data

## Next Steps

1. Run `database_setup.py` to create the database
2. Explore data.mass.gov for available datasets
3. Register for free API keys (Census, SBA)
4. Update `collect_real_data.py` with real endpoints
5. Collect and validate real data
6. Export to Excel or use database directly

## Support

For questions about:
- **MA Business Registry:** Contact MA Secretary of State
- **Census Data:** https://www.census.gov/data/developers.html
- **SBA Data:** https://www.sba.gov/about-sba/open-government/data-sources

