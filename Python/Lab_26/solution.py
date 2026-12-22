import numpy as np


def index(prompt):
    while True:
        value = input(prompt).strip()
        if value in ("0", "1", "2", "3"):
            return int(value)
        print("Enter an index from 0 to 3.")


grid = np.arange(10, 161, 10).reshape(4, 4)
print(grid, grid.shape, grid.ndim)
print("Corner pixels:", grid[0, 0], grid[-1, -1])
print("Selected pixel:", grid[index("Row: "), index("Column: ")])
print("Column:", grid[:, index("Column to extract: ")])
crop = grid[:2, :2].copy()
print("Crop:", crop)
crop += int(input("Brightness adjustment: "))
print("Adjusted crop:", crop, "Original grid:", grid, sep="\n")
flat = grid.flatten()
print("Reshaped:", grid.reshape(2, 8), "Transpose:", grid.T, sep="\n")
print("Flattened:", flat, "Shape:", flat.shape)
