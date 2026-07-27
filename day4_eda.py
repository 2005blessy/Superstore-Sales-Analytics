import pandas as pd
df = pd.read_csv("../Dataset/Sample - Superstore.csv", encoding="latin1")

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 50)

print("\nTotal Sales:")
print(df["Sales"].sum())

print("\nTotal Profit:")
print(df["Profit"].sum())

print("\nAverage Sales:")
print(df["Sales"].mean())

print("\nAverage Profit:")
print(df["Profit"].mean())


print("\n" + "=" * 50)
print("Sales by Region")
print("=" * 50)
sales_region = df.groupby("Region")["Sales"].sum()
print(sales_region)

print("\n" + "=" * 50)
print("Sales by Category")
print("=" * 50)
sales_category = df.groupby("Category")["Sales"].sum()
print(sales_category)

print("\n" + "=" * 50)
print("Sales by Segment")
print("=" * 50)
sales_segment = df.groupby("Segment")["Sales"].sum()
print(sales_segment)

print("\n" + "=" * 50)
print("Profit by Region")
print("=" * 50)
profit_region = df.groupby("Region")["Profit"].sum()
print(profit_region)

print("\n" + "=" * 50)
print("Profit by Category")
print("=" * 50)
profit_category = df.groupby("Category")["Profit"].sum()
print(profit_category)

print("\n" + "=" * 50)
print("Profit by Segment")
print("=" * 50)
profit_segment = df.groupby("Segment")["Profit"].sum()
print(profit_segment)

print("\n" + "=" * 50)
print("Top 10 States by Sales")
print("=" * 50)
state_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
print(state_sales.head(10))

print("\n" + "=" * 50)
print("Top 10 States by Profit")
print("=" * 50)
state_profit = df.groupby("State")["Profit"].sum().sort_values(ascending=False)
print(state_profit.head(10))

print("\n" + "=" * 50)
print("Top 10 Sub-Categories by Sales")
print("=" * 50)

subcategory_sales = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)

print(subcategory_sales.head(10))

print("\n" + "=" * 50)
print("Top 10 Sub-Categories by Profit")
print("=" * 50)

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False)

print(subcategory_profit.head(10))

print("\n" + "=" * 50)
print("Bottom 10 Sub-Categories by Profit")
print("=" * 50)

print(subcategory_profit.tail(10))