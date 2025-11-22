// Company Dashboard JavaScript
const API_BASE = '';

let currentPage = 1;
let currentFilters = {
    industry: '',
    county: '',
    year: '',
    search: '',
    per_page: 50
};

// Format numbers
function formatNumber(num) {
    if (num >= 1000000000) {
        return (num / 1000000000).toFixed(2) + 'B';
    } else if (num >= 1000000) {
        return (num / 1000000).toFixed(2) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(2) + 'K';
    }
    return num.toLocaleString();
}

function formatCurrency(num) {
    if (num >= 1000000000) {
        return '$' + (num / 1000000000).toFixed(2) + 'B';
    } else if (num >= 1000000) {
        return '$' + (num / 1000000).toFixed(2) + 'M';
    } else if (num >= 1000) {
        return '$' + (num / 1000).toFixed(2) + 'K';
    }
    return '$' + num.toLocaleString();
}

// Load summary statistics
async function loadSummary() {
    try {
        const response = await fetch(`${API_BASE}/api/summary`);
        const data = await response.json();
        
        document.getElementById('total-companies').textContent = formatNumber(data.total_companies || 0);
        document.getElementById('total-employees').textContent = formatNumber(data.total_employees || 0);
        document.getElementById('total-revenue').textContent = formatCurrency(data.total_revenue || 0);
        document.getElementById('avg-employees').textContent = (data.avg_employees || 0).toFixed(1);
        document.getElementById('avg-revenue').textContent = formatCurrency(data.avg_revenue || 0);
    } catch (error) {
        console.error('Error loading summary:', error);
    }
}

