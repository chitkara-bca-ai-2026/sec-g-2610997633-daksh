import pandas as pd

df = pd.DataFrame({
    "Item": ["Pen", "Book", "Bag", "Lamp"],
    "Price": [10, 120, 600, 350],
    "Qty": [20, 10, 2, 3],
})

df["Bill"] = df["Price"] * df["Qty"]
high_sales = df[df["Bill"] >= 500].sort_values("Bill", ascending=False)
print(high_sales[["Item", "Bill"]])
high_sales.to_csv("top_sales.csv", index=False)
