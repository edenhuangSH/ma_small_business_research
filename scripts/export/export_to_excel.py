"""
Export processed data to Excel spreadsheet.
"""
import json
from pathlib import Path
from datetime import datetime

# Try to import openpyxl, fall back to basic CSV if not available
try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False
    print("Warning: openpyxl not installed. Install it with: pip3 install openpyxl")
    print("Creating CSV files instead...")

BASE_DIR = Path(__file__).parent.parent.parent
DATA_PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR

def load_processed_data():
    """Load all processed data."""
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

def format_number(num):
    """Format large numbers for display."""
    if isinstance(num, (int, float)):
        if num >= 1000000000:
            return f"{num / 1000000000:.2f}B"
        elif num >= 1000000:
            return f"{num / 1000000:.2f}M"
        elif num >= 1000:
            return f"{num / 1000:.2f}K"
    return str(num)

def create_excel_with_openpyxl(data):
    """Create Excel file using openpyxl."""
    wb = Workbook()
    
    # Remove default sheet
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    
    # Define styles
    header_fill = PatternFill(start_color="667eea", end_color="667eea", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    title_font = Font(bold=True, size=14, color="667eea")
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    center_align = Alignment(horizontal='center', vertical='center')
    
    # Sheet 1: Summary Metrics
    ws_summary = wb.create_sheet("Summary Metrics", 0)
    ws_summary['A1'] = "Massachusetts Small Business Research - Summary Metrics"
    ws_summary['A1'].font = title_font
    ws_summary.merge_cells('A1:B1')
    
    row = 3
    if 'aggregated_metrics' in data:
        metrics = data['aggregated_metrics']
        ws_summary['A3'] = "Metric"
        ws_summary['B3'] = "Value"
        ws_summary['A3'].fill = header_fill
        ws_summary['A3'].font = header_font
        ws_summary['B3'].fill = header_fill
        ws_summary['B3'].font = header_font
        
        row = 4
        metric_labels = {
            'total_small_businesses': 'Total Small Businesses',
            'total_employment': 'Total Employment',
            'total_revenue': 'Total Revenue ($)',
            'average_employees_per_business': 'Average Employees per Business',
            'average_revenue_per_business': 'Average Revenue per Business ($)'
        }
        
        for key, label in metric_labels.items():
            if key in metrics:
                ws_summary[f'A{row}'] = label
                value = metrics[key]
                if 'revenue' in key.lower() or 'revenue' in label.lower():
                    ws_summary[f'B{row}'] = value
                    ws_summary[f'B{row}'].number_format = '$#,##0'
                elif 'employment' in key.lower() or 'employees' in key.lower():
                    ws_summary[f'B{row}'] = value
                    ws_summary[f'B{row}'].number_format = '#,##0'
                else:
                    ws_summary[f'B{row}'] = value
                    ws_summary[f'B{row}'].number_format = '#,##0'
                row += 1
    
    # Sheet 2: Industry Analysis
    if 'industry_analysis' in data and data['industry_analysis']:
        ws_industry = wb.create_sheet("Industry Analysis")
        ws_industry['A1'] = "Massachusetts Small Business - Industry Analysis"
        ws_industry['A1'].font = title_font
        ws_industry.merge_cells('A1:F1')
        
        headers = ['Industry', 'Business Count', 'Employment', 'Revenue ($)', 
                  'Avg Employees/Business', 'Avg Revenue/Business ($)']
        
        for col, header in enumerate(headers, 1):
            cell = ws_industry.cell(row=3, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
            cell.border = border
        
        row = 4
        for industry in data['industry_analysis']:
            ws_industry[f'A{row}'] = industry.get('industry', '')
            ws_industry[f'B{row}'] = industry.get('business_count', 0)
            ws_industry[f'B{row}'].number_format = '#,##0'
            ws_industry[f'C{row}'] = industry.get('employment', 0)
            ws_industry[f'C{row}'].number_format = '#,##0'
            ws_industry[f'D{row}'] = industry.get('revenue', 0)
            ws_industry[f'D{row}'].number_format = '$#,##0'
            ws_industry[f'E{row}'] = industry.get('avg_employees_per_business', 0)
            ws_industry[f'E{row}'].number_format = '#,##0.0'
            ws_industry[f'F{row}'] = industry.get('avg_revenue_per_business', 0)
            ws_industry[f'F{row}'].number_format = '$#,##0'
            
            for col in range(1, 7):
                ws_industry.cell(row=row, column=col).border = border
            row += 1
        
        # Auto-adjust column widths
        for col in range(1, 7):
            ws_industry.column_dimensions[get_column_letter(col)].width = 20
    
    # Sheet 3: Regional Analysis
    if 'regional_analysis' in data and data['regional_analysis']:
        ws_region = wb.create_sheet("Regional Analysis")
        ws_region['A1'] = "Massachusetts Small Business - Regional Analysis"
        ws_region['A1'].font = title_font
        ws_region.merge_cells('A1:F1')
        
        headers = ['County', 'Small Businesses', 'Employment', 'Revenue ($)',
                  'Avg Employees/Business', 'Avg Revenue/Business ($)']
        
        for col, header in enumerate(headers, 1):
            cell = ws_region.cell(row=3, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
            cell.border = border
        
        row = 4
        for region in data['regional_analysis']:
            ws_region[f'A{row}'] = region.get('county', '')
            ws_region[f'B{row}'] = region.get('small_businesses', 0)
            ws_region[f'B{row}'].number_format = '#,##0'
            ws_region[f'C{row}'] = region.get('employment', 0)
            ws_region[f'C{row}'].number_format = '#,##0'
            ws_region[f'D{row}'] = region.get('revenue', 0)
            ws_region[f'D{row}'].number_format = '$#,##0'
            ws_region[f'E{row}'] = region.get('avg_employees_per_business', 0)
            ws_region[f'E{row}'].number_format = '#,##0.0'
            ws_region[f'F{row}'] = region.get('avg_revenue_per_business', 0)
            ws_region[f'F{row}'].number_format = '$#,##0'
            
            for col in range(1, 7):
                ws_region.cell(row=row, column=col).border = border
            row += 1
        
        # Auto-adjust column widths
        for col in range(1, 7):
            ws_region.column_dimensions[get_column_letter(col)].width = 20
    
    # Sheet 4: Trends
    if 'trends' in data:
        ws_trends = wb.create_sheet("Growth Trends")
        ws_trends['A1'] = "Massachusetts Small Business - Growth Trends"
        ws_trends['A1'].font = title_font
        ws_trends.merge_cells('A1:B1')
        
        row = 3
        trends = data['trends']
        
        ws_trends['A3'] = "Metric"
        ws_trends['B3'] = "Value"
        ws_trends['A3'].fill = header_fill
        ws_trends['A3'].font = header_font
        ws_trends['B3'].fill = header_fill
        ws_trends['B3'].font = header_font
        
        row = 4
        if 'business_growth_rate' in trends:
            ws_trends[f'A{row}'] = "Business Growth Rate"
            ws_trends[f'B{row}'] = trends['business_growth_rate']
            ws_trends[f'B{row}'].number_format = '0.00%'
            row += 1
        
        if 'employment_growth_rate' in trends:
            ws_trends[f'A{row}'] = "Employment Growth Rate"
            ws_trends[f'B{row}'] = trends['employment_growth_rate']
            ws_trends[f'B{row}'].number_format = '0.00%'
            row += 1
        
        if 'revenue_growth_rate' in trends:
            ws_trends[f'A{row}'] = "Revenue Growth Rate"
            ws_trends[f'B{row}'] = trends['revenue_growth_rate']
            ws_trends[f'B{row}'].number_format = '0.00%'
            row += 1
        
        row += 1
        if 'top_growing_industries' in trends:
            ws_trends[f'A{row}'] = "Top Growing Industries"
            ws_trends[f'A{row}'].font = Font(bold=True)
            row += 1
            for i, industry in enumerate(trends['top_growing_industries'], 1):
                ws_trends[f'A{row}'] = f"{i}. {industry}"
                row += 1
        
        row += 1
        if 'top_growing_regions' in trends:
            ws_trends[f'A{row}'] = "Top Growing Regions"
            ws_trends[f'A{row}'].font = Font(bold=True)
            row += 1
            for i, region in enumerate(trends['top_growing_regions'], 1):
                ws_trends[f'A{row}'] = f"{i}. {region}"
                row += 1
    
    # Save the workbook with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = OUTPUT_DIR / f"ma_small_business_data_{timestamp}.xlsx"
    wb.save(filename)
    
    # Also save with a fixed name for easy access
    fixed_filename = OUTPUT_DIR / "ma_small_business_data.xlsx"
    wb.save(fixed_filename)
    
    return filename, fixed_filename

def create_csv_files(data):
    """Create CSV files as fallback if openpyxl is not available."""
    import csv
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    files_created = []
    
    # Summary metrics
    if 'aggregated_metrics' in data:
        filename = OUTPUT_DIR / f"summary_metrics_{timestamp}.csv"
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Metric', 'Value'])
            metrics = data['aggregated_metrics']
            for key, value in metrics.items():
                writer.writerow([key.replace('_', ' ').title(), value])
        files_created.append(filename)
    
    # Industry analysis
    if 'industry_analysis' in data and data['industry_analysis']:
        filename = OUTPUT_DIR / f"industry_analysis_{timestamp}.csv"
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Industry', 'Business Count', 'Employment', 'Revenue', 
                           'Avg Employees/Business', 'Avg Revenue/Business'])
            for industry in data['industry_analysis']:
                writer.writerow([
                    industry.get('industry', ''),
                    industry.get('business_count', 0),
                    industry.get('employment', 0),
                    industry.get('revenue', 0),
                    industry.get('avg_employees_per_business', 0),
                    industry.get('avg_revenue_per_business', 0)
                ])
        files_created.append(filename)
    
    # Regional analysis
    if 'regional_analysis' in data and data['regional_analysis']:
        filename = OUTPUT_DIR / f"regional_analysis_{timestamp}.csv"
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['County', 'Small Businesses', 'Employment', 'Revenue',
                           'Avg Employees/Business', 'Avg Revenue/Business'])
            for region in data['regional_analysis']:
                writer.writerow([
                    region.get('county', ''),
                    region.get('small_businesses', 0),
                    region.get('employment', 0),
                    region.get('revenue', 0),
                    region.get('avg_employees_per_business', 0),
                    region.get('avg_revenue_per_business', 0)
                ])
        files_created.append(filename)
    
    return files_created

def main():
    """Main function to export data to Excel."""
    print("=" * 60)
    print("Exporting processed data to Excel...")
    print("=" * 60)
    
    # Load processed data
    data = load_processed_data()
    
    if not data:
        print("Error: No processed data found. Please run analyze_data.py first.")
        return
    
    # Create Excel file
    if HAS_OPENPYXL:
        try:
            filename, fixed_filename = create_excel_with_openpyxl(data)
            print(f"✓ Excel file created successfully:")
            print(f"  - Timestamped: {filename.name}")
            print(f"  - Fixed name: {fixed_filename.name}")
            print(f"  Location: {filename.parent.absolute()}")
        except Exception as e:
            print(f"Error creating Excel file: {str(e)}")
            print("Falling back to CSV files...")
            files = create_csv_files(data)
            for f in files:
                print(f"✓ CSV file created: {f}")
    else:
        files = create_csv_files(data)
        print("Created CSV files (install openpyxl for Excel format):")
        for f in files:
            print(f"  ✓ {f}")
    
    print("=" * 60)
    print("Export completed!")
    print("=" * 60)

if __name__ == "__main__":
    main()