// Load filter options
async function loadFilters() {
    try {
        const response = await fetch(`${API_BASE}/api/filters`);
        const filters = await response.json();
        
        const industrySelect = document.getElementById('industry-filter');
        filters.industries.forEach(industry => {
            const option = document.createElement('option');
            option.value = industry;
            option.textContent = industry;
            industrySelect.appendChild(option);
        });
        
        const countySelect = document.getElementById('county-filter');
        filters.counties.forEach(county => {
            const option = document.createElement('option');
            option.value = county;
            option.textContent = county;
            countySelect.appendChild(option);
        });
        
        const yearSelect = document.getElementById('year-filter');
        filters.years.forEach(year => {
            const option = document.createElement('option');
            option.value = year;
            option.textContent = year;
            yearSelect.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading filters:', error);
    }
}

// Load analytics and create charts
async function loadAnalytics() {
    try {
        const response = await fetch(`${API_BASE}/api/analytics`);
        const analytics = await response.json();
        
        // Industry distribution pie chart
        const industryData = analytics.industry_distribution;
        Plotly.newPlot('industry-chart', [{
            type: 'pie',
            labels: industryData.map(d => d.Industry),
            values: industryData.map(d => d.Count),
            hole: 0.4,
            marker: {
                colors: ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#00f2fe', '#43e97b', '#fa709a', '#fee140']
            },
            textinfo: 'label+percent',
            textposition: 'outside'
        }], {
            margin: { t: 0, b: 0, l: 0, r: 0 },
            showlegend: true
        });
        
        // County distribution pie chart
        const countyData = analytics.county_distribution;
        Plotly.newPlot('county-chart', [{
            type: 'pie',
            labels: countyData.map(d => d.County),
            values: countyData.map(d => d.Count),
            hole: 0.4,
            marker: {
                colors: ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#00f2fe', '#43e97b']
            },
            textinfo: 'label+percent',
            textposition: 'outside'
        }], {
            margin: { t: 0, b: 0, l: 0, r: 0 },
            showlegend: true
        });
        
        // Year distribution bar chart
        const yearData = analytics.year_distribution;
        Plotly.newPlot('year-chart', [{
            type: 'bar',
            x: yearData.map(d => d.Year),
            y: yearData.map(d => d.Count),
            marker: { color: '#667eea' }
        }], {
            margin: { t: 20, b: 40, l: 60, r: 20 },
            xaxis: { title: 'Year' },
            yaxis: { title: 'Number of Companies' }
        });
        
        // Revenue by industry bar chart
        Plotly.newPlot('revenue-chart', [{
            type: 'bar',
            x: industryData.map(d => d.Industry),
            y: industryData.map(d => d.Total_Revenue),
            marker: { color: '#764ba2' }
        }], {
            margin: { t: 20, b: 100, l: 60, r: 20 },
            xaxis: { tickangle: -45, title: 'Industry' },
            yaxis: { title: 'Total Revenue ($)' }
        });
        
    } catch (error) {
        console.error('Error loading analytics:', error);
    }
}

// Load company data
async function loadCompanies(page = 1) {
    try {
        // Show loading state
        const tbody = document.getElementById('companies-tbody');
        tbody.innerHTML = '<tr><td colspan="12" class="loading">Loading...</td></tr>';
        
        const params = new URLSearchParams({
            page: page,
            per_page: currentFilters.per_page
        });
        
        if (currentFilters.industry) params.append('industry', currentFilters.industry);
        if (currentFilters.county) params.append('county', currentFilters.county);
        if (currentFilters.year) params.append('year', currentFilters.year);
        if (currentFilters.search && currentFilters.search.trim()) {
            params.append('search', currentFilters.search.trim());
        }
        
        const response = await fetch(`${API_BASE}/api/companies?${params}`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        
        if (result.error) {
            tbody.innerHTML = `<tr><td colspan="12" class="loading">${result.error}</td></tr>`;
            return;
        }
        
        tbody.innerHTML = '';
        
        if (result.data.length === 0) {
            tbody.innerHTML = '<tr><td colspan="12" class="loading">No companies found</td></tr>';
            return;
        }
        
        result.data.forEach(company => {
            const row = tbody.insertRow();
            row.insertCell(0).textContent = company['Company Name'] || '';
            row.insertCell(1).textContent = company['Industry'] || '';
            row.insertCell(2).textContent = company['County'] || '';
            row.insertCell(3).textContent = company['City'] || '';
            row.insertCell(4).textContent = company['Year Established'] || '';
            row.insertCell(5).textContent = formatNumber(company['Number of Employees'] || 0);
            row.insertCell(6).textContent = formatCurrency(company['Annual Revenue'] || 0);
            row.insertCell(7).textContent = company['Business Type'] || '';
            row.insertCell(8).textContent = company['Status'] || '';
            
            // Website link
            const websiteCell = row.insertCell(9);
            const website = company['Website'];
            if (website && website !== 'None' && website !== '') {
                const link = document.createElement('a');
                link.href = website;
                link.textContent = 'Visit';
                link.target = '_blank';
                link.rel = 'noopener noreferrer';
                link.style.color = '#667eea';
                link.style.textDecoration = 'none';
                link.title = website;
                websiteCell.appendChild(link);
            } else {
                websiteCell.textContent = '-';
                websiteCell.style.color = '#999';
            }
            
            // LinkedIn link
            const linkedinCell = row.insertCell(10);
            const linkedin = company['LinkedIn'];
            if (linkedin && linkedin !== 'None' && linkedin !== '') {
                const link = document.createElement('a');
                link.href = linkedin;
                link.textContent = 'View';
                link.target = '_blank';
                link.rel = 'noopener noreferrer';
                link.style.color = '#667eea';
                link.style.textDecoration = 'none';
                link.title = linkedin;
                linkedinCell.appendChild(link);
            } else {
                linkedinCell.textContent = '-';
                linkedinCell.style.color = '#999';
            }
            
            // Data Source with link
            const sourceCell = row.insertCell(11);
            const source = company['Data Source'] || '';
            if (source.includes('|')) {
                const [name, url] = source.split('|').map(s => s.trim());
                const link = document.createElement('a');
                link.href = url;
                link.textContent = name;
                link.target = '_blank';
                link.rel = 'noopener noreferrer';
                link.style.color = '#667eea';
                link.style.textDecoration = 'none';
                sourceCell.appendChild(link);
            } else {
                sourceCell.textContent = source;
            }
        });
        
        // Update results count
        document.getElementById('results-count').textContent = 
            `Showing ${(page - 1) * currentFilters.per_page + 1}-${Math.min(page * currentFilters.per_page, result.total)} of ${result.total} companies`;
        
        // Update pagination
        updatePagination(result.page, result.pages);
        currentPage = result.page;
        
    } catch (error) {
        console.error('Error loading companies:', error);
        document.getElementById('companies-tbody').innerHTML = 
            '<tr><td colspan="12" class="loading">Error loading data</td></tr>';
    }
}

// Update pagination controls
function updatePagination(current, total) {
    const pagination = document.getElementById('pagination');
    pagination.innerHTML = '';
    
    if (total <= 1) return;
    
    const prevBtn = document.createElement('button');
    prevBtn.textContent = 'Previous';
    prevBtn.disabled = current === 1;
    prevBtn.onclick = () => loadCompanies(current - 1);
    pagination.appendChild(prevBtn);
    
    const pageInfo = document.createElement('span');
    pageInfo.className = 'page-info';
    pageInfo.textContent = `Page ${current} of ${total}`;
    pagination.appendChild(pageInfo);
    
    const nextBtn = document.createElement('button');
    nextBtn.textContent = 'Next';
    nextBtn.disabled = current === total;
    nextBtn.onclick = () => loadCompanies(current + 1);
    pagination.appendChild(nextBtn);
}

// Event listeners
document.addEventListener('DOMContentLoaded', () => {
    // Load initial data
    loadSummary();
    loadFilters();
    loadAnalytics();
    loadCompanies();
    
    // Search input
    const searchInput = document.getElementById('search-input');
    let searchTimeout;
    searchInput.addEventListener('input', (e) => {
        clearTimeout(searchTimeout);
        const searchValue = e.target.value;
        searchTimeout = setTimeout(() => {
            currentFilters.search = searchValue;
            currentPage = 1;
            loadCompanies(1);
        }, 300); // Reduced delay for better responsiveness
    });
    
    // Also trigger search on Enter key
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            clearTimeout(searchTimeout);
            currentFilters.search = e.target.value;
            currentPage = 1;
            loadCompanies(1);
        }
    });
    
    // Filter selects
    document.getElementById('industry-filter').addEventListener('change', (e) => {
        currentFilters.industry = e.target.value;
        currentPage = 1;
        loadCompanies(1);
    });
    
    document.getElementById('county-filter').addEventListener('change', (e) => {
        currentFilters.county = e.target.value;
        currentPage = 1;
        loadCompanies(1);
    });
    
    document.getElementById('year-filter').addEventListener('change', (e) => {
        currentFilters.year = e.target.value;
        currentPage = 1;
        loadCompanies(1);
    });
    
    // Per page select
    document.getElementById('per-page-select').addEventListener('change', (e) => {
        currentFilters.per_page = parseInt(e.target.value);
        currentPage = 1;
        loadCompanies(1);
    });
    
    // Reset button
    document.getElementById('reset-filters').addEventListener('click', () => {
        currentFilters = {
            industry: '',
            county: '',
            year: '',
            search: '',
            per_page: 50
        };
        document.getElementById('search-input').value = '';
        document.getElementById('industry-filter').value = '';
        document.getElementById('county-filter').value = '';
        document.getElementById('year-filter').value = '';
        document.getElementById('per-page-select').value = '50';
        currentPage = 1;
        loadCompanies(1);
    });
});

