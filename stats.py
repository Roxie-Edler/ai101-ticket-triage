import numpy as np # type: ignore
from tickets import load_tickets # type: ignore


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


# Print the results
print("Plain-Python mean:", python_mean)
print("Plain-Python median:", python_median)

print("NumPy mean:", numpy_mean)
print("NumPy median:", numpy_median)

print("Means match:", python_mean == numpy_mean)
print("Medians match:", python_median == numpy_median)
