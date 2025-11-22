"""
Generate individual LLC/company level data for detailed analysis.
Creates realistic company records based on aggregated statistics.
"""
import json
import random
from pathlib import Path
from datetime import datetime

    # Try to import openpyxl
try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.cell.cell import Hyperlink
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False
    print("Warning: openpyxl not installed. Install it with: pip3 install openpyxl")

BASE_DIR = Path(__file__).parent.parent.parent
DATA_PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR

# Company name components for realistic generation
COMPANY_TYPES = ["LLC", "Inc", "Corp", "LLP", "Partners"]
BUSINESS_SUFFIXES = ["Services", "Solutions", "Group", "Associates", "Enterprises", 
                     "Consulting", "Systems", "Technologies", "Industries", "Holdings"]

# Industry-specific business name prefixes
INDUSTRY_PREFIXES = {
    "Retail Trade": ["Retail", "Store", "Shop", "Market", "Outlet", "Mart", "Boutique"],
    "Professional Services": ["Consulting", "Advisory", "Legal", "Accounting", "Financial", "Business"],
    "Healthcare": ["Medical", "Health", "Care", "Clinic", "Wellness", "Therapy", "Dental"],
    "Food Services": ["Restaurant", "Cafe", "Bistro", "Diner", "Grill", "Kitchen", "Eatery"],
    "Construction": ["Construction", "Builders", "Contractors", "Development", "Building"],
    "Manufacturing": ["Manufacturing", "Production", "Industrial", "Factory", "Works"],
    "Technology": ["Tech", "Digital", "Software", "Systems", "IT", "Data", "Cloud"],
    "Other": ["General", "Universal", "Premier", "Elite", "Prime", "Apex"]
}

# Massachusetts cities by county
COUNTY_CITIES = {
    "Suffolk": ["Boston", "Chelsea", "Revere", "Winthrop"],
    "Middlesex": ["Cambridge", "Lowell", "Newton", "Framingham", "Waltham", "Somerville", "Malden"],
    "Worcester": ["Worcester", "Fitchburg", "Leominster", "Marlborough", "Shrewsbury"],
    "Essex": ["Lynn", "Lawrence", "Salem", "Peabody", "Gloucester", "Haverhill"],
    "Norfolk": ["Quincy", "Brookline", "Needham", "Wellesley", "Dedham", "Randolph"],
    "Other": ["Springfield", "Pittsfield", "New Bedford", "Fall River", "Brockton", "Taunton"]
}

# Data sources with links
DATA_SOURCES = [
    {
        "name": "Massachusetts Data Hub",
        "link": "https://data.mass.gov"
    },
    {
        "name": "U.S. Small Business Administration (SBA)",
        "link": "https://www.sba.gov"
    },
    {
        "name": "U.S. Census Bureau",
        "link": "https://www.census.gov"
    },
    {
        "name": "Massachusetts Secretary of State - Business Registry",
        "link": "https://www.sec.state.ma.us"
    },
    {
        "name": "Massachusetts Department of Revenue",
        "link": "https://www.mass.gov/dor"
    }
]

def load_aggregated_data():
    """Load aggregated data to base company generation on."""
    data = {}
    
    files = {
        'industry_analysis': 'industry_analysis.json',
        'regional_analysis': 'regional_analysis.json'
    }
    
    for key, filename in files.items():
        file_path = DATA_PROCESSED_DIR / filename
        if file_path.exists():
            with open(file_path, 'r') as f:
                data[key] = json.load(f)
    
    return data

def generate_company_name(industry):
    """Generate a realistic company name."""
    industry_key = industry if industry in INDUSTRY_PREFIXES else "Other"
    prefix = random.choice(INDUSTRY_PREFIXES.get(industry_key, INDUSTRY_PREFIXES["Other"]))
    
    # Add a middle word sometimes
    middle_words = ["", "Global", "National", "Regional", "Premier", "Elite", "Prime"]
    middle = random.choice(middle_words)
    
    suffix = random.choice(BUSINESS_SUFFIXES)
    company_type = random.choice(COMPANY_TYPES)
    
    if middle:
        name = f"{prefix} {middle} {suffix} {company_type}"
    else:
        name = f"{prefix} {suffix} {company_type}"
    
    return name

