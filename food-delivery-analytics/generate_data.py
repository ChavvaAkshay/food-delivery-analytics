"""
Generates a synthetic food-delivery-app dataset (Zomato/Swiggy-style)
for portfolio analysis. Produces orders.csv with ~2500 realistic orders
across restaurants, cuisines, and cities.
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)
N = 2500

cities = ["Hyderabad", "Bengaluru", "Mumbai", "Delhi", "Pune", "Chennai"]

cuisines = ["North Indian", "South Indian", "Chinese", "Biryani", "Fast Food",
            "Italian", "Desserts", "Beverages", "Healthy Food"]

restaurant_pool = {
    "North Indian": ["Punjab Grill Express", "Tandoori Nights", "Dhaba Junction"],
    "South Indian": ["Andhra Spice", "Dosa Point", "Chettinad Kitchen"],
    "Chinese": ["Wok This Way", "Dragon Bowl", "Chow Chow Express"],
    "Biryani": ["Paradise Biryani House", "Nawabi Biryani", "Biryani Blues"],
    "Fast Food": ["Burger Barn", "Wrap It Up", "Crunch Corner"],
    "Italian": ["Pasta Palazzo", "Pizza Piazza", "Roman Table"],
    "Desserts": ["Sweet Tooth", "Choco Craving", "Gulab Junction"],
    "Beverages": ["Chai Point Cart", "Fresh Juice Bar", "Brew Buddy"],
    "Healthy Food": ["Green Bowl Co.", "FitFuel Kitchen", "Salad Stop"],
}

app_names = ["Zomato-style App", "Swiggy-style App"]  # anonymized dual-platform framing
payment_methods = ["UPI", "Credit/Debit Card", "Net Banking", "Cash on Delivery", "Wallet"]

start_date = datetime(2025, 1, 1)
end_date = datetime(2025, 12, 31)
range_days = (end_date - start_date).days

rows = []
for order_id in range(50001, 50001 + N):
    cuisine = np.random.choice(cuisines, p=[0.18, 0.14, 0.13, 0.15, 0.13, 0.09, 0.07, 0.06, 0.05])
    restaurant = np.random.choice(restaurant_pool[cuisine])
    city = np.random.choice(cities, p=[0.22, 0.20, 0.18, 0.16, 0.13, 0.11])
    platform = np.random.choice(app_names, p=[0.55, 0.45])
    payment = np.random.choice(payment_methods, p=[0.42, 0.24, 0.10, 0.14, 0.10])

    base_price = {
        "North Indian": (200, 650), "South Indian": (120, 400), "Chinese": (180, 550),
        "Biryani": (180, 600), "Fast Food": (99, 350), "Italian": (250, 700),
        "Desserts": (80, 300), "Beverages": (49, 200), "Healthy Food": (150, 450),
    }[cuisine]
    order_value = round(np.random.uniform(*base_price), 2)

    day_offset = np.random.randint(0, range_days)
    order_date = start_date + timedelta(days=int(day_offset))
    # weekend boost (Fri/Sat/Sun)
    is_weekend = order_date.weekday() >= 4
    if is_weekend and np.random.random() < 0.4:
        order_value = round(order_value * 1.15, 2)

    hour_p = np.array([
        0.005,0.003,0.002,0.002,0.002,0.003,0.01,0.02,0.03,0.03,0.04,0.06,
        0.09,0.07,0.04,0.03,0.03,0.05,0.09,0.11,0.10,0.07,0.03,0.038
    ])
    hour_p = hour_p / hour_p.sum()
    hour = np.random.choice(range(24), p=hour_p)

    delivery_time_min = int(np.clip(np.random.normal(32, 9), 12, 75))
    discount_pct = np.random.choice([0, 10, 20, 30, 50], p=[0.30, 0.28, 0.22, 0.13, 0.07])
    discount_amt = round(order_value * discount_pct / 100, 2)
    final_amount = round(order_value - discount_amt + 25, 2)  # +25 delivery fee

    rating = np.random.choice([5, 4, 3, 2, 1], p=[0.38, 0.32, 0.16, 0.09, 0.05])
    # ratings drop when delivery is slow
    if delivery_time_min > 45 and np.random.random() < 0.5:
        rating = max(1, rating - 1)

    is_veg = np.random.choice([True, False], p=[0.55, 0.45])

    rows.append({
        "order_id": order_id,
        "order_date": order_date.strftime("%Y-%m-%d"),
        "order_hour": int(hour),
        "platform": platform,
        "city": city,
        "restaurant": restaurant,
        "cuisine": cuisine,
        "is_veg": is_veg,
        "order_value": order_value,
        "discount_pct": discount_pct,
        "discount_amount": discount_amt,
        "final_amount": final_amount,
        "delivery_time_min": delivery_time_min,
        "payment_method": payment,
        "customer_rating": int(rating),
        "is_weekend": is_weekend,
    })

df = pd.DataFrame(rows)
df.sort_values("order_date", inplace=True)
df.to_csv("orders.csv", index=False)
print(f"Generated {len(df)} rows -> orders.csv")
print(df.head())
