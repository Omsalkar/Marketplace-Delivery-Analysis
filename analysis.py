
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset
df = pd.read_csv("task1_marketplace_delivery_sla_raw.csv")

# 2. Convert dates
date_columns = ["order_date", "shipped_at", "delivered_at", "updated_at"]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], format="%d-%m-%Y", errors="coerce")

# 3. Remove duplicate orders, keep latest update
df = df.sort_values("updated_at")
df = df.drop_duplicates(subset="order_id", keep="last")

# 4. Standardize courier names
df["courier"] = df["courier"].str.strip().str.lower()

courier_names = {
    "shipquick": "ShipQuick",
    "fastbee": "FastBee",
    "bluedart": "Blue Dart",
    "blue dart": "Blue Dart"
}

df["courier"] = df["courier"].map(courier_names).fillna(df["courier"])

# 5. Filter eligible May deliveries
may_orders = df[
    (df["delivered_at"] >= "2026-05-01") &
    (df["delivered_at"] < "2026-06-01") &
    (df["order_status"].str.strip().str.lower() == "delivered") &
    (df["is_test_order"].str.strip().str.lower() == "no") &
    (df["promised_days"] >= 0)
].copy()

# 6. Calculate actual transit days
may_orders["actual_transit_days"] = (
    may_orders["delivered_at"] - may_orders["shipped_at"]
).dt.total_seconds() / 86400

may_orders = may_orders[
    may_orders["actual_transit_days"].notna() &
    (may_orders["actual_transit_days"] >= 0) &
    may_orders["courier"].notna()
].copy()

# 7. Classify deliveries
may_orders["delivery_status"] = (
    may_orders["actual_transit_days"] <= may_orders["promised_days"]
).map({True: "On Time", False: "Late"})

# 8. Courier summary
summary = may_orders.groupby("courier").agg(
    eligible_orders=("order_id", "nunique"),
    on_time_orders=("delivery_status", lambda x: (x == "On Time").sum())
).reset_index()

summary["on_time_rate"] = (
    summary["on_time_orders"] / summary["eligible_orders"]
)

summary["late_orders"] = (
    summary["eligible_orders"] - summary["on_time_orders"]
)

summary = summary.sort_values("on_time_rate", ascending=False)

print("\nCOURIER PERFORMANCE:")
print(summary.to_string(index=False))

# 9. Save CSV
summary.to_csv("courier_delivery_performance.csv", index=False)

# 10. Chart 1: On-time delivery rate
plt.figure(figsize=(9, 5))
ax = sns.barplot(data=summary, x="courier", y="on_time_rate")

plt.title("On-Time Delivery Rate by Courier - May 2026")
plt.xlabel("Courier")
plt.ylabel("On-Time Rate")
plt.ylim(0, 1.1)

ax.bar_label(
    ax.containers[0],
    labels=[f"{value:.0%}" for value in summary["on_time_rate"]]
)

plt.tight_layout()
plt.savefig("chart1_on_time_rate.png")
plt.show()

# 11. Chart 2: On-time vs Late
plt.figure(figsize=(9, 5))

plt.bar(summary["courier"], summary["on_time_orders"], label="On Time")
plt.bar(
    summary["courier"],
    summary["late_orders"],
    bottom=summary["on_time_orders"],
    label="Late"
)

plt.title("On-Time vs Late Deliveries by Courier - May 2026")
plt.xlabel("Courier")
plt.ylabel("Number of Orders")
plt.legend()

plt.tight_layout()
plt.savefig("chart2_delivery_comparison.png")
plt.show()

print("\nAll files and charts saved successfully!")
