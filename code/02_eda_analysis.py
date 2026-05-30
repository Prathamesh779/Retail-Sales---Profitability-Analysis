import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_superstore.csv")

# -------------------------------
# Total Sales and Profit
# -------------------------------

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)

# -------------------------------
# Sales by Category
# -------------------------------

sales_by_category = df.groupby('Category')['Sales'].sum()

print("\nSales by Category:")
print(sales_by_category)

# Save to CSV
sales_by_category.to_csv("data/sales_by_category.csv")

# -------------------------------
# Profit by Category
# -------------------------------

profit_by_category = df.groupby('Category')['Profit'].sum()

print("\nProfit by Category:")
print(profit_by_category)

# Save to CSV
profit_by_category.to_csv("data/profit_by_category.csv")

# -------------------------------
# Top 10 States by Sales
# -------------------------------

top_states = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(10)

print("\nTop 10 States by Sales:")
print(top_states)

# Save to CSV
top_states.to_csv("data/top_states_sales.csv")

print("\nEDA files saved successfully.")