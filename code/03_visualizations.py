import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create visuals folder automatically
os.makedirs("visuals", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_superstore.csv")

# Set chart style
sns.set_style("whitegrid")

# -----------------------------------
# 1. Top 10 States by Sales
# -----------------------------------

top_states = (
    df.groupby('State')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))

sns.barplot(
    x=top_states.index,
    y=top_states.values
)

plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Sales")
plt.xticks(rotation=45)

# Save chart
plt.savefig("visuals/top_states_sales.png", bbox_inches='tight')

plt.show()

# -----------------------------------
# 2. Profit by Category
# -----------------------------------

profit_category = (
    df.groupby('Category')['Profit']
    .sum()
)

plt.figure(figsize=(8,5))

sns.barplot(
    x=profit_category.index,
    y=profit_category.values
)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

# Save chart
plt.savefig("visuals/profit_by_category.png", bbox_inches='tight')

plt.show()

# -----------------------------------
# 3. Discount vs Profit
# -----------------------------------

plt.figure(figsize=(8,5))

sns.scatterplot(
    x=df['Discount'],
    y=df['Profit']
)

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

# Save chart
plt.savefig("visuals/discount_vs_profit.png", bbox_inches='tight')

plt.show()

print("\nAll charts saved successfully.")