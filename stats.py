
import math
import numpy as np  # type: ignore
from tickets import load_tickets  # type: ignore


# Load the 240 training tickets
tickets = load_tickets("train")

# Count the words in each ticket
word_counts = [len(ticket["text"].split()) for ticket in tickets]


# Plain-Python statistics
python_mean = sum(word_counts) / len(word_counts)

ordered_counts = sorted(word_counts)
middle = len(ordered_counts) // 2

if len(ordered_counts) % 2 == 0:
    python_median = (
        ordered_counts[middle - 1] + ordered_counts[middle]
    ) / 2
else:
    python_median = ordered_counts[middle]


# NumPy statistics
numpy_mean = np.mean(word_counts)
numpy_median = np.median(word_counts)


# Print ticket statistics
print("Plain-Python mean:", python_mean)
print("Plain-Python median:", python_median)
print("NumPy mean:", numpy_mean)
print("NumPy median:", numpy_median)
print("Means match:", python_mean == numpy_mean)
print("Medians match:", python_median == numpy_median)


# Plain-Python range, variance, and standard deviation
values = [2, 4, 6, 8]

value_range = max(values) - min(values)
mean = sum(values) / len(values)

squared_deviations = [(x - mean) ** 2 for x in values]

variance = sum(squared_deviations) / len(values)
standard_deviation = math.sqrt(variance)
numpy_std = np.std(values)

print("\nStatistics for [2, 4, 6, 8]")
print("Range:", value_range)
print("Variance:", variance)
print("Standard deviation:", standard_deviation)
print("NumPy standard deviation:", numpy_std)
print("Standard deviations match:", math.isclose(standard_deviation, numpy_std))


# Text histogram of training-ticket word counts
print("\nHistogram of training-ticket word counts")

bin_width = 5
minimum = min(word_counts)
maximum = max(word_counts)

for bin_start in range(
    (minimum // bin_width) * bin_width,
    maximum + 1,
    bin_width
):
    bin_end = bin_start + bin_width - 1

    count = sum(
        1 for count in word_counts
        if bin_start <= count <= bin_end
    )

    print(f"{bin_start:2}-{bin_end:2}: {'#' * count} ({count})")

