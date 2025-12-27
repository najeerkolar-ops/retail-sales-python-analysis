import pandas as pd
import numpy as np
import os
# Disable scientific notation for better readability
pd.options.display.float_format = '{:,.2f}'.format

# -------------------------------
# Step 1: Load the dataset safely
# -------------------------------

try:
    df = pd.read_csv('C:/Users/ASUS/Desktop/Git-Code/retail-sales-python-analysis/data/retail_sales.csv')

except FileNotFoundError:
    print("Dataset not found please check")
    exit()

# -----------------------------------
# Step 2: Basic data understanding
# -----------------------------------

print("\nFirst 5 rows of the dataset: ")
print(df.head())

# Check dataset shape (rows, columns)
print("\nDataset shape:", df.shape)

# Convert order_date column to datetime format

df['order_date'] = pd.to_datetime(df['order_date'])

# -----------------------------------
# Step 3: Overall Business KPIs
# -----------------------------------


# Calculate total sales
total_sales = df['sales_amount'].sum()

# calculate total profit
total_profit = df['profit'].sum()

# profit margine percentage
profit_margin = (total_profit/total_sales) * 100

print("\n--- Overal KPIs ---")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:",round(total_profit, 2))
print("profit Margin:", round(profit_margin, 2))

# -----------------------------------
# Step 4: Regional performance analysis
# -----------------------------------

# Group data by region and calculate sales and profit

region_performance = (
    df.groupby('region')[['sales_amount','profit']]
    .sum()
    .sort_values(by='sales_amount', ascending=False)
)

print("\n--- Sales & Profit by Region---")
print(region_performance)

top_products = (
    df.groupby('product_name') ['sales_amount']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n--- Top 10 Products by Sales ---")
print(top_products)

# Identify loss-making products
loss_products = (
    df.groupby('product_name')['profit']
    .sum()
    .sort_values()
)

print("\n--- Loss Making Products ---")
print(loss_products[loss_products < 0])

# -----------------------------------
# Step 6: Time-based sales analysis
# -----------------------------------

# Create Year-Month column for trend analysis
df['year_month'] = df['order_date'].dt.to_period('M')

# Monthly sales trend
monthly_sales = (
    df.groupby('year_month')['sales_amount']
      .sum()
      .sort_index()
)

print("\n--- Monthly Sales Trend ---")
print(monthly_sales)

# -----------------------------------
# Step 7: Save business insights to a file
# -----------------------------------

# Ensure output folder exists
os.makedirs('output', exist_ok=True)

with open('output/summary_insights.txt', 'w') as file:
    file.write("Retail Sales Analysis - Key Insights\n")
    file.write("----------------------------------\n")
    file.write(f"Total Sales: {round(total_sales, 2)}\n")
    file.write(f"Total Profit: {round(total_profit, 2)}\n")
    file.write(f"Profit Margin (%): {round(profit_margin, 2)}\n\n")

    file.write("Sales & Profit by Region:\n")
    file.write(region_performance.to_string())
    file.write("\n\nTop 10 Products by Sales:\n")
    file.write(top_products.to_string())
    file.write("\n\nLoss Making Products:\n")
    file.write(loss_products[loss_products < 0].to_string())

print("\n Business insights saved to output/summary_insights.txt")