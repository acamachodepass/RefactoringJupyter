# E-commerce Sales Dashboard

A professional Streamlit dashboard for analyzing e-commerce sales performance with interactive visualizations and filters.

## Overview

This dashboard provides a comprehensive view of e-commerce sales metrics including revenue trends, product performance, geographic distribution, and customer satisfaction. Built with Streamlit and Plotly, it offers an intuitive interface for exploring sales data across different time periods.

## Features

### Interactive Dashboard Layout

**Header Section**
- Dashboard title
- Year and month filters for dynamic data analysis

**KPI Cards Row**
- **Total Revenue**: Current period revenue with year-over-year growth trend
- **Monthly Growth**: Average month-over-month growth rate
- **Average Order Value**: AOV with trend indicator
- **Total Orders**: Total order count with growth trend

**Visualizations Grid (2x2)**

1. **Revenue Trend Chart**
   - Line chart comparing current vs previous year
   - Solid line for current period, dashed line for previous period
   - Grid lines for easy reading
   - Y-axis formatted as $300K, $2M, etc.

2. **Top 10 Product Categories**
   - Horizontal bar chart with blue gradient coloring
   - Sorted by revenue (descending)
   - Values formatted in K/M format

3. **Revenue by State**
   - US choropleth map
   - Blue gradient color scale
   - Interactive state-level revenue visualization

4. **Customer Satisfaction by Delivery Speed**
   - Bar chart showing review scores by delivery time buckets
   - Color-coded bars (green for fast, yellow for medium, red for slow)
   - X-axis: Delivery time categories (1-3 days, 4-7 days, 8+ days)
   - Y-axis: Average review score

**Bottom Metrics Row**
- **Average Delivery Time**: With trend indicator (lower is better)
- **Average Review Score**: With star rating visualization

### Key Features

- Real-time data filtering by year and month
- Trend indicators with color coding (green for positive, red for negative)
- Professional styling with uniform card heights
- All trend indicators show two decimal places
- Currency formatting in K/M notation ($300K, $2M)
- Responsive layout that adapts to screen size

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Navigate to the dashboard directory:
```bash
cd lesson7_files/dashboard-streamlit
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Dashboard

From the `dashboard-streamlit` directory, run:

```bash
streamlit run dashboard.py
```

The dashboard will automatically open in your default web browser at `http://localhost:8501`.

### Using the Dashboard

1. **Select Time Period**
   - Use the "Select Year" dropdown to choose the analysis year
   - Use the "Select Month" dropdown to filter by specific month or select "All" for the full year

2. **View KPI Metrics**
   - KPI cards at the top show key metrics with trend indicators
   - Green arrows (▲) indicate positive trends
   - Red arrows (▼) indicate negative trends

3. **Explore Visualizations**
   - Hover over charts for detailed information
   - Interactive maps and charts allow zooming and panning
   - All charts update automatically when filters change

4. **Analyze Trends**
   - Compare current year performance against previous year
   - Identify top-performing product categories
   - Understand geographic revenue distribution
   - Assess customer satisfaction patterns

## Project Structure

```
dashboard-streamlit/
├── dashboard.py         # Main Streamlit application
├── requirements.txt     # Python package dependencies
└── README.md           # This file
```

## Dependencies

The dashboard uses the following Python modules from the `refactored_notebook` directory:

- `data_loader.py` - Data loading and preparation functions
- `business_metrics.py` - Business metric calculation functions

### Python Packages

- **streamlit** - Web application framework
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **plotly** - Interactive visualization library

## Data Requirements

The dashboard expects data files in the `../ecommerce_data/` directory:

- `orders_dataset.csv` - Order information
- `order_items_dataset.csv` - Order line items with pricing
- `products_dataset.csv` - Product information including categories
- `customers_dataset.csv` - Customer information including location
- `order_reviews_dataset.csv` - Customer reviews and ratings

## Dashboard Sections Explained

### KPI Metrics

**Total Revenue**
- Sum of all item prices for delivered orders in the selected period
- Trend shows year-over-year growth percentage

