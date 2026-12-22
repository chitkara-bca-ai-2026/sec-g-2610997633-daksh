from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("sales_data.csv"))
print(df.to_string(index=False))
print("Shape:", df.shape)
print(df.head().to_string(index=False))
minimum = float(input("Minimum transaction amount: "))
amount_match = df["Amount"] >= minimum
matches = df[amount_match]
print(matches.to_string(index=False))
print("Matching transactions:", len(matches))
city = input("City: ").strip().casefold()
matches = df[amount_match & (df["City"].str.casefold() == city)]
print(matches.to_string(index=False))
print("Matching transactions:", len(matches))
