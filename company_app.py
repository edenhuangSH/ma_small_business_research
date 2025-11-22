"""
Flask web application for exploring individual company/LLC data.
"""
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import json
from pathlib import Path
from datetime import datetime

# Try to import pandas and openpyxl for Excel reading
try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False
    print("Warning: pandas not installed. Install with: pip3 install pandas openpyxl")

app = Flask(__name__)
CORS(app)

# Base paths
BASE_DIR = Path(__file__).parent
EXCEL_FILE = BASE_DIR / "ma_companies_data.xlsx"

def load_company_data():
    """Load company data from Excel file."""
    if not HAS_PANDAS:
        return None
    
    if not EXCEL_FILE.exists():
        return None
    
    try:
        # Read Excel file - skip first 2 rows (title and empty row), use row 2 as header
        df = pd.read_excel(EXCEL_FILE, sheet_name='Company Data', header=2)
        # Clean column names (remove any extra whitespace)
        df.columns = df.columns.str.strip()
        # Convert to dictionary format
        data = df.to_dict('records')
        # Replace NaN with None for JSON serialization
        for record in data:
            for key, value in record.items():
                if pd.isna(value):
                    record[key] = None
        return data
    except Exception as e:
        print(f"Error loading Excel file: {str(e)}")
        return None

def get_summary_stats(data):
    """Calculate summary statistics."""
    if not data:
        return {}
    
    df = pd.DataFrame(data)
    
    stats = {
        'total_companies': len(df),
        'total_employees': int(df['Number of Employees'].sum()) if 'Number of Employees' in df.columns else 0,
        'total_revenue': int(df['Annual Revenue'].sum()) if 'Annual Revenue' in df.columns else 0,
        'avg_employees': float(df['Number of Employees'].mean()) if 'Number of Employees' in df.columns else 0,
        'avg_revenue': float(df['Annual Revenue'].mean()) if 'Annual Revenue' in df.columns else 0,
        'industries': df['Industry'].nunique() if 'Industry' in df.columns else 0,
        'counties': df['County'].nunique() if 'County' in df.columns else 0,
        'years': sorted(df['Year Established'].unique().tolist()) if 'Year Established' in df.columns else []
    }
    
    return stats

@app.route('/')
def index():
    """Main page."""
    return render_template('company_dashboard.html')

@app.route('/api/companies')
def get_companies():
    """Get company data with optional filtering."""
    data = load_company_data()
    
    if not data:
        return jsonify({'error': 'No data available. Please generate company data first.'}), 404
    
    # Get query parameters for filtering
    industry = request.args.get('industry')
    county = request.args.get('county')
    year = request.args.get('year')
    search = request.args.get('search', '').lower()
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 50))
    
    # Filter data
    filtered_data = data
    
    if industry:
        filtered_data = [c for c in filtered_data if c.get('Industry', '').lower() == industry.lower()]
    
    if county:
        filtered_data = [c for c in filtered_data if c.get('County', '').lower() == county.lower()]
    
    if year:
        try:
            year_int = int(year)
            filtered_data = [c for c in filtered_data if c.get('Year Established') == year_int]
        except:
            pass
    
    if search and search.strip():
        search_lower = search.lower().strip()
        def matches_search(company):
            company_name = str(company.get('Company Name', '') or '').lower()
            city = str(company.get('City', '') or '').lower()
            return search_lower in company_name or search_lower in city
        
        filtered_data = [c for c in filtered_data if matches_search(c)]
    
    # Pagination
    total = len(filtered_data)
    start = (page - 1) * per_page
    end = start + per_page
    paginated_data = filtered_data[start:end]
    
    return jsonify({
        'data': paginated_data,
        'total': total,
        'page': page,
        'per_page': per_page,
        'pages': (total + per_page - 1) // per_page
    })

@app.route('/api/summary')
def get_summary():
    """Get summary statistics."""
    data = load_company_data()
    
    if not data:
        return jsonify({'error': 'No data available'}), 404
    
    stats = get_summary_stats(data)
    return jsonify(stats)

@app.route('/api/filters')
def get_filters():
    """Get available filter options."""
    data = load_company_data()
    
    if not data:
        return jsonify({'error': 'No data available'}), 404
    
    df = pd.DataFrame(data)
    
    filters = {
        'industries': sorted(df['Industry'].unique().tolist()) if 'Industry' in df.columns else [],
        'counties': sorted(df['County'].unique().tolist()) if 'County' in df.columns else [],
        'years': sorted(df['Year Established'].unique().tolist()) if 'Year Established' in df.columns else [],
        'business_types': sorted(df['Business Type'].unique().tolist()) if 'Business Type' in df.columns else []
    }
    
    return jsonify(filters)

@app.route('/api/analytics')
def get_analytics():
    """Get analytics data for visualizations."""
    data = load_company_data()
    
    if not data:
        return jsonify({'error': 'No data available'}), 404
    
    df = pd.DataFrame(data)
    
    # Industry distribution
    industry_dist = df.groupby('Industry').agg({
        'Company Name': 'count',
        'Number of Employees': 'sum',
        'Annual Revenue': 'sum'
    }).reset_index()
    industry_dist.columns = ['Industry', 'Count', 'Total Employees', 'Total Revenue']
    industry_dist = industry_dist.to_dict('records')
    
    # County distribution
    county_dist = df.groupby('County').agg({
        'Company Name': 'count',
        'Number of Employees': 'sum',
        'Annual Revenue': 'sum'
    }).reset_index()
    county_dist.columns = ['County', 'Count', 'Total Employees', 'Total Revenue']
    county_dist = county_dist.to_dict('records')
    
    # Year distribution
    year_dist = df.groupby('Year Established').agg({
        'Company Name': 'count',
        'Number of Employees': 'sum',
        'Annual Revenue': 'sum'
    }).reset_index()
    year_dist.columns = ['Year', 'Count', 'Total Employees', 'Total Revenue']
    year_dist = year_dist.to_dict('records')
    
    # Top companies by revenue
    top_companies = df.nlargest(20, 'Annual Revenue')[['Company Name', 'Industry', 'County', 'Annual Revenue', 'Number of Employees']].to_dict('records')
    
    return jsonify({
        'industry_distribution': industry_dist,
        'county_distribution': county_dist,
        'year_distribution': year_dist,
        'top_companies': top_companies
    })

if __name__ == '__main__':
    # Check if data exists
    if not EXCEL_FILE.exists():
        print("Warning: ma_companies_data.xlsx not found.")
        print("Please run: python3 scripts/generate_company_data.py")
    
    print("Starting Company Data Web Application...")
    print("Open your browser to: http://localhost:5001")
    app.run(debug=True, host='0.0.0.0', port=5001)

