import numpy as np

count = int(input("How many values? "))
while count < 1:
    count = int(input("Enter a positive count: "))
data = np.array([float(input(f"Value {i + 1}: ")) for i in range(count)])
mean = data.mean()
std = data.std()
print("Values:", data, "Count:", count)
for label, value in (("Sum", data.sum()), ("Mean", mean), ("Minimum", data.min()),
                     ("Maximum", data.max()), ("Variance", data.var()), ("Standard deviation", std)):
    print(f"{label}: {value:.2f}")
print("Low variation" if std < 10 else "High variation")
above = data[data > mean]
print("Above mean:", above, "Count:", above.size)
