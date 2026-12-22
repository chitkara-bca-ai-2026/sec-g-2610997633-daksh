import pandas as pd

df = pd.DataFrame({
    "Roll": [1, 2, 3, 4, 5],
    "Name": ["A", "B", "C", "D", "E"],
    "City": ["DL", "CH", "CH", "DL", "PN"],
    "Marks": [78, 92, 85, 66, 90],
})

print("Shape:", df.shape)
print("Columns:", list(df.columns))
print("First three rows:\n", df.head(3))
print("Last two rows:\n", df.tail(2))
print("Column types:\n", df.dtypes)
