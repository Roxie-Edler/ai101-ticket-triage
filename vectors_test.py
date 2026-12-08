import numpy as np # type: ignore
import math
from vectors import cosine # type: ignore

a = [1, 2]
b = [3, 0]

# Dot product
dot_product = a[0] * b[0] + a[1] * b[1]

# Vector lengths
length_a = math.sqrt(a[0] ** 2 + a[1] ** 2)
length_b = math.sqrt(b[0] ** 2 + b[1] ** 2)

# Cosine similarity
cosine_similarity = dot_product / (length_a * length_b)

cosine_similarity = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
print(cosine_similarity)


a = np.array([1, 2])
b = np.array([3, 0])

print("Dot product:", dot_product)
print("Length of a:", length_a)
print("Length of b:", length_b)
print("Cosine similarity:", cosine_similarity)

print(cosine([1, 2], [2, 4]))
print(cosine([0, 0], [1, 2]))
print(cosine([1, 0], [0, 1]))
