"""
Export real company data from database to Excel.
"""
import sqlite3
from pathlib import Path
from datetime import datetime

# Try to import openpyxl
try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False
    print("Error: openpyxl is required. Install with: pip3 install openpyxl")

BASE_DIR = Path(__file__).parent.parent.parent
DB_FILE = BASE_DIR / "ma_companies.db"
OUTPUT_DIR = BASE_DIR

def export_to_excel():
    """Export company data from database to Excel."""
    if not HAS_OPENPYXL:
        print("Error: openpyxl is required. Install with: pip3 install openpyxl")
        return
    
    if not DB_FILE.exists():
        print(f"Error: Database not found at {DB_FILE}")
        print("Please run database_setup.py and collect_real_data.py first")
        return
    
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Get all companies
    cursor.execute('''
        SELECT * FROM companies 
        WHERE year_established >= 2021 
        ORDER BY company_name
    ''')
    
    companies = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    if not companies:
        print("No companies found in database.")
        print("Please collect real data first using collect_real_data.py")
        return
    
    # Create Excel file
    wb = Workbook()
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    
    ws = wb.create_sheet("Company Data", 0)
    
    # Define styles
    header_fill = PatternFill(start_color="667eea", end_color="667eea", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    title_font = Font(bold=True, size=14, color="667eea")
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    center_align = Alignment(horizontal='center', vertical='center')
    
    # Title
    ws['A1'] = "Massachusetts Small Business - REAL Company Data"
    ws['A1'].font = title_font
    ws.merge_cells('A1:M1')
    
    # Headers
    headers = [
        'Company Name', 'Industry', 'County', 'City', 'Business Type',
        'Year Established', 'Number of Employees', 'Annual Revenue',
        'Status', 'Website', 'LinkedIn', 'Data Source', 'Data Source Link'
    ]
    
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_align
        cell.border = border
    
    # Data rows
    for row_idx, company in enumerate(companies, 4):
        ws.cell(row=row_idx, column=1).value = company.get('company_name', '')
        ws.cell(row=row_idx, column=2).value = company.get('industry', '')
        ws.cell(row=row_idx, column=3).value = company.get('county', '')
        ws.cell(row=row_idx, column=4).value = company.get('city', '')
        ws.cell(row=row_idx, column=5).value = company.get('business_type', '')
        
        year = company.get('year_established')
        ws.cell(row=row_idx, column=6).value = year
        ws.cell(row=row_idx, column=6).number_format = '#,##0'
        
        employees = company.get('number_of_employees')
        ws.cell(row=row_idx, column=7).value = employees
        ws.cell(row=row_idx, column=7).number_format = '#,##0'
        
        revenue = company.get('annual_revenue')
        ws.cell(row=row_idx, column=8).value = revenue
        ws.cell(row=row_idx, column=8).number_format = '$#,##0'
        
        ws.cell(row=row_idx, column=9).value = company.get('status', 'Active')
        
        # Website hyperlink
        website = company.get('website')
        website_cell = ws.cell(row=row_idx, column=10)
        if website:
            website_cell.hyperlink = website
            website_cell.value = website
            website_cell.font = Font(color="0000FF", underline="single")
        
        # LinkedIn hyperlink
        linkedin = company.get('linkedin')
        linkedin_cell = ws.cell(row=row_idx, column=11)
        if linkedin:
            linkedin_cell.hyperlink = linkedin
            linkedin_cell.value = linkedin
            linkedin_cell.font = Font(color="0000FF", underline="single")
        
        ws.cell(row=row_idx, column=12).value = company.get('data_source', '')
        ws.cell(row=row_idx, column=13).value = company.get('data_source_link', '')
        
        # Apply borders
        for col in range(1, len(headers) + 1):
            ws.cell(row=row_idx, column=col).border = border
    
    # Auto-adjust column widths
    for col in range(1, len(headers) + 1):
        column = get_column_letter(col)
        max_length = 0
        for cell in ws[column]:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column].width = adjusted_width
    
    # Freeze header row
    ws.freeze_panes = 'A4'
    
    # Save file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = OUTPUT_DIR / f"ma_companies_real_data_{timestamp}.xlsx"
    fixed_filename = OUTPUT_DIR / "ma_companies_real_data.xlsx"
    
    wb.save(filename)
    wb.save(fixed_filename)
    
    print(f"✓ Excel file created: {fixed_filename.name}")
    print(f"  Total companies: {len(companies)}")
    print(f"  Location: {filename.parent.absolute()}")
    
    return filename, fixed_filename

if __name__ == "__main__":
    print("=" * 60)
    print("Exporting REAL Company Data from Database")
    print("=" * 60)
    export_to_excel()
    print("=" * 60)

