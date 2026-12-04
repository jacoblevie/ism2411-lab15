#1. Look at each of your four charts. If someone who had never seen this dataset looked at them for 10 seconds, could they state the key finding? If not, what needs to change — the chart type, the labels, or the title?

#   Yes, someone could. The charts are pretty clear on what they show.

#2. The capstone requires you to state your findings as numbers with context: "Region X drove $Y in revenue, which is Z% above the average." Practice writing that sentence for each of your three required charts.

#   1. South region had the most revenue, around 600,000.
#   2. Revenue peaked in month 12, around 200,000.
#   3. The median order size was around 100, while the mean order size was around 200.

#3. This lab is the capstone dress rehearsal. What felt difficult or unclear? Note it now — the capstone is a longer version of exactly this workflow, and Module 16 gives you dedicated time to finish.

#   Since seaborn and matplotlib are relatively new, that was the most difficult part. With more practice, I think I'll be able to manage it.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Exercise 1: 
# Business question: Which region drives the most revenue? 
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8,5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_region.png", dpi=150)
plt.show()
print("Top region:", by_region.iloc[0]["region"],
      f"${by_region.iloc[0]['revenue']:,.0f}")

# Exercise 2: 
# Business question: How does revenue trend by month? 
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Revenue ($)")
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig("charts/q2_monthly.png", dpi=150)
plt.show()

# Exercise 3: What does the order size distribution look like? 
plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], bins=30, kde=True, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)"); plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/q3_distribution.png", dpi=150)
plt.show()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")

# Exercise 4: Your own business question: How does revenue compare across each product category?
# This could be useful because you can see which products are performing better than others and make decisions on what to keep producing and what to discontinue.
by_pc = df.groupby("product_category")["revenue"].sum().reset_index()
plt.figure(figsize=(8,5))
plt.bar(by_pc["product_category"], by_pc["revenue"], color="#fbbf24")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category"); plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_product_category_revenue.png", dpi=150)
plt.show()

# Exercise 5: Use Seaborn
# I chose plot 3 to use seaborn on. 
# One difference of the seaborn code is that it uses the sns.histplot function instead of plt.hist, which has a kde parameter that adds a smoothed estimate of the distribution. 
# Additionally, seaborn automatically applies a more visually appealing style to the plot, including color palettes and gridlines.

# Exercise 6: Multiple Aggregations
#both total revenue and order count by region
by_region_multi = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()
print(by_region_multi)

# Exercise 7: Business questions: Listed before each exercise.