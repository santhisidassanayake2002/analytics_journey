# Payments has one row per payment, so sum per order_id before taking min/max/mean
PATH = "D:/Work/Data Analytics/Database Systems/SQL for Data Science/olist/olist_order_payments_dataset.csv"

import csv

order_totals = {}   # order_id -> total payment value
row_count = 0

with open(PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row_count = row_count + 1
        payment_value = float(row["payment_value"])
        order_id = row["order_id"]
        current_total = order_totals.get(order_id, 0)
        order_totals[order_id] = current_total + payment_value
    print(f"Processed rows: {row_count}")
    orders_count = len(order_totals)
    print(f"Orders: {orders_count}")
    min_order_value = min(order_totals.values())
    print(f"Min order value: {round(min_order_value,2)}")
    max_order_value = max(order_totals.values())
    print(f"Max order value: {round(max_order_value,2)}")
    mean_order_value = sum(order_totals.values()) / orders_count
    print(f"Mean order value: {round(mean_order_value,2)}")