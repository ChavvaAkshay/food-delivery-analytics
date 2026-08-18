# Food Delivery App Analytics (Zomato/Swiggy-style)

A Python data analysis project on a simulated food-delivery marketplace —
2,500 orders across 6 cities, 9 cuisine types, and 2 delivery platforms.
Built to mirror the kind of demand, revenue, and customer-experience
analysis food-delivery companies run daily.

## Tools
Python, pandas, NumPy, Matplotlib

## Files
- `generate_data.py` — builds the synthetic but realistic `orders.csv` dataset
- `analyze_orders.py` — cleans data, computes metrics, generates 6 charts + a text report
- `orders.csv` — the dataset (2,500 orders, 16 columns)
- `analysis_report.txt` — full text summary of findings
- `chart_*.png` — visualizations (cuisine revenue, peak hours, city share,
  weekday vs weekend, platform comparison, delivery time vs rating)

## Key Findings
1. **North Indian** cuisine drives the highest revenue (₹1.75L, 439 orders).
2. Demand peaks sharply around **7–8 PM**, a classic dinner-rush pattern —
   directly useful for staffing and promo scheduling.
3. **Hyderabad** leads city-wise revenue at ~22% of total GMV.
4. Weekend orders run **4.4% higher** in average value than weekdays.
5. Delivery time shows only a weak correlation with customer rating
   (r = -0.01) in this dataset — suggesting food quality/price matter more
   than speed here, a genuinely useful (and non-obvious) finding.

## How to run
```bash
python3 generate_data.py   # creates orders.csv
python3 analyze_orders.py  # creates charts + analysis_report.txt
```
