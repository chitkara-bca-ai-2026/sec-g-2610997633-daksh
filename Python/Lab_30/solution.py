from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("campus_sales.csv"))
print(df.to_string(index=False))
columns = ["Units_Sold", "Revenue"]
print(df[columns].agg(["mean", "max", "min"]))
column = input("Select Units_Sold or Revenue: ").strip()
while column not in columns:
    column = input("Enter Units_Sold or Revenue: ").strip()
values = df[column]
print(f"Mean: {values.mean():.2f}  Maximum: {values.max()}  Minimum: {values.min()}")
print("Highest record:", df.loc[values.idxmax()], sep="\n")
print("Lowest record:", df.loc[values.idxmin()], sep="\n")
