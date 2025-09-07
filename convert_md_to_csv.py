import pandas as pd

# Load CSV file (make sure it's in the same folder as your Python file)
df = pd.read_csv("ecommerce_sales_clean.csv")

# Show first 5 rows
print(df.head())

# Shape of dataset
print("Rows, Columns:", df.shape)

# Column info
print(df.info())

# Summary statistics
print(df.describe())

# Check for missing values
print(df.isnull().sum())

# Calculate Total Sales = Quantity * UnitPrice - Discount
df["TotalSales"] = (df["Quantity"] * df["UnitPrice"]) * (1 - df["Discount"]/100)

# Calculate Profit = (UnitPrice - CostPrice) * Quantity
df["Profit"] = (df["UnitPrice"] - df["CostPrice"]) * df["Quantity"]

print(df[["OrderID", "TotalSales", "Profit"]].head())
# 1. Total revenue
print("Total Revenue:", df["TotalSales"].sum())

# 2. Total profit
print("Total Profit:", df["Profit"].sum())

# 3. Best-selling product
print(df.groupby("Product")["Quantity"].sum().sort_values(ascending=False).head(5))

# 4. Best region by sales
print(df.groupby("Region")["TotalSales"].sum().sort_values(ascending=False))

# 5. Category with highest profit
print(df.groupby("Category")["Profit"].sum().sort_values(ascending=False))
import matplotlib.pyplot as plt

# Sales by Region
df.groupby("Region")["TotalSales"].sum().plot(kind="bar", title="Sales by Region")
plt.show()

# Profit by Category
df.groupby("Category")["Profit"].sum().plot(kind="bar", color="orange", title="Profit by Category")
plt.show()

# Top 5 Products by Sales
df.groupby("Product")["TotalSales"].sum().sort_values(ascending=False).head(5).plot(kind="barh", title="Top 5 Products by Sales")
plt.show()
# ...existing code...

# Monthly Sales Trend
df["OrderDate"] = pd.to_datetime(df["OrderDate"], dayfirst=True, errors='coerce')
monthly_sales = df.groupby(df["OrderDate"].dt.to_period("M"))["TotalSales"].sum()
print("Monthly Sales Trend:")
print(monthly_sales)
monthly_sales.plot(title="Monthly Sales Trend")
plt.show()

# Top 5 Customers by Revenue
top_customers = df.groupby("CustomerID")["TotalSales"].sum().sort_values(ascending=False).head(5)
print("Top 5 Customers by Revenue:")
print(top_customers)

# Average Discount by Category
avg_discount = df.groupby("Category")["Discount"].mean().sort_values(ascending=False)
print("Average Discount by Category:")
print(avg_discount)

# Profit Margin Analysis
df["ProfitMargin"] = df["Profit"] / df["TotalSales"]
profit_margin_by_category = df.groupby("Category")["ProfitMargin"].mean().sort_values(ascending=False)
print("Average Profit Margin by Category:")
print(profit_margin_by_category)
# ...existing code...

# 1. Sales Distribution by Category (Pie Chart)
category_sales = df.groupby("Category")["TotalSales"].sum()
category_sales.plot(kind="pie", autopct='%1.1f%%', title="Sales Distribution by Category")
plt.ylabel("")
plt.show()

# 2. Profit Trend Over Time (Line Chart)
profit_trend = df.groupby(df["OrderDate"].dt.to_period("M"))["Profit"].sum()
profit_trend.plot(kind="line", marker="o", title="Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.show()

# 3. Average Unit Price by Product (Bar Chart)
avg_price_product = df.groupby("Product")["UnitPrice"].mean().sort_values(ascending=False).head(10)
avg_price_product.plot(kind="bar", color="green", title="Top 10 Products by Avg. Unit Price")
plt.ylabel("Average Unit Price")
plt.show()

# 4. Top Regions by Profit (Bar Chart)
region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)
region_profit.plot(kind="bar", color="purple", title="Profit by Region")
plt.ylabel("Profit")
plt.show()

# 5. Correlation Heatmap (UnitPrice, CostPrice, Quantity, Discount, Profit)
import seaborn as sns
corr = df[["UnitPrice", "CostPrice", "Quantity", "Discount", "Profit"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 6. Sales and Profit by Month (Dual Bar Chart)
monthly = df.groupby(df["OrderDate"].dt.to_period("M"))[["TotalSales", "Profit"]].sum()
monthly.plot(kind="bar", title="Monthly Sales & Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.show()

# 7. Top 5 Products by Profit
top_profit_products = df.groupby("Product")["Profit"].sum().sort_values(ascending=False).head(5)
top_profit_products.plot(kind="barh", color="red", title="Top 5 Products by Profit")
plt.xlabel("Profit")
plt.show()

# ...existing code...