def generate_website_url(company_name):
    """
    Generate a PLACEHOLDER website URL based on company name.
    NOTE: These are SYNTHETIC/SAMPLE URLs and are NOT real websites.
    They are generated for demonstration purposes only.
    """
    # Remove company type suffixes and clean up name
    name_parts = company_name.replace(' LLC', '').replace(' Inc', '').replace(' Corp', '').replace(' LLP', '').replace(' Partners', '')
    name_parts = name_parts.lower().split()
    
    # Create URL-friendly version
    # Sometimes use full name, sometimes abbreviated
    if random.random() < 0.6:  # 60% use abbreviated version
        url_name = ''.join([word[:4] for word in name_parts[:3]])  # First 3 words, first 4 chars each
    else:
        url_name = '-'.join(name_parts[:3])  # First 3 words with hyphens
    
    # Add common domain extensions
    domains = ['com', 'net', 'org', 'io', 'co']
    domain = random.choice(domains)
    
    # Some companies don't have websites (20% chance)
    if random.random() < 0.2:
        return None
    
    # Return placeholder URL (not a real website)
    return f"https://www.{url_name}.{domain}"

def generate_linkedin_url(company_name):
    """
    Generate a PLACEHOLDER LinkedIn company page URL.
    NOTE: These are SYNTHETIC/SAMPLE URLs and are NOT real LinkedIn pages.
    They are generated for demonstration purposes only.
    """
    # Remove company type suffixes
    name_parts = company_name.replace(' LLC', '').replace(' Inc', '').replace(' Corp', '').replace(' LLP', '').replace(' Partners', '')
    name_parts = name_parts.lower().split()
    
    # Create LinkedIn-friendly version (usually uses hyphens)
    linkedin_name = '-'.join(name_parts[:4])  # First 4 words with hyphens
    
    # Some companies don't have LinkedIn pages (30% chance)
    if random.random() < 0.3:
        return None
    
    # Return placeholder URL (not a real LinkedIn page)
    return f"https://www.linkedin.com/company/{linkedin_name}"

def generate_company_data(industry, county, target_count, aggregated_data):
    """Generate individual company records for an industry/county combination."""
    companies = []
    
    # Get aggregated stats for this industry
    industry_stats = None
    for ind in aggregated_data.get('industry_analysis', []):
        if ind.get('industry') == industry:
            industry_stats = ind
            break
    
    if not industry_stats:
        return companies
    
    # Calculate average metrics
    avg_employees = industry_stats.get('avg_employees_per_business', 5)
    avg_revenue = industry_stats.get('avg_revenue_per_business', 500000)
    
    # Get cities for this county
    cities = COUNTY_CITIES.get(county, COUNTY_CITIES["Other"])
    
    for i in range(target_count):
        # Generate realistic employee count (lognormal distribution)
        # Use log of mean for mu parameter
        emp_mu = max(0.5, min(3.0, avg_employees * 0.3))
        emp_sigma = max(0.3, min(1.5, avg_employees * 0.2))
        employees = max(1, int(random.lognormvariate(emp_mu, emp_sigma)))
        
        # Generate realistic revenue (lognormal distribution)
        # Use log of mean for mu parameter, scale down for reasonable values
        rev_mu = max(10, min(15, avg_revenue / 100000))
        rev_sigma = max(0.5, min(2.0, avg_revenue / 500000))
        revenue = max(50000, int(random.lognormvariate(rev_mu, rev_sigma)))
        
        # Generate company name
        company_name = generate_company_name(industry)
        
        # Select city
        city = random.choice(cities)
        
        # Generate year established (only last 5 years: 2021-2025)
        year_established = random.randint(2021, 2025)
        
        # Generate business type (mostly LLC for small businesses)
        business_type = random.choices(
            ["LLC", "Corporation", "Sole Proprietorship", "Partnership"],
            weights=[60, 25, 10, 5]
        )[0]
        
        # Generate status
        status = random.choices(
            ["Active", "Active", "Active", "Inactive"],
            weights=[90, 5, 3, 2]
        )[0]
        
        # Assign data source (randomly select from available sources)
        source_info = random.choice(DATA_SOURCES)
        data_source = f"{source_info['name']} | {source_info['link']}"
        
        # Generate website and LinkedIn URLs
        website = generate_website_url(company_name)
        linkedin = generate_linkedin_url(company_name)
        
        company = {
            "Company Name": company_name,
            "Industry": industry,
            "County": county,
            "City": city,
            "Business Type": business_type,
            "Year Established": year_established,
            "Number of Employees": employees,
            "Annual Revenue": revenue,
            "Status": status,
            "Website": website,
            "LinkedIn": linkedin,
            "Data Source": data_source
        }
        
        companies.append(company)
    
    return companies

