// Main application JavaScript
const API_BASE = '';

// Format numbers with commas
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

// Format currency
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

// Load and display summary metrics
async function loadSummaryMetrics() {
    try {
        const response = await fetch(`${API_BASE}/api/data/metrics`);
        const data = await response.json();
        
        document.getElementById('total-businesses').textContent = formatNumber(data.total_small_businesses || 0);
        document.getElementById('total-employment').textContent = formatNumber(data.total_employment || 0);
        document.getElementById('total-revenue').textContent = formatCurrency(data.total_revenue || 0);
        document.getElementById('avg-employees').textContent = (data.average_employees_per_business || 0).toFixed(1);
    } catch (error) {
        console.error('Error loading summary metrics:', error);
    }
}

// Load and display industry data
async function loadIndustryData() {
    try {
        const response = await fetch(`${API_BASE}/api/data/industries`);
        const industries = await response.json();
        
        if (industries.length === 0) return;
        
        // Business count pie chart
        const businessData = {
            labels: industries.map(i => i.industry),
            values: industries.map(i => i.business_count)
        };
        
        Plotly.newPlot('industry-chart', [{
            type: 'pie',
            labels: businessData.labels,
            values: businessData.values,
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
        
        // Employment bar chart
        Plotly.newPlot('employment-chart', [{
            type: 'bar',
            x: industries.map(i => i.industry),
            y: industries.map(i => i.employment),
            marker: {
                color: '#667eea'
            }
        }], {
            margin: { t: 20, b: 100, l: 60, r: 20 },
            xaxis: { tickangle: -45 },
            yaxis: { title: 'Employment' }
        });
        
        // Revenue bar chart
        Plotly.newPlot('revenue-chart', [{
            type: 'bar',
            x: industries.map(i => i.industry),
            y: industries.map(i => i.revenue),
            marker: {
                color: '#764ba2'
            }
        }], {
            margin: { t: 20, b: 100, l: 60, r: 20 },
            xaxis: { tickangle: -45 },
            yaxis: { title: 'Revenue ($)' }
        });
        
        // Industries table
        const tbody = document.getElementById('industries-tbody');
        tbody.innerHTML = '';
        industries.forEach(industry => {
            const row = tbody.insertRow();
            row.insertCell(0).textContent = industry.industry;
            row.insertCell(1).textContent = formatNumber(industry.business_count);
            row.insertCell(2).textContent = formatNumber(industry.employment);
            row.insertCell(3).textContent = formatCurrency(industry.revenue);
            row.insertCell(4).textContent = industry.avg_employees_per_business.toFixed(1);
            row.insertCell(5).textContent = formatCurrency(industry.avg_revenue_per_business);
        });
        
    } catch (error) {
        console.error('Error loading industry data:', error);
    }
}

// Load and display regional data
async function loadRegionalData() {
    try {
        const response = await fetch(`${API_BASE}/api/data/regions`);
        const regions = await response.json();
        
        if (regions.length === 0) return;
        
        // Regional pie chart
        Plotly.newPlot('regional-chart', [{
            type: 'pie',
            labels: regions.map(r => r.county),
            values: regions.map(r => r.small_businesses),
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
        
        // Regional comparison bar chart
        Plotly.newPlot('regional-comparison-chart', [
            {
                name: 'Small Businesses',
                type: 'bar',
                x: regions.map(r => r.county),
                y: regions.map(r => r.small_businesses),
                marker: { color: '#667eea' }
            },
            {
                name: 'Employment',
                type: 'bar',
                x: regions.map(r => r.county),
                y: regions.map(r => r.employment),
                marker: { color: '#764ba2' }
            },
            {
                name: 'Revenue',
                type: 'bar',
                x: regions.map(r => r.county),
                y: regions.map(r => r.revenue),
                marker: { color: '#f093fb' }
            }
        ], {
            barmode: 'group',
            margin: { t: 20, b: 100, l: 60, r: 20 },
            xaxis: { tickangle: -45 },
            yaxis: { title: 'Value' },
            legend: { x: 0, y: 1 }
        });
        
        // Regions table
        const tbody = document.getElementById('regions-tbody');
        tbody.innerHTML = '';
        regions.forEach(region => {
            const row = tbody.insertRow();
            row.insertCell(0).textContent = region.county;
            row.insertCell(1).textContent = formatNumber(region.small_businesses);
            row.insertCell(2).textContent = formatNumber(region.employment);
            row.insertCell(3).textContent = formatCurrency(region.revenue);
            row.insertCell(4).textContent = region.avg_employees_per_business.toFixed(1);
            row.insertCell(5).textContent = formatCurrency(region.avg_revenue_per_business);
        });
        
    } catch (error) {
        console.error('Error loading regional data:', error);
    }
}

// Initialize the application
async function init() {
    console.log('Initializing dashboard...');
    
    // Load all data
    await Promise.all([
        loadSummaryMetrics(),
        loadIndustryData(),
        loadRegionalData()
    ]);
    
    console.log('Dashboard loaded successfully!');
}

// Start the application when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}

