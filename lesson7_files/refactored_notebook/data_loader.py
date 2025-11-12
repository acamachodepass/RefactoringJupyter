"""
Data Loader Module for E-commerce Analysis

This module handles loading, processing, and cleaning of e-commerce datasets.
Provides reusable functions for data preparation and transformation.
"""

import pandas as pd
from typing import Tuple, Optional


def load_raw_data(data_path: str = '../ecommerce_data/') -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Load all raw e-commerce datasets from CSV files.

    Parameters:
    -----------
    data_path : str
        Path to the directory containing the CSV files

    Returns:
    --------
    tuple of DataFrames
        (orders, order_items, products, customers, reviews)
    """
    orders = pd.read_csv(f'{data_path}orders_dataset.csv')
    order_items = pd.read_csv(f'{data_path}order_items_dataset.csv')
    products = pd.read_csv(f'{data_path}products_dataset.csv')
    customers = pd.read_csv(f'{data_path}customers_dataset.csv')
    reviews = pd.read_csv(f'{data_path}order_reviews_dataset.csv')

    return orders, order_items, products, customers, reviews


def prepare_sales_data(orders: pd.DataFrame, order_items: pd.DataFrame) -> pd.DataFrame:
    """
    Merge orders and order items to create a unified sales dataset.

    Parameters:
    -----------
    orders : pd.DataFrame
        Orders dataset with order information
    order_items : pd.DataFrame
        Order items dataset with product and pricing information

    Returns:
    --------
    pd.DataFrame
        Merged sales data with order and item information
    """
    sales_data = pd.merge(
        left=order_items[['order_id', 'order_item_id', 'product_id', 'price']],
        right=orders[['order_id', 'order_status', 'order_purchase_timestamp', 'order_delivered_customer_date']],
        on='order_id'
    )

    return sales_data


def filter_delivered_orders(sales_data: pd.DataFrame) -> pd.DataFrame:
    """
    Filter sales data to include only delivered orders.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset containing all order statuses

    Returns:
    --------
    pd.DataFrame
        Filtered dataset with only delivered orders
    """
    sales_delivered = sales_data[sales_data['order_status'] == 'delivered'].copy()
    return sales_delivered


def add_time_features(sales_delivered: pd.DataFrame) -> pd.DataFrame:
    """
    Add time-based features (year, month) to the sales dataset.

    Parameters:
    -----------
    sales_delivered : pd.DataFrame
        Sales dataset with delivered orders

    Returns:
    --------
    pd.DataFrame
        Dataset with added time features
    """
    df = sales_delivered.copy()
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])
    df['month'] = df['order_purchase_timestamp'].dt.month
    df['year'] = df['order_purchase_timestamp'].dt.year

    return df


def filter_by_date_range(sales_data: pd.DataFrame,
                         year: Optional[int] = None,
                         month: Optional[int] = None) -> pd.DataFrame:
    """
    Filter sales data by year and/or month.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset with time features
    year : int, optional
        Year to filter by (e.g., 2023)
    month : int, optional
        Month to filter by (1-12)

    Returns:
    --------
    pd.DataFrame
        Filtered dataset based on date range
    """
    df = sales_data.copy()

    if year is not None:
        df = df[df['year'] == year]

    if month is not None:
        df = df[df['month'] == month]

    return df


def enrich_with_categories(sales_data: pd.DataFrame, products: pd.DataFrame) -> pd.DataFrame:
    """
    Enrich sales data with product category information.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset
    products : pd.DataFrame
        Products dataset with category information

    Returns:
    --------
    pd.DataFrame
        Sales data enriched with product categories
    """
    sales_categories = pd.merge(
        left=products[['product_id', 'product_category_name']],
        right=sales_data[['product_id', 'price']],
        on='product_id'
    )

    return sales_categories


def enrich_with_geography(sales_data: pd.DataFrame, orders: pd.DataFrame, customers: pd.DataFrame) -> pd.DataFrame:
    """
    Enrich sales data with customer geographic information.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset
    orders : pd.DataFrame
        Orders dataset with customer IDs
    customers : pd.DataFrame
        Customers dataset with geographic information

    Returns:
    --------
    pd.DataFrame
        Sales data enriched with state information
    """
    # Join sales with orders to get customer_id
    sales_customers = pd.merge(
        left=sales_data[['order_id', 'price']],
        right=orders[['order_id', 'customer_id']],
        on='order_id'
    )

    # Join with customers to get state
    sales_states = pd.merge(
        left=sales_customers,
        right=customers[['customer_id', 'customer_state']],
        on='customer_id'
    )

    return sales_states


def add_delivery_metrics(sales_data: pd.DataFrame, reviews: pd.DataFrame) -> pd.DataFrame:
    """
    Add delivery speed metrics and review scores to sales data.

    Parameters:
    -----------
    sales_data : pd.DataFrame
        Sales dataset with delivery dates
    reviews : pd.DataFrame
        Reviews dataset with review scores

    Returns:
    --------
    pd.DataFrame
        Sales data enriched with delivery metrics and reviews
    """
    df = sales_data.copy()

    # Convert date columns to datetime
    df['order_delivered_customer_date'] = pd.to_datetime(df['order_delivered_customer_date'])
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])

    # Calculate delivery speed in days
    df['delivery_speed'] = (df['order_delivered_customer_date'] - df['order_purchase_timestamp']).dt.days

    # Merge with reviews
    df = df.merge(reviews[['order_id', 'review_score']], on='order_id', how='left')

    return df


def categorize_delivery_speed(days: int) -> str:
    """
    Categorize delivery speed into time buckets.

    Parameters:
    -----------
    days : int
        Number of days for delivery

    Returns:
    --------
    str
        Delivery time category
    """
    if days <= 3:
        return '1-3 days'
    elif days <= 7:
        return '4-7 days'
    else:
        return '8+ days'


def load_and_prepare_data(data_path: str = '../ecommerce_data/',
                          year: Optional[int] = None,
                          month: Optional[int] = None) -> dict:
    """
    Complete data loading and preparation pipeline.

    This is a convenience function that loads all data and returns
    prepared datasets ready for analysis.

    Parameters:
    -----------
    data_path : str
        Path to the directory containing the CSV files
    year : int, optional
        Year to filter by
    month : int, optional
        Month to filter by

    Returns:
    --------
    dict
        Dictionary containing all prepared datasets:
        - 'raw': Raw datasets (orders, order_items, products, customers, reviews)
        - 'sales_delivered': Filtered and enriched sales data
        - 'current_period': Sales data for specified period
        - 'previous_period': Sales data for comparison period
    """
    # Load raw data
    orders, order_items, products, customers, reviews = load_raw_data(data_path)

    # Prepare sales data
    sales_data = prepare_sales_data(orders, order_items)
    sales_delivered = filter_delivered_orders(sales_data)
    sales_delivered = add_time_features(sales_delivered)

    # Filter by date range if specified
    current_period = filter_by_date_range(sales_delivered, year, month)

    # Calculate previous period for comparison
    previous_year = year - 1 if year is not None else None
    previous_period = filter_by_date_range(sales_delivered, previous_year, month)

    return {
        'raw': {
            'orders': orders,
            'order_items': order_items,
            'products': products,
            'customers': customers,
            'reviews': reviews
        },
        'sales_delivered': sales_delivered,
        'current_period': current_period,
        'previous_period': previous_period
    }
