# Massachusetts Small Business Research & Visualization

A comprehensive data syndication and visualization platform for analyzing small business data in Massachusetts. This platform aggregates data from multiple sources, performs statistical analysis, and provides interactive web visualizations.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 2. Collect and Analyze Data
```bash
python3 scripts/data_processing/collect_data.py
python3 scripts/data_processing/analyze_data.py
```

### 3. Run Web Applications

**Aggregated Data Dashboard:**
```bash
python3 app.py
# Open http://localhost:5000
```

**Company-Level Data Dashboard:**
```bash
python3 company_app.py
# Open http://localhost:5001
```

## 📁 Project Structure

```
ma_small_business_research/
├── app.py                          # Flask app for aggregated data
├── company_app.py                  # Flask app for company-level data
├── database_setup.py               # Database initialization
├── requirements.txt                # Python dependencies
├── results.html                    # Standalone HTML dashboard
│
├── docs/                           # Documentation
│   ├── GET_REAL_DATA.md           # Guide to obtaining real data
│   ├── HOW_TO_GET_REAL_DATA.md    # Step-by-step instructions
│   ├── QUICK_START_REAL_DATA.md   # Quick start for real data
│   └── REAL_DATA_GUIDE.md         # Comprehensive real data guide
│
├── scripts/
│   ├── database_setup.py          # Database schema setup
│   │
│   ├── data_processing/           # Data collection & analysis
│   │   ├── collect_data.py        # Collect from multiple sources
│   │   └── analyze_data.py        # Analyze and aggregate data
│   │
│   ├── export/                    # Data export & generation
│   │   ├── generate_company_data.py  # Generate company records
│   │   ├── export_to_excel.py        # Export aggregated data
│   │   ├── import_real_data.py       # Import real data from CSV/Excel
│   │   └── export_from_database.py  # Export real data to Excel
│   │
│   └── real_data/                 # Real data collection
│       ├── collect_real_data.py   # Collect from real APIs
│       ├── fetch_real_companies.py # Fetch from OpenCorporates
│       ├── download_ma_business_data.py # Download from data.mass.gov
│       └── get_real_ma_companies.py    # Get real MA companies
│
├── data/
│   ├── raw/                       # Raw data from sources
│   ├── processed/                 # Processed and aggregated data
│   └── real_downloads/            # Downloaded real data files
│
├── static/                         # Web app static files
│   ├── css/
│   │   ├── style.css              # Main dashboard styles
│   │   └── company_dashboard.css  # Company dashboard styles
│   └── js/
│       ├── app.js                 # Main dashboard JavaScript
│       └── company_dashboard.js   # Company dashboard JavaScript
│
└── templates/                      # HTML templates
    ├── index.html                 # Aggregated data dashboard
    └── company_dashboard.html     # Company-level dashboard
```

## 📊 Features

### Data Collection
- **Multi-source Aggregation**: Collects from Massachusetts Data Hub, SBA, Census, and regional sources
- **Real Data Support**: Framework for importing real company data from CSV/Excel
- **Database Storage**: SQLite database for structured data storage

### Data Analysis
- Industry-level analysis
- Regional (county-level) analysis
- Business metrics aggregation
- Growth trend calculation

### Visualization
- **Interactive Dashboards**: Two web applications
  - Aggregated metrics dashboard
  - Individual company exploration dashboard
- **Charts & Graphs**: Interactive Plotly visualizations
- **Data Tables**: Sortable, filterable tables
- **Standalone HTML**: `results.html` for offline viewing

### Export Options
- Excel spreadsheets with multiple sheets
- CSV export
- Database export
- HTML reports

## 🔧 Usage

### Generate Sample Data (Synthetic)
```bash
# Generate synthetic company data for demonstration
python3 scripts/export/generate_company_data.py

# Export aggregated data to Excel
python3 scripts/export/export_to_excel.py
```

### Work with Real Data
```bash
# 1. Set up database
python3 scripts/database_setup.py

# 2. Import real data from CSV/Excel
python3 scripts/export/import_real_data.py your_data.csv

# 3. Export to Excel
python3 scripts/export/export_from_database.py
```

See `docs/HOW_TO_GET_REAL_DATA.md` for detailed instructions on obtaining real Massachusetts business data.

## 📚 Documentation

- **`docs/HOW_TO_GET_REAL_DATA.md`** - Complete guide to getting real data
- **`docs/QUICK_START_REAL_DATA.md`** - Quick start for real data
- **`docs/REAL_DATA_GUIDE.md`** - Comprehensive real data guide
- **`docs/GET_REAL_DATA.md`** - Data source information

## ⚠️ Important Notes

### Sample Data
The default generated data (`scripts/export/generate_company_data.py`) contains **SYNTHETIC/SAMPLE data** for demonstration purposes:
- Company names are algorithmically generated
- Websites and LinkedIn URLs are placeholders (not real)
- Use as a template/structure for real data integration

### Real Data Sources
To get real Massachusetts business data:
1. **Massachusetts Open Data Portal** (data.mass.gov) - Free, public
2. **U.S. Census Bureau API** - Free, requires registration
3. **SBA API** - Free, requires registration
4. **MA Secretary of State** - Contact for bulk data access
5. **Commercial Providers** - Data Axle, ZoomInfo, etc.

See `docs/HOW_TO_GET_REAL_DATA.md` for complete instructions.

## 🛠️ Development

### Scripts Overview

**Data Processing:**
- `scripts/data_processing/collect_data.py` - Collect from multiple sources
- `scripts/data_processing/analyze_data.py` - Analyze and aggregate

**Export & Generation:**
- `scripts/export/generate_company_data.py` - Generate company records
- `scripts/export/export_to_excel.py` - Export aggregated data
- `scripts/export/import_real_data.py` - Import real data
- `scripts/export/export_from_database.py` - Export from database

**Real Data Collection:**
- `scripts/real_data/collect_real_data.py` - Collect from real APIs
- `scripts/real_data/fetch_real_companies.py` - Fetch from OpenCorporates
- `scripts/real_data/download_ma_business_data.py` - Download from data.mass.gov

## 📝 License

This project is for research and analysis purposes.

## 🤝 Contributing

Feel free to submit issues or pull requests for improvements.

## 📧 Contact

For questions about Massachusetts business data:
- **MA Secretary of State**: cis@sec.state.ma.us
- **Data Portal**: https://data.mass.gov