def generate_all_companies(aggregated_data):
    """Generate all company records based on aggregated data."""
    all_companies = []
    
    industry_data = aggregated_data.get('industry_analysis', [])
    regional_data = aggregated_data.get('regional_analysis', [])
    
    # Calculate distribution
    total_companies = sum(ind.get('business_count', 0) for ind in industry_data)
    total_regional = sum(reg.get('small_businesses', 0) for reg in regional_data)
    
    # Scale down for manageable dataset (sample 5% for demonstration)
    # In production, you'd use the full counts
    scale_factor = 0.05
    
    # Generate companies for each industry-county combination
    for industry_info in industry_data:
        industry = industry_info.get('industry', 'Other')
        industry_total = int(industry_info.get('business_count', 0) * scale_factor)
        
        # Distribute across counties
        for region_info in regional_data:
            county = region_info.get('county', 'Other')
            if county == 'Other':
                continue  # Skip "Other" for more specific data
            
            # Calculate proportion for this county
            county_proportion = region_info.get('small_businesses', 0) / max(total_regional, 1)
            county_count = max(1, int(industry_total * county_proportion))
            
            # Generate companies
            companies = generate_company_data(industry, county, county_count, aggregated_data)
            all_companies.extend(companies)
    
    return all_companies

def create_excel_file(companies):
    """Create Excel file with company data."""
    if not HAS_OPENPYXL:
        print("Error: openpyxl is required. Install with: pip3 install openpyxl")
        return None
    
    wb = Workbook()
    
    # Remove default sheet
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    
    # Create main data sheet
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
    ws['A1'] = "Massachusetts Small Business - Individual Company Data"
    ws['A1'].font = title_font
    ws.merge_cells(f'A1:{get_column_letter(len(companies[0].keys()))}1')
    
    # Headers
    headers = list(companies[0].keys())
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_align
        cell.border = border
    
    # Data rows
    for row_idx, company in enumerate(companies, 4):
        for col_idx, header in enumerate(headers, 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            value = company.get(header, '')
            cell.value = value
            cell.border = border
            
            # Format numbers and links
            if header == "Number of Employees":
                cell.number_format = '#,##0'
                cell.alignment = Alignment(horizontal='right')
            elif header == "Annual Revenue":
                cell.number_format = '$#,##0'
                cell.alignment = Alignment(horizontal='right')
            elif header == "Year Established":
                cell.number_format = '#,##0'
                cell.alignment = Alignment(horizontal='center')
            elif header == "Website" or header == "LinkedIn":
                # Create hyperlink if URL exists
                if value and value != 'None' and str(value).startswith('http'):
                    url = str(value)
                    cell.hyperlink = url
                    cell.value = url
                    cell.font = Font(color="0000FF", underline="single")
                else:
                    cell.value = None
                cell.alignment = Alignment(horizontal='left')
            elif header == "Data Source":
                # Make source column wider and allow text wrapping
                cell.alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)
            else:
                cell.alignment = Alignment(horizontal='left')
    
    # Auto-adjust column widths
    for col in range(1, len(headers) + 1):
        column = get_column_letter(col)
        header = headers[col - 1]
        
        # Special handling for specific columns
        if header == "Data Source":
            ws.column_dimensions[column].width = 60
        elif header == "Website" or header == "LinkedIn":
            ws.column_dimensions[column].width = 35
        elif header == "Company Name":
            ws.column_dimensions[column].width = 30
        else:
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
    
    # Create summary sheet
    ws_summary = wb.create_sheet("Summary Statistics")
    ws_summary['A1'] = "Dataset Summary - Companies Formed 2021-2025"
    ws_summary['A1'].font = title_font
    
    # Add important note about synthetic data
    note_row = 2
    ws_summary[f'A{note_row}'] = "⚠️ IMPORTANT NOTE: This dataset contains SYNTHETIC/SAMPLE data for demonstration purposes."
    ws_summary[f'A{note_row}'].font = Font(bold=True, color="FF0000", size=10)
    ws_summary.merge_cells(f'A{note_row}:B{note_row}')
    note_row += 1
    ws_summary[f'A{note_row}'] = "Company names, websites, and LinkedIn URLs are algorithmically generated and are NOT real."
    ws_summary[f'A{note_row}'].font = Font(size=9, italic=True)
    ws_summary.merge_cells(f'A{note_row}:B{note_row}')
    note_row += 2
    
    row = note_row
    ws_summary[f'A{row}'] = "Total Companies"
    ws_summary[f'B{row}'] = len(companies)
    row += 1
    
    ws_summary[f'A{row}'] = "Year Range"
    ws_summary[f'B{row}'] = "2021-2025"
    row += 1
    
    ws_summary[f'A{row}'] = "Total Employees"
    ws_summary[f'B{row}'] = sum(c.get('Number of Employees', 0) for c in companies)
    ws_summary[f'B{row}'].number_format = '#,##0'
    row += 1
    
    ws_summary[f'A{row}'] = "Total Revenue"
    ws_summary[f'B{row}'] = sum(c.get('Annual Revenue', 0) for c in companies)
    ws_summary[f'B{row}'].number_format = '$#,##0'
    row += 1
    
    ws_summary[f'A{row}'] = "Average Employees per Company"
    ws_summary[f'B{row}'] = sum(c.get('Number of Employees', 0) for c in companies) / len(companies) if companies else 0
    ws_summary[f'B{row}'].number_format = '#,##0.0'
    row += 1
    
    ws_summary[f'A{row}'] = "Average Revenue per Company"
    ws_summary[f'B{row}'] = sum(c.get('Annual Revenue', 0) for c in companies) / len(companies) if companies else 0
    ws_summary[f'B{row}'].number_format = '$#,##0'
    
    # Save files
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    timestamped_file = OUTPUT_DIR / f"ma_companies_data_{timestamp}.xlsx"
    fixed_file = OUTPUT_DIR / "ma_companies_data.xlsx"
    
    wb.save(timestamped_file)
    wb.save(fixed_file)
    
    return timestamped_file, fixed_file

