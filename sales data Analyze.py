import pandas as pd
import numpy as np

df = pd.read_csv("sales_data.csv")

df['Date'] = pd.to_datetime(df['Date'])

df['Revenue'] = df['Quantity'] * df['Price']

df = df.dropna()

total_revenue = df['Revenue'].sum()
print("Total Revenue:", total_revenue)

avg_sales = df['Revenue'].mean()
print("Average Sales:", avg_sales)

df['Month'] = df['Date'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Revenue'].sum()
print("\nMonthly Sales:\n", monthly_sales)

top_products = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print("\nTop Products:\n", top_products)
