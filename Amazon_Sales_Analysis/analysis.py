import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import random

# --- STEP 1: DATA GENERATION ---
print("🛒 Generating E-Commerce Data...")
random.seed(42)
products = {'iPhone': 80000, 'Laptop': 60000, 'Headphones': 2000, 'Monitor': 15000}
cities = ['Mumbai', 'Delhi', 'Bangalore', 'Pune']
data = []

for i in range(2000):
    prod = random.choice(list(products.keys()))
    price = products[prod]
    qty = random.randint(1, 3)
    city = random.choice(cities)
    data.append([prod, price, qty, city, price*qty])

df = pd.DataFrame(data, columns=['Product', 'Price', 'Qty', 'City', 'Total_Value'])
df.to_csv('amazon_sales.csv', index=False)
print("✅ Data Created!")

# --- STEP 2: ANALYSIS ---
# A. Top Selling Products (Revenue)
top_prod = df.groupby('Product')['Total_Value'].sum().sort_values(ascending=False)
print("\n💰 Top Revenue Products:\n", top_prod)

# B. City Wise Sales
city_sales = df.groupby('City')['Total_Value'].sum()

# --- STEP 3: VISUALIZATION ---
plt.figure(figsize=(8, 5))
city_sales.plot(kind='bar', color=['orange', 'green', 'blue', 'red'])
plt.title("City Wise Sales Revenue")
plt.ylabel("Total Revenue (INR)")
plt.xlabel("City")
plt.xticks(rotation=0)
plt.grid(axis='y')
print("📊 Graph Generated!")
plt.show()