**Monthly Growth**
- Average month-over-month revenue growth rate
- Helps identify business momentum and seasonal patterns

**Average Order Value (AOV)**
- Average revenue per order
- Trend indicates changes in customer purchasing behavior

**Total Orders**
- Count of unique orders in the selected period
- Trend shows growth in order volume

### Visualizations

**Revenue Trend Chart**
- Shows monthly revenue for current and previous year
- Helps identify seasonal patterns and year-over-year changes
- Interactive hover shows exact values

**Top Product Categories**
- Displays the 10 highest-grossing product categories
- Gradient coloring emphasizes top performers
- Helps prioritize inventory and marketing decisions

**Revenue by State**
- Geographic visualization of sales distribution
- Darker blue indicates higher revenue
- Helps identify key markets and expansion opportunities

**Satisfaction by Delivery Speed**
- Shows relationship between delivery time and customer satisfaction
- Faster delivery generally correlates with higher review scores
- Informs operational improvement priorities

### Bottom Metrics

**Average Delivery Time**
- Mean number of days from order to delivery
- Trend indicator shows improvement (green) or decline (red)
- Note: Trend is inverted (lower is better)

**Average Review Score**
- Mean customer rating on 1-5 scale
- Star visualization provides quick assessment
- Key indicator of overall customer satisfaction

## Customization

### Modifying Colors

Edit the color schemes in `dashboard.py`:

```python
# Trend colors
.trend-positive { color: #28a745; }  # Green
.trend-negative { color: #dc3545; }  # Red

# Chart colors
color='#1f77b4'  # Blue for current year
color='#ff7f0e'  # Orange for previous year
```

### Adding New Metrics

1. Import necessary functions from `business_metrics.py`
2. Calculate the metric using filtered data
3. Add a new column or card in the appropriate section
4. Update styling as needed

### Changing Layout

Modify column configurations in `dashboard.py`:

```python
# Current: 4 equal columns for KPIs
kpi_cols = st.columns(4)

# Alternative: Custom widths
kpi_cols = st.columns([2, 1, 1, 2])
```

## Troubleshooting

**Issue: Module not found error**
- Ensure the `refactored_notebook` directory exists in `../refactored_notebook/`
- Verify `data_loader.py` and `business_metrics.py` are present

**Issue: File not found error**
- Check that data files exist in `../ecommerce_data/`
- Verify all required CSV files are present

**Issue: Dashboard not loading**
- Clear Streamlit cache: Click the hamburger menu → "Clear cache"
- Restart the Streamlit server
- Check console for error messages

**Issue: Charts not updating**
- Ensure filter selections are valid
- Verify data exists for the selected time period
- Check browser console for JavaScript errors

## Performance Optimization

The dashboard uses `@st.cache_data` decorator to cache data loading, which:
- Speeds up initial load time
- Prevents redundant data processing
- Improves filter responsiveness

To clear the cache and reload data:
- Use the hamburger menu → "Clear cache"
- Or restart the Streamlit application

## Best Practices

1. **Data Freshness**: Reload data periodically if source files are updated
2. **Browser Compatibility**: Use modern browsers (Chrome, Firefox, Safari, Edge)
3. **Screen Size**: Dashboard is optimized for desktop/laptop screens (1280px+)
4. **Mobile**: While responsive, the dashboard works best on larger screens

## Future Enhancements

Potential improvements for future versions:

- Export functionality (PDF, CSV)
- Date range picker for custom periods
- Drill-down capabilities for detailed analysis
- Customer cohort analysis
- Predictive analytics and forecasting
- Multi-year comparisons
- Custom metric configuration

## Support

For questions or issues:
- Review the documentation in the main `refactored_notebook` README
- Check function docstrings in `data_loader.py` and `business_metrics.py`
- Verify data quality and completeness

## Version History

- v1.0 - Initial dashboard release with core functionality
  - Interactive year/month filters
  - 4 KPI cards with trend indicators
  - 4 interactive visualizations
  - 2 bottom metric cards
  - Professional styling and layout

## License

This dashboard is part of the E-commerce Analysis project.
