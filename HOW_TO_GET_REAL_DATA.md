# How to Get REAL Massachusetts Business Data (2021-2025)

## Current Situation

✅ **What's Ready:**
- Database structure (`ma_companies.db`)
- Import scripts (`scripts/import_real_data.py`)
- Export scripts (`scripts/export_from_database.py`)
- All infrastructure is set up

⚠️ **What's Needed:**
- Real company data file (CSV or Excel)
- Individual company records are not available via automated bulk download without API keys

## Why Automated Download is Limited

Most public sources require:
1. **API Registration** (free but takes a few minutes)
2. **Manual Download** (browse and download CSV/Excel files)
3. **Direct Contact** (request bulk data from official sources)

## FASTEST Way to Get Real Data

### Option 1: Massachusetts Open Data Portal (15 minutes)

1. **Visit:** https://data.mass.gov/browse
2. **Search for:** "business entity", "corporation", "LLC", "business filing"
3. **Browse results** and click on relevant datasets
4. **Click "Export"** or "Download" button
5. **Save** the CSV/Excel file to your project folder
6. **Import:**
   ```bash
   python3 scripts/import_real_data.py downloaded_file.csv
   ```
7. **Export to Excel:**
   ```bash
   python3 scripts/export_from_database.py
   ```

**Result:** You'll have `ma_companies_real_data.xlsx` with real data!

### Option 2: Contact MA Secretary of State (Most Complete)

**Email:** cis@sec.state.ma.us  
**Phone:** (617) 727-9640

**What to ask:**
> "I need bulk business entity data for Massachusetts small businesses formed between 2021-2025. Can you provide this as a CSV or Excel file?"

They may:
- Provide the data directly
- Give you access to a download portal
- Provide instructions for bulk data access

### Option 3: Use Free API (30 minutes setup)

**OpenCorporates API** (Free tier: 500 requests/day)

1. **Register:** https://opencorporates.com/api_accounts/new
2. **Get API token**
3. **Edit:** `scripts/fetch_real_companies.py`
   - Add your token: `api_token = 'your_token_here'`
4. **Run:**
   ```bash
   python3 scripts/fetch_real_companies.py
   python3 scripts/export_from_database.py
   ```

### Option 4: Boston Business Certificates (If focusing on Boston)

1. **Visit:** https://data.boston.gov/dataset
2. **Search:** "business certificates"
3. **Download** CSV file
4. **Import:**
   ```bash
   python3 scripts/import_real_data.py boston_businesses.csv
   python3 scripts/export_from_database.py
   ```

## Once You Have Data

### Step 1: Import
```bash
python3 scripts/import_real_data.py your_real_data.csv
```

The script automatically:
- Maps common column names
- Filters for 2021-2025 companies
- Handles data cleaning
- Saves to database

### Step 2: Export to Excel
```bash
python3 scripts/export_from_database.py
```

**Output:** `ma_companies_real_data.xlsx`

### Step 3: Use Your Data
- Open the Excel file
- Use in your web app (`python3 company_app.py`)
- Analyze and visualize

## Column Mapping

The import script recognizes these column names:

| Database Column | CSV/Excel Column Names |
|----------------|------------------------|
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

## Recommended Approach

**For fastest results:** Use Option 1 (data.mass.gov manual download)
- Takes ~15 minutes
- No registration needed
- Real, official data
- Direct download

**For most complete data:** Use Option 2 (Contact MA Secretary of State)
- Most comprehensive
- Official registry data
- May take a few days for response

## Summary

✅ **System is ready** - just needs real data  
📥 **Get data** from one of the options above  
📊 **Import & Export** using the scripts  
🎉 **You'll have** `ma_companies_real_data.xlsx` with real MA businesses!

The infrastructure is 100% ready. You just need to obtain the data file from one of these sources.

