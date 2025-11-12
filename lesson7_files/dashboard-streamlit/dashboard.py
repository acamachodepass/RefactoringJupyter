"""
E-commerce Sales Dashboard - Streamlit Application

A professional dashboard for analyzing e-commerce sales performance with
interactive filters and visualizations.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import sys
import os

# Add the refactored_notebook directory to the path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../refactored_notebook'))

from data_loader import (
    load_raw_data,
    prepare_sales_data,
    filter_delivered_orders,
    add_time_features,
    filter_by_date_range,
    enrich_with_categories,
    enrich_with_geography,
    add_delivery_metrics,
    categorize_delivery_speed
)

from business_metrics import (
    calculate_total_revenue,
    calculate_revenue_growth,
    calculate_monthly_growth,
    calculate_average_order_value,
    calculate_total_orders,
    calculate_revenue_by_category,
    calculate_revenue_by_state,
    calculate_average_review_score,
    calculate_average_delivery_time,
    calculate_review_by_delivery_speed,
    calculate_monthly_revenue_trend,
    generate_summary_metrics
)

# Page configuration
st.set_page_config(
    page_title="E-commerce Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        height: 100%;
    }
    .metric-value {
        font-size: 2em;
        font-weight: bold;
        margin: 10px 0;
    }
    .metric-label {
        font-size: 0.9em;
        color: #666;
        margin-bottom: 5px;
    }
    .trend-positive {
        color: #28a745;
    }
    .trend-negative {
        color: #dc3545;
    }
    .stPlotlyChart {
        background-color: white;
        border-radius: 10px;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    """Load and prepare all data."""
    data_path = '../ecommerce_data/'

    # Load raw data
    orders, order_items, products, customers, reviews = load_raw_data(data_path)

    # Prepare sales data
    sales_data = prepare_sales_data(orders, order_items)
    sales_delivered = filter_delivered_orders(sales_data)
    sales_delivered = add_time_features(sales_delivered)

    return orders, order_items, products, customers, reviews, sales_delivered


def format_currency_short(value):
    """Format currency values in K/M format."""
    if value >= 1_000_000:
        return f"${value/1_000_000:.1f}M"
    elif value >= 1_000:
        return f"${value/1_000:.0f}K"
    else:
        return f"${value:.0f}"


def format_percentage(value):
    """Format percentage with 2 decimal places."""
    return f"{value * 100:.2f}%"


def create_trend_indicator(value):
    """Create HTML for trend indicator with arrow and color."""
    if value > 0:
        return f'<span class="trend-positive">▲ {format_percentage(value)}</span>'
    elif value < 0:
        return f'<span class="trend-negative">▼ {format_percentage(value)}</span>'
    else:
        return f'<span>{format_percentage(value)}</span>'


def create_metric_card(label, value, trend=None, format_func=None):
    """Create a styled metric card."""
    if format_func:
        formatted_value = format_func(value)
    else:
        formatted_value = str(value)

    trend_html = ""
    if trend is not None:
        trend_html = f"<div>{create_trend_indicator(trend)}</div>"

    return f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{formatted_value}</div>
        {trend_html}
    </div>
    """


