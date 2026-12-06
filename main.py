import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

df=pd.read_excel("ecommerce_orders.xlsx")
pd.set_option("display.max_rows",None)
pd.set_option("display.max_columns",None)
pd.set_option("display.width",None)

df.columns = df.columns.str.strip().str.lower()

text_cols = ["customer_name", "order_id","product","category","payment_method","status"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()
    df[col] = df[col].replace("nan",np.nan)
    df[col] = df[col].str.title()

df["order_date"] = pd.to_datetime(df["order_date"],errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"] , errors = "coerce").astype("Int64")
df["price"] = pd.to_numeric(df["price"] , errors = "coerce")
df["price"] = df.groupby("product")["price"].transform(lambda x : x.fillna(x.median())) #group median
df["price"]= df["price"].fillna(df["price"].median()) #local median
df = df.dropna(subset=["order_date","quantity"])
df = df.drop_duplicates(subset = "order_id")

df["total"] = (df["quantity"] * df["price"]).round(2)
df["order_year"] = df["order_date"].dt.year
df["order_month"] = df["order_date"].dt.to_period("M")

cat_rev = df.groupby("category").agg(revenue = ("total","sum"), items = ("quantity", "sum") ).sort_values("revenue", ascending=False).reset_index()
prod_rev = df.groupby("product").agg(revenue = ("total","sum"),items = ("quantity", "sum") ). sort_values("revenue", ascending = False).reset_index()
monthly_rev = df.groupby("order_month").agg(revenue = ("total","sum"),items = ("quantity", "sum") ). sort_values("revenue", ascending = False).reset_index()
daily_rev = df.groupby("order_date").agg(revenue = ("total","sum"),items = ("quantity", "sum") ).reset_index()
pm = df["payment_method"].value_counts().reset_index()
st = df["status"].value_counts().reset_index()


plt.figure(figsize=(8,5))
plt.bar(cat_rev["category"], cat_rev["revenue"])
plt.title("revenue by category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()

plt.figure(figsize=(10,5))
plt.plot(daily_rev["order_date"],daily_rev["revenue"],marker='o')
plt.xticks(rotation=45)
plt.title("daily revenue")
plt.xlabel("Date")
plt.ylabel("Revenue")


plt.show()
df.to_excel("cleaned_orders.xlsx",index=False)