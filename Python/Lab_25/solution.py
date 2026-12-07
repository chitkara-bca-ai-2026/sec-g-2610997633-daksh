import math

import numpy as np


def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if math.isfinite(value):
                return value
        except ValueError:
            pass
        print("Please enter a valid number.")


def main():
    print("SCIENTIFIC DATA PROCESSING TOOL")
    while True:
        try:
            count = int(input("How many readings do you want to enter? "))
            if count > 0:
                break
        except ValueError:
            pass
        print("Please enter a positive whole number.")

    readings = np.array([read_number(f"Enter reading {i}: ") for i in range(1, count + 1)])
    print("\n--- Array Details ---")
    print("Original Readings:", readings)
    print("Dimensions (ndim):", readings.ndim)
    print("Shape:", readings.shape)
    print("Total Items (size):", readings.size)
    print("Data Type (dtype):", readings.dtype)
    print("Baseline (Zeros):", np.zeros(count))

    print("\n--- Adjust Readings ---")
    offset = read_number("Enter adjustment value to add: ")
    multiplier = read_number("Enter multiplier value to scale: ")
    print("\n--- Adjusted Arrays ---")
    print(f"After adding {offset}:", readings + offset)
    print(f"After multiplying by {multiplier}:", readings * multiplier)


if __name__ == "__main__":
    main()
