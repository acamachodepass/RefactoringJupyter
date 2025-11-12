"""
Business Metrics Module for E-commerce Analysis

This module contains functions for calculating key business metrics
including revenue, growth, order values, and customer satisfaction metrics.
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple


def calculate_total_revenue(sales_data: pd.DataFrame) -> float:
    """
    Calculate total revenue from sales data.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset containing 'price' column

    Returns:
    --------
    float
        Total revenue
    """
    return sales_data['price'].sum()


def calculate_revenue_growth(current_revenue: float, previous_revenue: float) -> float:
    """
    Calculate revenue growth rate as a percentage.

    Parameters:
    -----------
    current_revenue : float
        Revenue for the current period
    previous_revenue : float
        Revenue for the previous period

    Returns:
    --------
    float
        Revenue growth rate (as a decimal, e.g., 0.15 for 15% growth)
    """
    if previous_revenue == 0:
        return 0.0

    growth = (current_revenue - previous_revenue) / previous_revenue
    return growth


def calculate_monthly_growth(sales_data: pd.DataFrame) -> pd.Series:
    """
    Calculate month-over-month revenue growth.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset with 'month' and 'price' columns

    Returns:
    --------
    pd.Series
        Monthly growth rates indexed by month
    """
    monthly_revenue = sales_data.groupby('month')['price'].sum()
    monthly_growth = monthly_revenue.pct_change()

    return monthly_growth


def calculate_average_order_value(sales_data: pd.DataFrame) -> float:
    """
    Calculate average order value (AOV).

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset with 'order_id' and 'price' columns

    Returns:
    --------
    float
        Average order value
    """
    order_totals = sales_data.groupby('order_id')['price'].sum()
    aov = order_totals.mean()

    return aov


def calculate_total_orders(sales_data: pd.DataFrame) -> int:
    """
    Calculate total number of unique orders.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset with 'order_id' column

    Returns:
    --------
    int
        Total number of orders
    """
    return sales_data['order_id'].nunique()


def calculate_revenue_by_category(sales_categories: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """
    Calculate revenue by product category and return top categories.

    Parameters:
    -----------
    sales_categories : pd.DataFrame
        Sales data enriched with product categories
    top_n : int
        Number of top categories to return

    Returns:
    --------
    pd.DataFrame
        Revenue by category, sorted in descending order
    """
    category_revenue = sales_categories.groupby('product_category_name')['price'].sum()
    category_revenue = category_revenue.sort_values(ascending=False)

    if top_n:
        category_revenue = category_revenue.head(top_n)

    return category_revenue.reset_index()


def calculate_revenue_by_state(sales_states: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate revenue by customer state.

    Parameters:
    -----------
    sales_states : pd.DataFrame
        Sales data enriched with state information

    Returns:
    --------
    pd.DataFrame
        Revenue by state, sorted in descending order
    """
    state_revenue = sales_states.groupby('customer_state')['price'].sum()
    state_revenue = state_revenue.sort_values(ascending=False)

    return state_revenue.reset_index()


def calculate_average_review_score(review_data: pd.DataFrame) -> float:
    """
    Calculate average review score.

    Parameters:
    -----------
    review_data : pd.DataFrame
        Dataset containing 'review_score' column

    Returns:
    --------
    float
        Average review score
    """
    return review_data['review_score'].mean()


def calculate_average_delivery_time(delivery_data: pd.DataFrame) -> float:
    """
    Calculate average delivery time in days.

    Parameters:
    -----------
    delivery_data : pd.DataFrame
        Dataset containing 'delivery_speed' column (in days)

    Returns:
    --------
    float
        Average delivery time in days
    """
    return delivery_data['delivery_speed'].mean()


def calculate_review_by_delivery_speed(review_speed_data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate average review score by delivery time buckets.

    Parameters:
    -----------
    review_speed_data : pd.DataFrame
        Dataset with 'delivery_time' and 'review_score' columns

    Returns:
    --------
    pd.DataFrame
        Average review score by delivery time category
    """
    review_by_speed = review_speed_data.groupby('delivery_time')['review_score'].mean()
    return review_by_speed.reset_index()


def calculate_monthly_revenue_trend(sales_data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate monthly revenue trend.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset with 'year', 'month', and 'price' columns

    Returns:
    --------
    pd.DataFrame
        Monthly revenue aggregated by year and month
    """
    monthly_revenue = sales_data.groupby(['year', 'month'])['price'].sum().reset_index()
    return monthly_revenue


def generate_summary_metrics(current_data: pd.DataFrame,
                             previous_data: pd.DataFrame) -> Dict[str, any]:
    """
    Generate a comprehensive summary of key business metrics.

    Parameters:
    -----------
    current_data : pd.DataFrame
        Sales data for the current period
    previous_data : pd.DataFrame
        Sales data for the previous period

    Returns:
    --------
    dict
        Dictionary containing all key metrics:
        - total_revenue: Current period total revenue
        - revenue_growth: Revenue growth rate (%)
        - monthly_growth: Average monthly growth rate (%)
        - avg_order_value: Average order value
        - aov_growth: AOV growth rate (%)
        - total_orders: Total number of orders
        - order_growth: Order count growth rate (%)
    """
    # Current period metrics
    current_revenue = calculate_total_revenue(current_data)
    current_aov = calculate_average_order_value(current_data)
    current_orders = calculate_total_orders(current_data)

    # Previous period metrics
    previous_revenue = calculate_total_revenue(previous_data)
    previous_aov = calculate_average_order_value(previous_data)
    previous_orders = calculate_total_orders(previous_data)

    # Growth calculations
    revenue_growth = calculate_revenue_growth(current_revenue, previous_revenue)
    aov_growth = calculate_revenue_growth(current_aov, previous_aov)
    order_growth = calculate_revenue_growth(current_orders, previous_orders)

    # Monthly growth
    monthly_growth = calculate_monthly_growth(current_data)
    avg_monthly_growth = monthly_growth.mean()

    summary = {
        'total_revenue': current_revenue,
        'revenue_growth': revenue_growth,
        'monthly_growth': avg_monthly_growth,
        'avg_order_value': current_aov,
        'aov_growth': aov_growth,
        'total_orders': current_orders,
        'order_growth': order_growth
    }

    return summary


def format_currency(value: float) -> str:
    """
    Format a numeric value as currency.

    Parameters:
    -----------
    value : float
        Numeric value to format

    Returns:
    --------
    str
        Formatted currency string
    """
    return f"${value:,.2f}"


def format_percentage(value: float) -> str:
    """
    Format a decimal value as percentage.

    Parameters:
    -----------
    value : float
        Decimal value (e.g., 0.15 for 15%)

    Returns:
    --------
    str
        Formatted percentage string
    """
    return f"{value * 100:.2f}%"
