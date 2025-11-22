"""
Flask web application for visualizing Massachusetts small business data.
"""
from flask import Flask, render_template, jsonify
from flask_cors import CORS
import json
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Base paths
BASE_DIR = Path(__file__).parent
DATA_PROCESSED_DIR = BASE_DIR / "data" / "processed"

def load_processed_data():
    """Load processed data from JSON files."""
    data = {}
    
    files = {
        'aggregated_metrics': 'aggregated_metrics.json',
        'industry_analysis': 'industry_analysis.json',
        'regional_analysis': 'regional_analysis.json',
        'trends': 'trends.json',
        'summary_report': 'summary_report.json'
    }
    
    for key, filename in files.items():
        file_path = DATA_PROCESSED_DIR / filename
        if file_path.exists():
            with open(file_path, 'r') as f:
                data[key] = json.load(f)
    
    return data

@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

@app.route('/api/data/summary')
def get_summary():
    """Get summary data."""
    data = load_processed_data()
    return jsonify(data.get('summary_report', {}))

@app.route('/api/data/metrics')
def get_metrics():
    """Get aggregated metrics."""
    data = load_processed_data()
    return jsonify(data.get('aggregated_metrics', {}))

@app.route('/api/data/industries')
def get_industries():
    """Get industry analysis data."""
    data = load_processed_data()
    return jsonify(data.get('industry_analysis', []))

@app.route('/api/data/regions')
def get_regions():
    """Get regional analysis data."""
    data = load_processed_data()
    return jsonify(data.get('regional_analysis', []))

@app.route('/api/data/trends')
def get_trends():
    """Get trends data."""
    data = load_processed_data()
    return jsonify(data.get('trends', {}))

@app.route('/api/data/all')
def get_all_data():
    """Get all processed data."""
    data = load_processed_data()
    return jsonify(data)

if __name__ == '__main__':
    # Ensure data is collected and analyzed before starting
    import subprocess
    import sys
    
    print("Checking for data...")
    if not (DATA_PROCESSED_DIR / "complete_analysis.json").exists():
        print("Data not found. Running data collection and analysis...")
        subprocess.run([sys.executable, str(BASE_DIR / "scripts" / "data_processing" / "collect_data.py")])
        subprocess.run([sys.executable, str(BASE_DIR / "scripts" / "data_processing" / "analyze_data.py")])
    
    print("Starting Flask application...")
    app.run(debug=True, host='0.0.0.0', port=5000)

