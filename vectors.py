import re
import math
import numpy as np # type: ignore
from tickets import load_tickets # type: ignore


# Load training tickets only
tickets = load_tickets("train")


def tokenize(text):
    """Lowercase text, remove punctuation, and keep repeated words."""
    return re.findall(r"\b\w+\b", text.lower())


# Build a sorted vocabulary of unique training words
tokenized_tickets = [
    tokenize(ticket["text"]) for ticket in tickets
]

vocabulary = sorted({
    word
    for words in tokenized_tickets
    for word in words
})


# Create a word-count vector for each ticket
vectors = []

for words in tokenized_tickets:
    vector = [words.count(word) for word in vocabulary]
    vectors.append(vector)


# Print vocabulary size
print("Vocabulary size:", len(vocabulary))


# Print nonzero entries for the first ticket
print("\nFirst ticket:", tickets[0]["id"])
print("Ticket text:", tickets[0]["text"])

first_vector = vectors[0]

print("Nonzero word counts:")
for word, count in zip(vocabulary, first_vector):
    if count > 0:
        print(f"  {word}: {count}")


# Print nonzero-entry count for every ticket
print("\nNonzero entries per ticket:")

for ticket, vector in zip(tickets, vectors):
    nonzero_count = sum(1 for count in vector if count > 0)
    print(f"{ticket['id']}: {nonzero_count}")


# Plain-Python vector functions

def dot(a, b):
    """Calculate the dot product of two vectors."""
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    """Calculate the magnitude of a vector."""
    return math.sqrt(sum(x ** 2 for x in a))


def distance(a, b):
    """Calculate Euclidean distance between two vectors."""
    return math.sqrt(
        sum((y - x) ** 2 for x, y in zip(a, b))
    )


# Test vectors
a = [1, 2]
b = [4, 6]


# Plain-Python calculations
python_dot = dot(a, b)
python_norm = norm(a)
python_distance = distance(a, b)


# NumPy calculations
numpy_a = np.array(a)
numpy_b = np.array(b)

numpy_dot = np.dot(numpy_a, numpy_b)
numpy_norm = np.linalg.norm(numpy_a)
numpy_distance = np.linalg.norm(numpy_b - numpy_a)


# Print comparison results
print("\nVector calculations")

print("Plain-Python dot product:", python_dot)
print("NumPy dot product:", numpy_dot)
print("Dot products match:", math.isclose(python_dot, numpy_dot))

print("Plain-Python norm:", python_norm)
print("NumPy norm:", numpy_norm)
print("Norms match:", math.isclose(python_norm, numpy_norm))

print("Plain-Python distance:", python_distance)
print("NumPy distance:", numpy_distance)
print("Distances match:", math.isclose(python_distance, numpy_distance))