def main():
    """Main dashboard application."""

    # Load data
    orders, order_items, products, customers, reviews, sales_delivered = load_data()

    # Header with title and date filter
    col1, col2 = st.columns([2, 1])

    with col1:
        st.title("E-commerce Sales Dashboard")

    with col2:
        # Get available years from data
        available_years = sorted(sales_delivered['year'].unique(), reverse=True)

        # Date range filter
        selected_year = st.selectbox(
            "Select Year",
            options=available_years,
            index=0
        )

        selected_month = st.selectbox(
            "Select Month",
            options=["All"] + list(range(1, 13)),
            index=0
        )

    # Set analysis parameters
    current_year = selected_year
    previous_year = selected_year - 1
    analysis_month = None if selected_month == "All" else selected_month

    # Filter data by selected period
    sales_current = filter_by_date_range(sales_delivered, current_year, analysis_month)
    sales_previous = filter_by_date_range(sales_delivered, previous_year, analysis_month)

    # Generate metrics
    metrics = generate_summary_metrics(sales_current, sales_previous)

    st.markdown("---")

    # KPI Row - 4 cards
    kpi_cols = st.columns(4)

    with kpi_cols[0]:
        st.markdown(
            create_metric_card(
                "Total Revenue",
                metrics['total_revenue'],
                metrics['revenue_growth'],
                format_currency_short
            ),
            unsafe_allow_html=True
        )

    with kpi_cols[1]:
        st.markdown(
            create_metric_card(
                "Monthly Growth",
                metrics['monthly_growth'],
                format_func=format_percentage
            ),
            unsafe_allow_html=True
        )

    with kpi_cols[2]:
        st.markdown(
            create_metric_card(
                "Average Order Value",
                metrics['avg_order_value'],
                metrics['aov_growth'],
                format_currency_short
            ),
            unsafe_allow_html=True
        )

    with kpi_cols[3]:
        st.markdown(
            create_metric_card(
                "Total Orders",
                metrics['total_orders'],
                metrics['order_growth'],
                lambda x: f"{x:,}"
            ),
            unsafe_allow_html=True
        )

    st.markdown("---")

    # Charts Grid - 2x2 layout
    chart_row1 = st.columns(2)

    # Revenue Trend Line Chart
    with chart_row1[0]:
        st.subheader("Revenue Trend")

        monthly_revenue_current = calculate_monthly_revenue_trend(sales_current)
        monthly_revenue_previous = calculate_monthly_revenue_trend(sales_previous)

        fig = go.Figure()

        # Current period - solid line
        fig.add_trace(go.Scatter(
            x=monthly_revenue_current['month'],
            y=monthly_revenue_current['price'],
            mode='lines+markers',
            name=f'{current_year}',
            line=dict(color='#1f77b4', width=2),
            marker=dict(size=8)
        ))

        # Previous period - dashed line
        fig.add_trace(go.Scatter(
            x=monthly_revenue_previous['month'],
            y=monthly_revenue_previous['price'],
            mode='lines+markers',
            name=f'{previous_year}',
            line=dict(color='#ff7f0e', width=2, dash='dash'),
            marker=dict(size=8, symbol='square')
        ))

        fig.update_layout(
            xaxis_title="Month",
            yaxis_title="Revenue",
            hovermode='x unified',
            showlegend=True,
            height=400,
            xaxis=dict(gridcolor='lightgray'),
            yaxis=dict(gridcolor='lightgray', tickformat='$,.0f'),
            plot_bgcolor='white'
        )

        # Format y-axis as $300K
        fig.update_yaxes(tickformat="$~s")

        st.plotly_chart(fig, use_container_width=True)

    # Top 10 Categories Bar Chart
    with chart_row1[1]:
        st.subheader("Top 10 Product Categories")

        sales_categories = enrich_with_categories(sales_current, products)
        category_revenue = calculate_revenue_by_category(sales_categories, top_n=10)

        # Create color gradient (light to dark blue)
        max_revenue = category_revenue['price'].max()
        colors = [f'rgba(30, 136, 229, {0.3 + 0.7 * (val / max_revenue)})'
                  for val in category_revenue['price']]

        fig = go.Figure(go.Bar(
            x=category_revenue['price'],
            y=category_revenue['product_category_name'],
            orientation='h',
            marker=dict(color=colors),
            text=[format_currency_short(x) for x in category_revenue['price']],
            textposition='outside'
        ))

        fig.update_layout(
            xaxis_title="Revenue",
            yaxis_title="",
            height=400,
            showlegend=False,
            xaxis=dict(gridcolor='lightgray'),
            plot_bgcolor='white',
            yaxis=dict(autorange="reversed")
        )

        fig.update_xaxes(tickformat="$~s")

        st.plotly_chart(fig, use_container_width=True)

    chart_row2 = st.columns(2)

    # Revenue by State - Choropleth Map
    with chart_row2[0]:
        st.subheader("Revenue by State")

        sales_states = enrich_with_geography(sales_current, orders, customers)
        state_revenue = calculate_revenue_by_state(sales_states)

        fig = px.choropleth(
            state_revenue,
            locations='customer_state',
            color='price',
            locationmode='USA-states',
            scope='usa',
            color_continuous_scale='Blues',
            labels={'price': 'Revenue'}
        )

        fig.update_layout(
            height=400,
            margin=dict(l=0, r=0, t=0, b=0),
            geo=dict(
                showlakes=True,
                lakecolor='rgb(255, 255, 255)'
            )
        )

        st.plotly_chart(fig, use_container_width=True)

    # Satisfaction vs Delivery Time
    with chart_row2[1]:
        st.subheader("Customer Satisfaction by Delivery Speed")

        sales_with_delivery = add_delivery_metrics(sales_current, reviews)
        order_level_data = sales_with_delivery[['order_id', 'delivery_speed', 'review_score']].drop_duplicates()
        order_level_data['delivery_time'] = order_level_data['delivery_speed'].apply(categorize_delivery_speed)
        review_by_speed = calculate_review_by_delivery_speed(order_level_data)

        # Order categories
        category_order = ['1-3 days', '4-7 days', '8+ days']
        review_by_speed['delivery_time'] = pd.Categorical(
            review_by_speed['delivery_time'],
            categories=category_order,
            ordered=True
        )
        review_by_speed = review_by_speed.sort_values('delivery_time')

        fig = go.Figure(go.Bar(
            x=review_by_speed['delivery_time'],
            y=review_by_speed['review_score'],
            marker=dict(color=['#06A77D', '#F0A202', '#D4145A']),
            text=[f"{x:.2f}" for x in review_by_speed['review_score']],
            textposition='outside'
        ))

        fig.update_layout(
            xaxis_title="Delivery Time",
            yaxis_title="Average Review Score",
            height=400,
            showlegend=False,
            yaxis=dict(range=[0, 5], gridcolor='lightgray'),
            plot_bgcolor='white'
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Bottom Row - 2 cards
    bottom_cols = st.columns(2)

    # Calculate delivery metrics
    sales_with_delivery_current = add_delivery_metrics(sales_current, reviews)
    sales_with_delivery_previous = add_delivery_metrics(sales_previous, reviews)

    order_data_current = sales_with_delivery_current[['order_id', 'delivery_speed', 'review_score']].drop_duplicates()
    order_data_previous = sales_with_delivery_previous[['order_id', 'delivery_speed', 'review_score']].drop_duplicates()

    avg_delivery_current = calculate_average_delivery_time(order_data_current)
    avg_delivery_previous = calculate_average_delivery_time(order_data_previous)
    delivery_trend = (avg_delivery_current - avg_delivery_previous) / avg_delivery_previous if avg_delivery_previous > 0 else 0

    avg_review_current = calculate_average_review_score(order_data_current)

    with bottom_cols[0]:
        st.markdown(
            create_metric_card(
                "Average Delivery Time",
                f"{avg_delivery_current:.1f} days",
                delivery_trend * -1  # Invert because lower is better
            ),
            unsafe_allow_html=True
        )

    with bottom_cols[1]:
        stars = "⭐" * int(round(avg_review_current))
        review_html = f"""
        <div class="metric-card">
            <div class="metric-label">Average Review Score</div>
            <div class="metric-value">{avg_review_current:.2f}</div>
            <div style="font-size: 1.5em; margin-top: 10px;">{stars}</div>
        </div>
        """
        st.markdown(review_html, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
