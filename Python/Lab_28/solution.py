import pandas as pd

df = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [55000, 48000, 62000, 52000, 46000],
})
print(df.to_string(index=False))
print("Shape:", df.shape, "Columns:", list(df.columns))
print(df.head(3).to_string(index=False))
salary = df["Salary"]
print(f"Average salary: {salary.mean():.2f}")
print("Highest salary:", salary.max(), "Lowest salary:", salary.min())
df["Bonus"] = salary * 0.10
print(df.to_string(index=False))
department = input("Department: ").strip().casefold()
print(df[df["Department"].str.casefold() == department].to_string(index=False))
