import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../Dataset/Sample - Superstore.csv", encoding="latin1")

# sales_region = df.groupby("Region")["Sales"].sum()
# plt.figure(figsize=(8,5))
# plt.bar(sales_region.index, sales_region.values)
# plt.title("Sales by Region")
# plt.xlabel("Region")
# plt.ylabel("Total Sales")
# plt.savefig("../Images/sales_by_region.png")
# plt.show()

# profit_region = df.groupby("Region")["Profit"].sum()
# plt.figure(figsize=(8,5))
# plt.bar(profit_region.index, profit_region.values)
# plt.title("Profit by Region")
# plt.xlabel("Region")
# plt.ylabel("Total Profit")
# plt.savefig("../Images/profit_by_region.png")
# plt.show()

# sales_category = df.groupby("Category")["Sales"].sum()
# plt.figure(figsize=(8,5))
# plt.bar(sales_category.index, sales_category.values)
# plt.title("Sales by Category")
# plt.xlabel("Category")
# plt.ylabel("Total Sales")
# plt.savefig("../Images/sales_by_category.png")
# plt.show()

# profit_category = df.groupby("Category")["Profit"].sum()
# plt.figure(figsize=(8,5))
# plt.bar(profit_category.index, profit_category.values)
# plt.title("Profit by Category")
# plt.xlabel("Category")
# plt.ylabel("Total Profit")
# plt.savefig("../Images/profit_by_category.png")
# plt.show()

# sales_segment = df.groupby("Segment")["Sales"].sum()
# plt.figure(figsize=(7,7))
# plt.pie(
#     sales_segment.values,
#     labels=sales_segment.index,
#     autopct="%1.1f%%",
#     startangle=90
# )
# plt.title("Sales by Segment")
# plt.savefig("../Images/sales_by_segment.png")
# plt.show()

state_sales = (
    df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
plt.figure(figsize=(10,6))
plt.barh(state_sales.index, state_sales.values)
plt.title("Top 10 States by Sales")
plt.xlabel("Sales")
plt.ylabel("State")
plt.savefig("../Images/top10_states_sales.png")
plt.show()

subcategory_sales = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
plt.figure(figsize=(10,6))
plt.barh(subcategory_sales.index, subcategory_sales.values)
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sales")
plt.ylabel("Sub-Category")
plt.savefig("../Images/top10_subcategories_sales.png")
plt.show()

df["Order Date"] = pd.to_datetime(df["Order Date"])
monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
)
monthly_sales.index = monthly_sales.index.astype(str)
plt.figure(figsize=(12,6))
plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("../Images/monthly_sales_trend.png")
plt.show()