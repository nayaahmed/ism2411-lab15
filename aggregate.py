"""
REFLECTION QUESTIONS:
1. If someone who never saw this data before looked at my four charts for 10 seconds, I think they could figure out the main point pretty fast because the titles and labels say what is going on. If I were presenting numbers like this in medical sales to a manager, it might be even easier to read if the exact dollar amounts were types right on top of each bar so nobody has to guess from the side axis.
2. 
- Q1 (Region): "Region South drove $608,986.69 in revenue, which is 28.2% above the regional average."
- Q2 (Monthly Trend): "Month 12 was the highest month with $200,429.03 in revenue, which is 25.9% above the monthly averrage."
- Q3 (Order Size Distribution): "The median order size was $144.47 compared to a mean of $412.69, showing that a few large orders pull the average higher."
3. Honestly, the most confusing part was just keeping track of all the little details, like getting all 12 months to show up on the bottom of the line chart, making sure the images actually saved into the charts folder, and writing out what the numbers mean. Doing this practice run helps a lot though because for the capstone (and even looking at sales territory numbers later in medical sales), I'll know to organize my folders first and double-check what the charts are actually saying.

# From the table above, Region South has the highest number of orders (1,439), while Region North has the highest average order value ($457.37).
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1 
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="#2b5c8f")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_rev.iloc[0]["region"]
top_region_rev = region_rev.iloc[0]["revenue"]
avg_region_rev = region_rev["revenue"].mean()
pct_above_reg = ((top_region_rev - avg_region_rev) / avg_region_rev) * 100

print(f"Q1 Takeaway: Region {top_region} generated the highest revenue at ${top_region_rev:,.2f} ({pct_above_reg:.1f}% above the regional average).")

# Exercise 2 
df["month"] = df["order_date"].dt.month
monthly_rev = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(9, 5))
plt.plot(monthly_rev["month"], monthly_rev["revenue"], marker="o", color="#1f77b4", linewidth=2)
plt.title("Month Revenue Trend")
plt.xlabel("month (1 = Jan, 12 = Dec)")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
peak_month = int(peak_row["month"])
peak_rev = peak_row["revenue"]
avg_monthly_rev = monthly_rev["revenue"].mean()
pct_above_month = ((peak_rev - avg_monthly_rev) / avg_monthly_rev) * 100

print(f"Q2 Takeaway: Month {peak_month} was the peak month with ${peak_rev:,.2f}, which is {pct_above_month:.1f}% above the monthly average.")

# Exercise 3
plt.figure(figsize=(8,5))
plt.hist(df["revenue"], bins=20, color="#4a90e2", edgecolor="black")
plt.title("Order Size (Revenue) Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

median_rev = df["revenue"].median()
mean_rev = df["revenue"].mean()
print(f"03 Stats -> Median Order Size: ${median_rev:,.2f} | Mean Order Size: ${mean_rev:,.2f}")

# Exercise 4
cat_col = [c for c in df.columns if c not in ["order_id", "order_date", "customer_id", "region", "quantity_sold", "unit_price", "revenue", "month"]][0]
cat_rev = df.groupby(cat_col)["revenue"].sum().reset_index().sort_values(by="revenue", ascending=True)

plt.figure(figsize=(8, 5))
plt.barh(cat_rev[cat_col], cat_rev["revenue"], color="#2e8b57")
plt.title(f"total Revenue by {cat_col.replace('_', ' ').title()}")
plt.xlabel("Total Revenue ($)")
plt.ylabel(cat_col.replace("_", " ").title())
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Exercise 5
plt.figure(figsize=(8, 5))
sns.barplot(data=region_rev, x="region", y="revenue", hue="region", palette="Blues_d", legend=False)
plt.title("Total Revenue by Region (Seaborn Version)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.close()

# Exercise 6
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_summary["avg_order_value"] = (region_summary["total_revenue"] / region_summary["order_count"]).round(2)
print("\n--- Exercise 6: REGION REVENUE & ORDER COUNT ---")
print(region_summary.to_string(index=False))