from plot_fit import plot_fit
from statistics import median
from timeit import repeat
import numpy as np
import csv


# Sample 3 pokemon stats
heights = [4, 6, 6]
weights = [6.0, 8.5, 7.5]

# three-pokemon fit
def fit_line(heights, weights):
    n = len(heights)
    mean_height = sum(heights) / n
    mean_weight = sum(weights) / n
    numerator = 0
    denominator = 0
    for i in range(n):
        h1_minus_h = (heights[i] - mean_height)
        w1_minus_w = (weights[i] - mean_weight)
        numerator += (
            h1_minus_h * w1_minus_w
        )
        denominator += (
            h1_minus_h * h1_minus_h
        )

    slope = numerator / denominator
    intercept = mean_weight - slope * mean_height
    return intercept, slope

intercept, slope = fit_line(heights, weights)
# make readable output
print("\nTHREE SAMPLE FIT")
print(f"Intercept: {intercept}")
print(f"Slope: {slope}")

names = ["Pikachu", "Charmander", "Clefairy"]
for i in range(len(heights)):
    predicted_weight = (
        intercept + slope * heights[i]
    )
    print(f"{names[i]}: {predicted_weight} kg")

# generate plot for step 2
plot_fit(
    heights,
    weights,
    intercept,
    slope,
    "sample_fit.png"
)

# Load the full Pokemon dataset
names = []
heights = []
weights = []

with open("pokemon.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        names.append(row["name"])
        heights.append(float(row["height_dm"]))
        weights.append(float(row["weight_kg"]))

# Print true lightest and heaviest pokemon
print(f"\nTOTAL POKEMON: {len(names)}")
min_weight = min(weights)
max_weight = max(weights)
print("\nLIGHTEST POKEMON:")
for i in range(len(weights)):
    if weights[i] == min_weight:
        print(f"{names[i]}: {weights[i]} kg")

print("\nHEAVIEST POKEMON:")
for i in range(len(weights)):
    if weights[i] == max_weight:
        print(f"{names[i]}: {weights[i]} kg")


custom_intercept, custom_slope = fit_line(heights, weights)
print("\nCUSTOM FULL DATASET FIT")
print(f"Intercept: {custom_intercept}")
print(f"Slope: {custom_slope}")


A = np.column_stack(
    (np.ones(len(heights)),
    heights)
)
b = np.array(weights)
result = np.linalg.lstsq(A, b, rcond=None)
numpy_intercept, numpy_slope = result[0]

print("\nNUMPY FULL DATASET FIT :")
print(f"Intercept: {numpy_intercept}")
print(f"Slope: {numpy_slope}")

# Full dataset fit plotting
plot_fit(
    heights,
    weights,
    numpy_intercept,
    numpy_slope,
    "full_fit.png"
)

# Calculate predicted weights and residuals
predicted_weights = []
residuals = []
for i in range(len(heights)):
    predicted_weight = (
        numpy_intercept + numpy_slope * heights[i]
    )
    residual = (
        weights[i] - predicted_weight
    )
    predicted_weights.append(predicted_weight)
    residuals.append(residual)

    max_residual = max(residuals)

min_residual = min(residuals)
print("\nLARGEST POSITIVE RESIDUAL:")
for i in range(len(residuals)):
    if residuals[i] == max_residual:
        print(f"Pokemon: {names[i]}")
        print(f"Actual weight: {weights[i]} kg")
        print(f"Predicted weight: {predicted_weights[i]} kg")
        print(f"Residual: {residuals[i]} kg")

print("\nMOST NEGATIVE RESIDUAL:")
for i in range(len(residuals)):
    if residuals[i] == min_residual:
        print(f"Pokemon: {names[i]}")
        print(f"Actual weight: {weights[i]} kg")
        print(f"Predicted weight: {predicted_weights[i]} kg")
        print(f"Residual: {residuals[i]} kg")

# Execution times
print("\nExecution time comparison:")
for label, fit in [
    ("Mine", lambda: fit_line(heights, weights)),
    ("NumPy's", lambda: np.linalg.lstsq(A, b, rcond=None)),
]:
    batches = repeat(fit, number=100, repeat=5)
    print(f"{label}: {1000 * median(batches) / 100:.4f} ms per fit")