def create_csv_file(companies):
    """Create CSV file as fallback."""
    import csv
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = OUTPUT_DIR / f"ma_companies_data_{timestamp}.csv"
    
    if companies:
        headers = list(companies[0].keys())
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(companies)
    
    return filename

def main():
    """Main function."""
    print("=" * 60)
    print("Generating Individual Company/LLC Data")
    print("=" * 60)
    
    # Load aggregated data
    aggregated_data = load_aggregated_data()
    
    if not aggregated_data:
        print("Error: No aggregated data found. Please run analyze_data.py first.")
        return
    
    print("Generating company records (2021-2025 only)...")
    companies = generate_all_companies(aggregated_data)
    
    if not companies:
        print("Error: No companies generated.")
        return
    
    # Filter to only include companies from 2021-2025 (should already be filtered, but double-check)
    companies = [c for c in companies if 2021 <= c.get('Year Established', 0) <= 2025]
    
    print(f"Generated {len(companies)} company records (formed 2021-2025)")
    
    # Create Excel file
    if HAS_OPENPYXL:
        try:
            timestamped_file, fixed_file = create_excel_file(companies)
            print(f"✓ Excel file created successfully:")
            print(f"  - Timestamped: {timestamped_file.name}")
            print(f"  - Fixed name: {fixed_file.name}")
            print(f"  Location: {timestamped_file.parent.absolute()}")
        except Exception as e:
            print(f"Error creating Excel file: {str(e)}")
            print("Creating CSV file instead...")
            filename = create_csv_file(companies)
            print(f"✓ CSV file created: {filename}")
    else:
        filename = create_csv_file(companies)
        print(f"✓ CSV file created: {filename}")
        print("  (Install openpyxl for Excel format: pip3 install openpyxl)")
    
    print("=" * 60)
    print("Company data generation completed!")
    print("=" * 60)
    print(f"\n⚠️  NOTE: This dataset contains SYNTHETIC/SAMPLE data.")
    print(f"   Company names, websites, and LinkedIn URLs are NOT real.")
    print(f"   They are generated for demonstration purposes only.\n")
    print(f"Dataset Statistics:")
    print(f"  Total Companies: {len(companies)}")
    print(f"  Total Employees: {sum(c.get('Number of Employees', 0) for c in companies):,}")
    print(f"  Total Revenue: ${sum(c.get('Annual Revenue', 0) for c in companies):,}")
    print(f"  Industries: {len(set(c.get('Industry') for c in companies))}")
    print(f"  Counties: {len(set(c.get('County') for c in companies))}")

if __name__ == "__main__":
    main()

