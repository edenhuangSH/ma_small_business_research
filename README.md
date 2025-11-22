# Massachusetts Small Business Research & Visualization

A comprehensive data syndication and visualization platform for analyzing small business data in Massachusetts.

## Features

- **Multi-source Data Aggregation**: Collects data from multiple sources including:
  - Massachusetts Data Hub
  - U.S. Small Business Administration (SBA)
  - Public datasets and APIs
  
- **Data Analysis**: Performs statistical analysis and trend identification

- **Interactive Web Visualization**: Modern web app with interactive charts and graphs

## Setup

1. Install dependencies:
```bash
pip3 install -r requirements.txt
```

Or install minimal dependencies:
```bash
pip3 install flask flask-cors requests beautifulsoup4 python-dotenv
```

2. Collect and analyze data:
```bash
python3 scripts/collect_data.py
python3 scripts/analyze_data.py
```

3. Generate individual company/LLC data (for detailed analysis):
```bash
python3 scripts/generate_company_data.py
```
This creates an Excel file with one row per company, including:
- Company Name, Industry, County, City
- Business Type, Year Established
- Number of Employees, Annual Revenue
- Status, Website, LinkedIn

**⚠️ IMPORTANT: This dataset contains SYNTHETIC/SAMPLE data for demonstration purposes.**
- Company names, websites, and LinkedIn URLs are algorithmically generated
- These are NOT real companies or real websites
- Use this as a template/structure for real data integration

4. Export aggregated data to Excel (optional):
```bash
python3 scripts/export_to_excel.py
```
This will create an Excel file with multiple sheets containing all processed data.

5. Run the web apps:

**Aggregated Data Dashboard:**
```bash
python3 app.py
```
Open your browser to `http://localhost:5000`

**Company-Level Data Dashboard:**
```bash
python3 company_app.py
```
Open your browser to `http://localhost:5001`

Or use the convenience script for aggregated data:
```bash
./run.sh
```

## Export Options

- **Company-Level Data**: Run `python3 scripts/generate_company_data.py` to create an Excel file with individual company records (one row per company). This is ideal for:
  - Detailed analysis and filtering
  - Creating pivot tables
  - Building custom visualizations
  - Data exploration and discovery
  
  The file includes: `ma_companies_data.xlsx` with columns:
  - Company Name, Industry, County, City
  - Business Type, Year Established, Status
  - Number of Employees, Annual Revenue

- **Aggregated Data Export**: Run `python3 scripts/export_to_excel.py` to create a formatted Excel spreadsheet with multiple sheets:
  - Summary Metrics
  - Industry Analysis
  - Regional Analysis
  - Growth Trends

- **HTML Results**: Open `results.html` in your browser for a standalone visualization dashboard.

- **Company Dashboard Web App**: Run `python3 company_app.py` to launch an interactive web application for exploring individual company data with:
  - Search and filter capabilities
  - Interactive charts and visualizations
  - Paginated data table
  - Real-time filtering by industry, county, year
  - Clickable data source links

## Data Sources

The application aggregates data from multiple sources:
- **Massachusetts Data Hub**: State business registrations and economic indicators
- **U.S. Small Business Administration (SBA)**: Small business profiles and loan data
- **Census Data**: Business counts, employment, and revenue by industry
- **Regional Data**: County-level business statistics

⚠️ **IMPORTANT:** The current implementation includes **SYNTHETIC/SAMPLE data** for demonstration purposes.

**To get REAL company data:**
1. See `REAL_DATA_GUIDE.md` for detailed instructions
2. Run `python3 database_setup.py` to create the database
3. Use `scripts/collect_real_data.py` to collect from real sources
4. Export with `scripts/export_from_database.py`

**Real Data Sources:**
- Massachusetts Open Data Portal (data.mass.gov) - Free, public
- U.S. Census Bureau API - Free, requires registration
- SBA API - Free, requires registration
- MA Secretary of State Business Registry - May require API access or web scraping
- Commercial data providers (Data Axle, ZoomInfo, etc.)

## Project Structure

```
├── app.py                 # Flask web application (aggregated data)
├── company_app.py         # Flask web application (company-level data)
├── scripts/
│   ├── collect_data.py        # Data collection from multiple sources
│   ├── analyze_data.py        # Data analysis and aggregation
│   ├── generate_company_data.py # Generate individual company records
│   └── export_to_excel.py     # Export aggregated data to Excel
├── data/
│   ├── raw/               # Raw data from sources
│   └── processed/         # Processed and aggregated data
├── static/
│   ├── css/               # Stylesheets
│   │   └── company_dashboard.css # Company dashboard styles
│   └── js/                # JavaScript files
│       └── company_dashboard.js  # Company dashboard scripts
└── templates/
    ├── index.html         # Main web app template
    └── company_dashboard.html   # Company dashboard template
```

