"""
Sales Analytics - Data Cleaning, EDA, and KPI Extraction
Business Analyst Portfolio Project
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# 1. DATA LOADING AND CLEANING
# ============================================================================

print("=" * 80)
print("SALES ANALYTICS - DATA PROCESSING")
print("=" * 80)

# Load the dataset
print("\n[1] Loading dataset...")
df = pd.read_csv('../sales_data_sample.csv', encoding='latin-1')

print(f"   Original dataset shape: {df.shape}")
print(f"   Columns: {list(df.columns)}")

# Data cleaning
print("\n[2] Cleaning data...")

# Convert ORDERDATE to datetime
df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE'], errors='coerce')

# Remove rows with missing critical data
initial_rows = len(df)
df = df.dropna(subset=['ORDERDATE', 'SALES', 'QUANTITYORDERED', 'PRICEEACH'])
print(f"   Removed {initial_rows - len(df)} rows with missing critical data")

# Ensure numeric columns are correct type
numeric_cols = ['QUANTITYORDERED', 'PRICEEACH', 'SALES', 'MSRP', 'ORDERLINENUMBER']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Remove any negative or zero sales (data quality check)
df = df[df['SALES'] > 0]
df = df[df['QUANTITYORDERED'] > 0]

# Create additional useful columns
df['YEAR_MONTH'] = df['ORDERDATE'].dt.to_period('M')
df['YEAR'] = df['ORDERDATE'].dt.year
df['MONTH'] = df['ORDERDATE'].dt.month
df['QUARTER'] = df['ORDERDATE'].dt.quarter

# Calculate profit margin (assuming 30% margin for analysis - adjust if you have actual cost data)
df['PROFIT_MARGIN'] = df['SALES'] * 0.30
df['PROFIT'] = df['PROFIT_MARGIN']

print(f"   Clean dataset shape: {df.shape}")
print(f"   Date range: {df['ORDERDATE'].min()} to {df['ORDERDATE'].max()}")

# ============================================================================
# 2. EXPLORATORY DATA ANALYSIS
# ============================================================================

print("\n[3] Performing Exploratory Data Analysis...")

# Basic statistics
print("\n   Basic Statistics:")
print(f"   - Total Records: {len(df):,}")
print(f"   - Total Revenue: ${df['SALES'].sum():,.2f}")
print(f"   - Average Order Value: ${df['SALES'].mean():,.2f}")
print(f"   - Total Orders: {df['ORDERNUMBER'].nunique():,}")
print(f"   - Unique Customers: {df['CUSTOMERNAME'].nunique():,}")
print(f"   - Unique Products: {df['PRODUCTCODE'].nunique():,}")
print(f"   - Product Lines: {df['PRODUCTLINE'].nunique()}")

# ============================================================================
# 3. KPI CALCULATIONS
# ============================================================================

print("\n[4] Calculating Key Performance Indicators...")

# Overall KPIs
total_revenue = df['SALES'].sum()
total_orders = df['ORDERNUMBER'].nunique()
total_customers = df['CUSTOMERNAME'].nunique()
avg_order_value = df.groupby('ORDERNUMBER')['SALES'].sum().mean()
total_quantity = df['QUANTITYORDERED'].sum()

# Monthly Trends
monthly_revenue = df.groupby('YEAR_MONTH')['SALES'].sum().reset_index()
monthly_revenue.columns = ['YEAR_MONTH', 'REVENUE']
monthly_revenue['YEAR_MONTH'] = monthly_revenue['YEAR_MONTH'].astype(str)

# Product Performance
product_performance = df.groupby('PRODUCTLINE').agg({
    'SALES': ['sum', 'mean', 'count'],
    'QUANTITYORDERED': 'sum'
}).reset_index()
product_performance.columns = ['PRODUCTLINE', 'TOTAL_REVENUE', 'AVG_REVENUE', 'ORDER_COUNT', 'TOTAL_QUANTITY']
product_performance = product_performance.sort_values('TOTAL_REVENUE', ascending=False)

# Region Performance
region_performance = df.groupby('TERRITORY').agg({
    'SALES': ['sum', 'mean'],
    'ORDERNUMBER': 'nunique',
    'CUSTOMERNAME': 'nunique'
}).reset_index()
region_performance.columns = ['TERRITORY', 'TOTAL_REVENUE', 'AVG_ORDER_VALUE', 'TOTAL_ORDERS', 'UNIQUE_CUSTOMERS']
region_performance = region_performance.sort_values('TOTAL_REVENUE', ascending=False)

# Country Performance (Top 10)
country_performance = df.groupby('COUNTRY').agg({
    'SALES': 'sum',
    'ORDERNUMBER': 'nunique',
    'CUSTOMERNAME': 'nunique'
}).reset_index()
country_performance.columns = ['COUNTRY', 'TOTAL_REVENUE', 'TOTAL_ORDERS', 'UNIQUE_CUSTOMERS']
country_performance = country_performance.sort_values('TOTAL_REVENUE', ascending=False).head(10)

# Customer Segments (by Deal Size)
deal_size_performance = df.groupby('DEALSIZE').agg({
    'SALES': ['sum', 'mean', 'count'],
    'ORDERNUMBER': 'nunique',
    'CUSTOMERNAME': 'nunique'
}).reset_index()
deal_size_performance.columns = ['DEALSIZE', 'TOTAL_REVENUE', 'AVG_ORDER_VALUE', 'TRANSACTION_COUNT', 'TOTAL_ORDERS', 'UNIQUE_CUSTOMERS']

# Top Customers
top_customers = df.groupby('CUSTOMERNAME').agg({
    'SALES': 'sum',
    'ORDERNUMBER': 'nunique',
    'QUANTITYORDERED': 'sum'
}).reset_index()
top_customers.columns = ['CUSTOMERNAME', 'TOTAL_REVENUE', 'TOTAL_ORDERS', 'TOTAL_QUANTITY']
top_customers = top_customers.sort_values('TOTAL_REVENUE', ascending=False).head(10)

# Top Products
top_products = df.groupby('PRODUCTCODE').agg({
    'SALES': 'sum',
    'QUANTITYORDERED': 'sum',
    'ORDERNUMBER': 'nunique'
}).reset_index()
top_products.columns = ['PRODUCTCODE', 'TOTAL_REVENUE', 'TOTAL_QUANTITY', 'TOTAL_ORDERS']
top_products = top_products.sort_values('TOTAL_REVENUE', ascending=False).head(10)

# Order Status Analysis
status_analysis = df.groupby('STATUS').agg({
    'SALES': 'sum',
    'ORDERNUMBER': 'nunique'
}).reset_index()
status_analysis.columns = ['STATUS', 'TOTAL_REVENUE', 'ORDER_COUNT']
status_analysis['REVENUE_PCT'] = (status_analysis['TOTAL_REVENUE'] / status_analysis['TOTAL_REVENUE'].sum() * 100).round(2)

# Year-over-Year Growth
yearly_revenue = df.groupby('YEAR')['SALES'].sum().reset_index()
yearly_revenue['YOY_GROWTH'] = yearly_revenue['SALES'].pct_change() * 100

# Quarterly Performance
quarterly_performance = df.groupby(['YEAR', 'QUARTER']).agg({
    'SALES': 'sum',
    'ORDERNUMBER': 'nunique'
}).reset_index()
quarterly_performance.columns = ['YEAR', 'QUARTER', 'TOTAL_REVENUE', 'TOTAL_ORDERS']

print("   ✓ KPIs calculated successfully")

# ============================================================================
# 4. EXPORT CLEAN DATA FOR TABLEAU
# ============================================================================

print("\n[5] Exporting clean data for Tableau...")

# Export main clean dataset
df_clean = df.copy()
df_clean.to_csv('clean_sales.csv', index=False)
print(f"   ✓ Exported clean_sales.csv ({len(df_clean):,} rows)")

# Export KPI summary tables
monthly_revenue.to_csv('kpi_monthly_revenue.csv', index=False)
product_performance.to_csv('kpi_product_performance.csv', index=False)
region_performance.to_csv('kpi_region_performance.csv', index=False)
country_performance.to_csv('kpi_country_performance.csv', index=False)
deal_size_performance.to_csv('kpi_deal_size_performance.csv', index=False)
top_customers.to_csv('kpi_top_customers.csv', index=False)
top_products.to_csv('kpi_top_products.csv', index=False)
status_analysis.to_csv('kpi_status_analysis.csv', index=False)
yearly_revenue.to_csv('kpi_yearly_revenue.csv', index=False)
quarterly_performance.to_csv('kpi_quarterly_performance.csv', index=False)

print("   ✓ Exported all KPI summary tables")

# ============================================================================
# 5. SUMMARY REPORT
# ============================================================================

print("\n" + "=" * 80)
print("ANALYSIS SUMMARY")
print("=" * 80)

print(f"\n📊 OVERALL METRICS:")
print(f"   Total Revenue: ${total_revenue:,.2f}")
print(f"   Total Orders: {total_orders:,}")
print(f"   Total Customers: {total_customers:,}")
print(f"   Average Order Value: ${avg_order_value:,.2f}")
print(f"   Total Units Sold: {total_quantity:,}")

print(f"\n📈 TOP PRODUCT LINES BY REVENUE:")
for idx, row in product_performance.head(5).iterrows():
    print(f"   {row['PRODUCTLINE']}: ${row['TOTAL_REVENUE']:,.2f} ({row['ORDER_COUNT']:,} orders)")

print(f"\n🌍 TOP REGIONS BY REVENUE:")
for idx, row in region_performance.head(5).iterrows():
    print(f"   {row['TERRITORY']}: ${row['TOTAL_REVENUE']:,.2f} ({row['TOTAL_ORDERS']:,} orders)")

print(f"\n👥 TOP CUSTOMERS BY REVENUE:")
for idx, row in top_customers.head(5).iterrows():
    print(f"   {row['CUSTOMERNAME']}: ${row['TOTAL_REVENUE']:,.2f} ({row['TOTAL_ORDERS']} orders)")

print(f"\n📅 YEARLY REVENUE:")
for idx, row in yearly_revenue.iterrows():
    growth = f" ({row['YOY_GROWTH']:.1f}% YoY)" if not pd.isna(row['YOY_GROWTH']) else ""
    print(f"   {int(row['YEAR'])}: ${row['SALES']:,.2f}{growth}")

print(f"\n⚠️  ORDER STATUS BREAKDOWN:")
for idx, row in status_analysis.iterrows():
    print(f"   {row['STATUS']}: ${row['TOTAL_REVENUE']:,.2f} ({row['REVENUE_PCT']:.1f}% of total)")

print("\n" + "=" * 80)
print("✅ Analysis complete! Files ready for Tableau import.")
print("=" * 80)

