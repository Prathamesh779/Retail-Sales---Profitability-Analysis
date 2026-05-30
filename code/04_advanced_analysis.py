import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create visuals folder
os.makedirs("visuals", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_superstore.csv")

# Set style
sns.set_style("whitegrid")

# -----------------------------------
# 1. Monthly Sales Trend
# -----------------------------------

# Convert order date
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Extract month-year
df['Month-Year'] = df['Order Date'].dt.to_period('M')

monthly_sales = df.groupby('Month-Year')['Sales'].sum()

plt.figure(figsize=(12,5))

monthly_sales.plot()

plt.title("Monthly Sales Trend")
plt.xlabel("Month-Year")
plt.ylabel("Sales")

plt.savefig("visuals/monthly_sales_trend.png", bbox_inches='tight')

plt.show()

# -----------------------------------
# 2. Top 10 Customers by Sales
# -----------------------------------

top_customers = (
    df.groupby('Customer Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))

sns.barplot(
    x=top_customers.values,
    y=top_customers.index
)

plt.title("Top 10 Customers by Sales")
plt.xlabel("Sales")
plt.ylabel("Customer")

plt.savefig("visuals/top_customers.png", bbox_inches='tight')

plt.show()

# -----------------------------------
# 3. Loss-Making Products
# -----------------------------------

loss_products = (
    df.groupby('Sub-Category')['Profit']
    .sum()
    .sort_values()
    .head(10)
)

plt.figure(figsize=(10,5))

sns.barplot(
    x=loss_products.values,
    y=loss_products.index
)

plt.title("Top Loss-Making Sub-Categories")
plt.xlabel("Profit")
plt.ylabel("Sub-Category")

plt.savefig("visuals/loss_making_products.png", bbox_inches='tight')

plt.show()

print("\nAdvanced analysis completed and charts saved.")