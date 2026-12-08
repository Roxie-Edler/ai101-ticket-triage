
import re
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
