#aggregate.py
#Author: Keerthana Pallela
#Module 15 Lab: Aggregate & Chart — Capstone Warm-up


# Self-assessment Questions
# 1. Yes, you can. Each chart has a descriptive title, labeled axes, and a chart type suited to the data. 
# The regional bar chart allows a quick comparison of revenue performance and identifies South as the top
# region. The monthly line chart shows the revenue trend and December peak. The histogram shows a right-skewed
# distribution of order values, and the weekday bar chart compares average order value (AOV), with Thursday highest.
# To improve readability, I would add data labels to the bar charts, use month names instead of numbers, and mark the mean 
# and median on the histogram for quixker access.
#
# 2. Findings as numbers with context:
#    Q1: Region South drove $577,070.57 in revenue, which is 28.9% above the average.
#    Q2: Month 12 drove $198,798.23 in revenue, which is 31.2% above the average.
#    Q3: The mean order was $388.70, compared with a median of $143.00.
# 
# 3. What felt difficult or unclear?
# The hardest part of this lab was setting up my project, including working in the correct folder, using the terminal, installing 
# libraries for the right Python version, and uploading files to GitHub. The capstone will be more challenging because it uses a
# messy dataset of about 5,000 rows that I have to clean before analyzing, including bad dates, money stored as text, category typos, 
# duplicates, missing values, and impossible values. I will also need to choose three to five business questions, state my findings as 
# numbers with context, write a short PDF report, and record a video of five minutes or less. To prepare, I will inspect the data first,
# document each cleaning decision, confirm that my script runs from top to bottom, and upload my work to GitHub as I go instead of all at once. 


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
print(df.head())
print(df.dtypes)

# Dates load as text, so convert them before using .dt
df["order_date"] = pd.to_datetime(df["order_date"])

# ============================================================
# Exercise 1: Which region brings in the most revenue?
# ============================================================
print("---- Exercise 1: Revenue by Region ----")


by_region = (df.groupby("region")["revenue"].sum()
             .reset_index().sort_values("revenue", ascending=False))
print(by_region)

plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

top = by_region.iloc[0]
print(f"The top region is {top['region']} with ${top['revenue']:,.2f} in revenue.")

# ============================================================
# Exercise 2: How does revenue change from month to month?
# ============================================================
print("---- Exercise 2: Monthly Revenue Trend ----")

df["month"] = df["order_date"].dt.month
# reindex keeps all 12 months, using 0 for a month with no sales
monthly = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)
print(monthly)

plt.figure(figsize=(10, 5))
plt.plot(monthly.index, monthly.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

peak_month = monthly.idxmax() # finds the month with the highest value from the monthly data.
month_pct = (monthly.max() - monthly.mean()) / monthly.mean() * 100
print(f"Month {peak_month} was the peak with ${monthly.max():,.2f}, "
      f"{month_pct:.1f}% above the monthly average.")


# ============================================================
# Exercise 3: What does a typical order look like?
# ============================================================
print("---- Exercise 3: Order Size Distribution ----")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="seagreen", edgecolor="black")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

median = df["revenue"].median()
mean = df["revenue"].mean()
skew = df["revenue"].skew()
print(f"Median order size: ${median:,.2f}")
print(f"Mean order size: ${mean:,.2f}")

if skew > 0.5:
    print("The distribution is right-skewed: large orders pull the mean up, so use the median for a typical order.")
elif skew < -0.5:
    print("The distribution is left-skewed: small orders pull the mean down, so use the median for a typical order.")
else:
    print("The distribution is approximately symmetric so the mean is a fair typical order.")


# ============================================================
# Exercise 4: Which day of the week has the largest average order?
# ============================================================
print("---- Exercise 4: Average Order Value by Weekday ----")

# Business question: Which day of the week has the highest average order value?
# Why it matters: it can guide when to run promotions or schedule more staff.
# Chart type: a bar chart, because weekdays are separate categories
# and bar heights make their averages easy to compare.
days = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]
df["weekday"] = df["order_date"].dt.day_name()
weekday_avg = df.groupby("weekday")["revenue"].mean().reindex(days).dropna()
print(weekday_avg)

plt.figure(figsize=(9, 5))
plt.bar(weekday_avg.index, weekday_avg.values, color="darkorange")
plt.title("Average Order Value by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print(f"{weekday_avg.idxmax()} has the highest average order value "
      f"at ${weekday_avg.max():,.2f}.")

# ============================================================
# Exercise 5: Can Seaborn show the order distribution? (replaces Q3)
# ============================================================
print("---- Exercise 5: Seaborn Version ----")

# Difference: Seaborn can add a smooth density curve with kde=True,
# which shows the shape more clearly than the bars alone.
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, kde=True, color="seagreen")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()
print("Saved the Seaborn histogram.")

# ============================================================
# Exercise 6: Which region has the most and the largest orders?
# ============================================================
print("---- Exercise 6: Multiple Aggregations ----")

summary = df.groupby("region").agg({"revenue": "sum", "order_id": "count"})
summary = summary.sort_values("revenue", ascending=False)
print(summary)

avg_order = summary["revenue"] / summary["order_id"]
print(f"Most orders: {summary['order_id'].idxmax()}")
print(f"Highest average order value: {avg_order.idxmax()} (${avg_order.max():,.2f})")

# Which region has the most orders? Most orders: South   
# Which has the highest average order value (total revenue/ order count? Highest average order value: North at $423.57


print("---- Exercise 7: Notebook tidy-Up ----")
print("Section comment blocks added.")


