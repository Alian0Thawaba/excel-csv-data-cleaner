import csv
import random

random.seed(42)

customers = [
    "  john doe ", "SARAH SMITH", "ahmed ali", "  Emily Davis",
    "michael brown ", "Lina Hassan", "david wilson", "  "
]
products = [
    ("laptop pro", "electronics", "$1,200.00"),
    (" Wireless Mouse ", "ELECTRONICS", "25.50"),
    ("office chair", "Furniture", " $180 "),
    ("Standing Desk", " furniture ", "$450.00"),
    ("USB-C Hub", "Accessories", "35"),
    ("Monitor 27\"", "electronics", "$310.00")
]
regions = ["North", " south ", "EAST", "West", ""]
dates = ["2026-01-05", "01/12/2026", "2026/01/18", "2026-02-02", "02/14/2026", "2026-02-20"]

rows = []
for i in range(1, 51):
    prod, cat, price = random.choice(products)
    row = [
        f"ORD-{1000 + i}",
        random.choice(dates),
        random.choice(customers),
        prod,
        cat,
        random.choice([1, 2, 3, 5, ""]),
        price,
        random.choice(regions)
    ]
    rows.append(row)

# إضافة 8 صفوف مكررة عمداً لمحاكاة بيانات حقيقية غير منظفة
rows.extend(random.sample(rows, 8))

with open("raw_sales_data.csv", mode="w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Order_ID", "Order_Date", "Customer_Name", "Product", "Category", "Quantity", "Unit_Price", "Region"])
    writer.writerows(rows)

print("Created raw_sales_data.csv with", len(rows), "messy rows.")