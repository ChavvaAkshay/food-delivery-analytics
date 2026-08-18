"""
Food Delivery App Analytics (Zomato/Swiggy-style)
Loads orders.csv, analyzes demand patterns, cuisine trends, peak hours,
platform comparison, and delivery-time impact on ratings.
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

plt.rcParams["figure.dpi"] = 110

df = pd.read_csv("orders.csv", parse_dates=["order_date"])
assert df.isnull().sum().sum() == 0, "Unexpected missing values"

report = []
def log(line=""):
    print(line)
    report.append(line)

log("=" * 62)
log("FOOD DELIVERY APP ANALYTICS — SUMMARY REPORT")
log("=" * 62)
log(f"Total orders analyzed: {len(df):,}")
log(f"Date range: {df['order_date'].min().date()} to {df['order_date'].max().date()}")
log(f"Total GMV (final amount): ₹{df['final_amount'].sum():,.2f}")
log(f"Average order value: ₹{df['final_amount'].mean():,.2f}")
log(f"Average delivery time: {df['delivery_time_min'].mean():.1f} min")
log(f"Average customer rating: {df['customer_rating'].mean():.2f} / 5")
log("")

# ---------- 1. Orders by cuisine ----------
cuisine_orders = df["cuisine"].value_counts()
cuisine_rev = df.groupby("cuisine")["final_amount"].sum().sort_values(ascending=False)
log("Top cuisines by revenue:")
for c, v in cuisine_rev.items():
    log(f"  {c:<15} ₹{v:,.2f}  ({cuisine_orders[c]} orders)")
log("")

fig, ax = plt.subplots(figsize=(7.5, 4.5))
cuisine_rev.plot(kind="bar", ax=ax, color="#E14D2A")
ax.set_title("Revenue by Cuisine Type")
ax.set_ylabel("Revenue (₹)")
ax.set_xlabel("")
ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("{x:,.0f}"))
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig("chart_cuisine_revenue.png")
plt.close()

# ---------- 2. Peak order hours (demand curve) ----------
hourly = df.groupby("order_hour")["order_id"].count()
peak_hour = hourly.idxmax()
log(f"Peak ordering hour: {peak_hour}:00 ({hourly.max()} orders)")
log("")

fig, ax = plt.subplots(figsize=(8, 4.5))
hourly.reindex(range(24), fill_value=0).plot(kind="area", ax=ax, color="#FFB100", alpha=0.7)
ax.set_title("Order Volume by Hour of Day (Demand Curve)")
ax.set_xlabel("Hour (24h)")
ax.set_ylabel("Number of Orders")
ax.set_xticks(range(0, 24, 2))
plt.tight_layout()
plt.savefig("chart_peak_hours.png")
plt.close()

# ---------- 3. City-wise performance ----------
city_rev = df.groupby("city")["final_amount"].sum().sort_values(ascending=False)
log("Revenue by city:")
for c, v in city_rev.items():
    log(f"  {c:<12} ₹{v:,.2f}")
log("")

fig, ax = plt.subplots(figsize=(6.5, 6.5))
ax.pie(city_rev, labels=city_rev.index, autopct="%1.1f%%", startangle=90,
       colors=plt.cm.Paired.colors)
ax.set_title("Revenue Share by City")
plt.tight_layout()
plt.savefig("chart_city_share.png")
plt.close()

# ---------- 4. Weekday vs Weekend ----------
wk = df.groupby("is_weekend")["final_amount"].agg(["count", "mean", "sum"])
wk.index = ["Weekday", "Weekend"]
log("Weekday vs Weekend comparison:")
log(wk.to_string())
weekend_lift = (wk.loc["Weekend", "mean"] / wk.loc["Weekday", "mean"] - 1) * 100
log(f"Weekend average order value is {weekend_lift:.1f}% {'higher' if weekend_lift > 0 else 'lower'} than weekdays.")
log("")

fig, ax = plt.subplots(figsize=(5.5, 4.5))
wk["mean"].plot(kind="bar", ax=ax, color=["#4472C4", "#ED7D31"])
ax.set_title("Avg Order Value: Weekday vs Weekend")
ax.set_ylabel("Avg Order Value (₹)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("chart_weekday_weekend.png")
plt.close()

# ---------- 5. Platform comparison ----------
platform_stats = df.groupby("platform").agg(
    orders=("order_id", "count"),
    avg_order_value=("final_amount", "mean"),
    avg_rating=("customer_rating", "mean"),
    avg_delivery_min=("delivery_time_min", "mean"),
).round(2)
log("Platform comparison:")
log(platform_stats.to_string())
log("")

fig, ax = plt.subplots(figsize=(6.5, 4.5))
platform_stats["orders"].plot(kind="bar", ax=ax, color="#548235")
ax.set_title("Order Volume by Platform")
ax.set_ylabel("Number of Orders")
plt.xticks(rotation=15, ha="right")
plt.tight_layout()
plt.savefig("chart_platform_orders.png")
plt.close()

# ---------- 6. Delivery time vs rating ----------
corr = df["delivery_time_min"].corr(df["customer_rating"])
log(f"Correlation between delivery time and customer rating: {corr:.3f}")
log("")

bins = [0, 20, 30, 40, 50, 100]
labels = ["<20 min", "20-30 min", "30-40 min", "40-50 min", "50+ min"]
df["delivery_bucket"] = pd.cut(df["delivery_time_min"], bins=bins, labels=labels)
bucket_rating = df.groupby("delivery_bucket", observed=True)["customer_rating"].mean()
log("Average rating by delivery-time bucket:")
log(bucket_rating.to_string())
log("")

fig, ax = plt.subplots(figsize=(6.5, 4.5))
bucket_rating.plot(kind="bar", ax=ax, color="#BF8F00")
ax.set_title("Avg Rating vs Delivery Time")
ax.set_ylabel("Avg Rating (stars)")
ax.set_xlabel("Delivery Time Bucket")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("chart_delivery_vs_rating.png")
plt.close()

# ---------- 7. Veg vs Non-veg ----------
veg_split = df["is_veg"].value_counts(normalize=True) * 100
log(f"Veg orders: {veg_split.get(True,0):.1f}% | Non-veg orders: {veg_split.get(False,0):.1f}%")
log("")

# ---------- Key insights ----------
log("KEY INSIGHTS")
log("-" * 62)
top_cuisine = cuisine_rev.idxmax()
top_city = city_rev.idxmax()
best_platform = platform_stats["orders"].idxmax()
log(f"1. '{top_cuisine}' is the top revenue-generating cuisine "
    f"(₹{cuisine_rev.max():,.0f}, {cuisine_orders[top_cuisine]} orders).")
log(f"2. Demand peaks around {peak_hour}:00, aligning with a meal-time ordering window — "
    f"useful for staffing and promo timing.")
log(f"3. '{top_city}' leads city-wise revenue "
    f"({city_rev.max()/df['final_amount'].sum()*100:.1f}% of total GMV).")
log(f"4. Weekend orders run {abs(weekend_lift):.1f}% {'higher' if weekend_lift > 0 else 'lower'} "
    f"in average value than weekdays.")
log(f"5. '{best_platform}' drives more order volume in this dataset "
    f"({platform_stats.loc[best_platform, 'orders']} vs "
    f"{platform_stats['orders'].min()} orders).")
if abs(corr) >= 0.1:
    direction = "drop" if corr < 0 else "rise"
    log(f"6. Ratings tend to {direction} as delivery time increases (r = {corr:.2f}) — "
        f"delivery speed is a meaningful lever for customer satisfaction.")
else:
    log(f"6. Delivery time shows only a weak relationship with rating (r = {corr:.2f}) in this data.")

with open("analysis_report.txt", "w") as f:
    f.write("\n".join(report))

print("\nSaved: analysis_report.txt and 6 chart PNGs")
