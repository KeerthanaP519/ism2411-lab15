#aggregate.py
#Author: Keerthana Pallela
#Module 15 Lab: Aggregate & Chart — Capstone Warm-up

import pandas as pd

df = pd.read_csv("data/clean_sales.csv")
print(df.head())
print(df.dtypes)

# import matplotlib.pyplot as plt
# plt.savefig("charts/q1_revenue_by_region.png", dpi=150) ######
# plt.show

# import pandas as pd

# df = pd.read_csv("data/clean_sales.csv")

# print(df.groupby("region")["revenue"].sum().reset_index())

# print(df["order_date"].dt.month)

# print(df.info())

# df["month"] = df["order_date"].dt.month

# print(df.info())

# by_region = df.groupby("region").agg({"revenue":"sum","order_id": "count"}).resest_index()

# by_region["aov"] = by_region["revenue"] / by_region["order_id"]

# print(by_region.sort_values("aov", ascending=False))

# by_region = (df.groupby("region")['revenue'].sum()
#              .reset_index().sort_values('revenue', ascending=Flase)

# print(by_region)


# # telel claus to use clasue seborn 
