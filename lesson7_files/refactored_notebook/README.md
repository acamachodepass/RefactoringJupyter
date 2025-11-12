# E-commerce Sales Analysis - Refactored

This project provides a comprehensive, well-structured analysis of e-commerce sales data with a focus on maintainability, reusability, and configurability.

## Overview

The refactored analysis improves upon the original EDA by:
- Organizing code into reusable modules
- Adding comprehensive documentation
- Implementing configurable analysis parameters
- Creating clear visualizations with proper labels
- Following best practices for code quality

## Project Structure

```
refactored_notebook/
├── EDA_Refactored.ipynb    # Main analysis notebook
├── data_loader.py           # Data loading and preparation functions
├── business_metrics.py      # Business metric calculation functions
├── requirements.txt         # Python package dependencies
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Analysis

1. Ensure the `ecommerce_data/` directory is located one level up from this folder (i.e., `../ecommerce_data/`)

2. Open Jupyter Notebook:
```bash
jupyter notebook
```

3. Navigate to `EDA_Refactored.ipynb` and open it

4. Run all cells or execute them step by step

### Configuring the Analysis

The analysis is highly configurable. To analyze different time periods, modify the configuration parameters in the **Configuration** section of the notebook:

```python
# Configuration Parameters
CURRENT_YEAR = 2023        # Year to analyze
PREVIOUS_YEAR = 2022       # Comparison year
ANALYSIS_MONTH = None      # Set to None for full year, or 1-12 for specific month
DATA_PATH = '../ecommerce_data/'  # Path to data directory
```

#### Examples:

**Analyze full year 2023 vs 2022:**
```python
CURRENT_YEAR = 2023
PREVIOUS_YEAR = 2022
ANALYSIS_MONTH = None
```

**Analyze only December 2023 vs December 2022:**
```python
CURRENT_YEAR = 2023
PREVIOUS_YEAR = 2022
ANALYSIS_MONTH = 12
```

**Analyze Q1 2023:** (Run analysis three times with ANALYSIS_MONTH = 1, 2, 3)

## Modules

### data_loader.py

Handles all data loading, processing, and transformation operations.

**Key Functions:**
- `load_raw_data()` - Load all CSV datasets
- `prepare_sales_data()` - Merge orders and order items
- `filter_delivered_orders()` - Filter for delivered orders only
- `add_time_features()` - Add year/month columns
- `filter_by_date_range()` - Filter data by specific time periods
- `enrich_with_categories()` - Add product category information
- `enrich_with_geography()` - Add geographic information
- `add_delivery_metrics()` - Calculate delivery metrics and add reviews

### business_metrics.py

Contains all business metric calculation functions.

**Key Functions:**
- `calculate_total_revenue()` - Total revenue calculation
- `calculate_revenue_growth()` - Year-over-year growth
- `calculate_monthly_growth()` - Month-over-month growth trends
- `calculate_average_order_value()` - Average order value (AOV)
- `calculate_total_orders()` - Count of unique orders
- `calculate_revenue_by_category()` - Revenue by product category
- `calculate_revenue_by_state()` - Revenue by geographic region
- `calculate_average_review_score()` - Customer satisfaction metric
- `calculate_average_delivery_time()` - Operational efficiency metric
- `generate_summary_metrics()` - Comprehensive metric summary

## Analysis Sections

The notebook is organized into the following sections:

1. **Introduction & Business Objectives** - Overview and goals
2. **Data Dictionary** - Explanation of datasets and business terms
3. **Data Loading & Configuration** - Import libraries and set parameters
4. **Data Preparation & Transformation** - Load and prepare data
5. **Business Metrics Calculation**
   - Revenue Analysis
   - Product Performance Analysis
   - Geographic Analysis
   - Customer Experience Analysis
6. **Summary of Observations** - Key findings and recommendations

## Data Requirements

The analysis expects the following CSV files in the `ecommerce_data/` directory:

- `orders_dataset.csv` - Order information
- `order_items_dataset.csv` - Order line items with pricing
- `products_dataset.csv` - Product information including categories
- `customers_dataset.csv` - Customer information including location
- `order_reviews_dataset.csv` - Customer reviews and ratings

## Key Metrics

The analysis calculates and visualizes:

- **Revenue Metrics**: Total revenue, growth rates, monthly trends
- **Order Metrics**: Total orders, average order value, order growth
- **Product Metrics**: Revenue by category, top categories
- **Geographic Metrics**: Revenue by state, geographic distribution
- **Customer Experience**: Delivery times, review scores, satisfaction by delivery speed

## Visualizations

The notebook includes:

- Line charts for monthly revenue trends (current vs previous period)
- Horizontal bar charts for top product categories
- US choropleth map for geographic revenue distribution
- Bar charts for customer satisfaction by delivery speed

All visualizations include:
- Clear, descriptive titles with date ranges
- Proper axis labels with units
- Legends where appropriate
- Consistent, business-oriented color schemes

## Best Practices

This refactored analysis follows these best practices:

- **Modularity**: Code is organized into reusable functions
- **Documentation**: Comprehensive docstrings and comments
- **Configurability**: Easy to analyze different time periods
- **Maintainability**: Clear structure and naming conventions
- **Reusability**: Functions can be applied to similar datasets
- **Readability**: Well-organized notebook with clear sections

## Extending the Analysis

To extend this analysis:

1. **Add New Metrics**: Create new functions in `business_metrics.py`
2. **Add New Data Sources**: Extend `data_loader.py` with new loading functions
3. **Create New Visualizations**: Add cells to the notebook using the existing functions
4. **Modify Time Periods**: Adjust configuration parameters or add new filtering logic

## Troubleshooting

**Issue: Module not found error**
- Ensure `data_loader.py` and `business_metrics.py` are in the same directory as the notebook
- Restart the Jupyter kernel after making changes to the Python modules

**Issue: File not found error**
- Verify the `DATA_PATH` configuration points to the correct directory
- Ensure all required CSV files are present in the data directory

**Issue: No data for specified period**
- Check that the configured year/month exists in the dataset
- Verify the dataset contains data for both current and previous periods

## Support

For questions or issues, please refer to the documentation in the notebook or the docstrings in the Python modules.

## Version History

- v1.0 - Initial refactored version with modular structure and comprehensive documentation
