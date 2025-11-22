# Repository Structure

## Organized Structure

```
ma_small_business_research/
│
├── 📄 Core Application Files
│   ├── app.py                    # Aggregated data dashboard
│   ├── company_app.py            # Company-level data dashboard
│   ├── database_setup.py         # Database initialization
│   ├── requirements.txt           # Python dependencies
│   └── results.html              # Standalone HTML dashboard
│
├── 📁 docs/                      # All documentation
│   ├── GET_REAL_DATA.md
│   ├── HOW_TO_GET_REAL_DATA.md
│   ├── QUICK_START_REAL_DATA.md
│   ├── REAL_DATA_GUIDE.md
│   └── REPOSITORY_STRUCTURE.md
│
├── 📁 scripts/                   # All scripts organized by function
│   ├── database_setup.py         # Database schema
│   │
│   ├── data_processing/          # Data collection & analysis
│   │   ├── collect_data.py       # Collect from multiple sources
│   │   └── analyze_data.py       # Analyze and aggregate
│   │
│   ├── export/                   # Data export & generation
│   │   ├── generate_company_data.py    # Generate company records
│   │   ├── export_to_excel.py          # Export aggregated data
│   │   ├── import_real_data.py         # Import real data
│   │   └── export_from_database.py     # Export from database
│   │
│   └── real_data/                # Real data collection
│       ├── collect_real_data.py
│       ├── fetch_real_companies.py
│       ├── download_ma_business_data.py
│       └── get_real_ma_companies.py
│
├── 📁 data/                      # Data storage
│   ├── raw/                      # Raw data from sources
│   ├── processed/                # Processed data
│   └── real_downloads/           # Downloaded real data
│
├── 📁 static/                    # Web app assets
│   ├── css/
│   └── js/
│
└── 📁 templates/                 # HTML templates
    ├── index.html
    └── company_dashboard.html
```

## Script Categories

### Data Processing
- **collect_data.py**: Collects data from multiple sources
- **analyze_data.py**: Analyzes and aggregates collected data

### Export & Generation
- **generate_company_data.py**: Generates company records (synthetic)
- **export_to_excel.py**: Exports aggregated data to Excel
- **import_real_data.py**: Imports real data from CSV/Excel
- **export_from_database.py**: Exports real data from database

### Real Data Collection
- **collect_real_data.py**: Framework for collecting real data
- **fetch_real_companies.py**: Fetches from OpenCorporates API
- **download_ma_business_data.py**: Downloads from data.mass.gov
- **get_real_ma_companies.py**: Gets real MA companies

## Usage Examples

```bash
# Data processing
python3 scripts/data_processing/collect_data.py
python3 scripts/data_processing/analyze_data.py

# Export
python3 scripts/export/generate_company_data.py
python3 scripts/export/export_to_excel.py

# Real data
python3 scripts/database_setup.py
python3 scripts/export/import_real_data.py data.csv
python3 scripts/export/export_from_database.py
```

