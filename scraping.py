import requests
import pandas as pd
import matplotlib.pyplot as plt
import time

url="https://discoverpilgrim.com/products.json?limit=250"
headers={"User-Agent":"Mozilla/5.0"}
response=requests.get(url,headers=headers)
if response.status_code!=200:
    print(f"Failed to fetch data. Status code: {response.status_code}")
    exit()
products=response.json().get("products",[])
all_products=[]
for item in products:
    title=item.get("title","N/A")
    price=item["variants"][0].get("price",0) if item.get("variants") else "N/A"
    category=item.get("product_type") or "Uncategorized"
    variants=item.get("variants",[])
    all_products.append({
        "Product Name": title,
        "Price (INR)": price,
        "Category": category
    })


df=pd.DataFrame(all_products).drop_duplicates()
df["Price (INR)"]=pd.to_numeric(df["Price (INR)"],errors='coerce')
df.to_csv("pilgrim_catalog_cleaned.csv",index=False,encoding='utf-8')

print("\n--- SCRAPING & PRICING SUMMARY ---")
print(f"Total products scraped: {len(df)}")
print(f"Average price: {df['Price (INR)'].mean():.2f}")
print(f"Most expensive product: {df.loc[df['Price (INR)'].idxmax()]['Product Name']} ({df['Price (INR)'].max():.2f} INR)")

plt.figure(figsize=(12,6))
df['Category'].value_counts().head(8).plot(kind='bar', color='skyblue')
plt.title("Top Product Categories - Pilgrim Catalog")
plt.xlabel("Category")
plt.ylabel("Count")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
print("Saved cleaned data to 'pilgrim_catalog_cleaned.csv' and displayed category distribution chart.")
