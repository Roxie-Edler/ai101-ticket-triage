
from tickets import load_tickets # type: ignore
from vectors import tokenize, vocabulary, vectors, cosine # type: ignore

# Load training tickets only
tickets = load_tickets("train")

CATEGORIES = sorted({ticket["category"] for ticket in tickets})


def make_vector(text):
    """Convert text into a vector using the training vocabulary."""
    words = tokenize(text)
    return [words.count(word) for word in vocabulary]


def choose_winner(nearest):
    """Choose the category with the most votes.

    Tie-break: highest combined similarity, then alphabetical order.
    """
    votes = {}
    similarity_totals = {}

    for ticket, score in nearest:
        category = ticket["category"]
        votes[category] = votes.get(category, 0) + 1
        similarity_totals[category] = (
            similarity_totals.get(category, 0) + score
        )

    highest_votes = max(votes.values())

    tied_categories = [
        category for category, count in votes.items()
        if count == highest_votes
    ]

    prediction = sorted(
        tied_categories,
        key=lambda category: (
            -similarity_totals[category],
            category
        )
    )[0]

    return prediction, votes, similarity_totals, tied_categories


def classify(text, k=5):
    """Classify a ticket using its k nearest training examples."""

    new_vector = make_vector(text)

    similarities = []

    for ticket, vector in zip(tickets, vectors):
        score = cosine(new_vector, vector)
        similarities.append((ticket, score))

    # Highest similarity first; ticket ID breaks ordering ties
    similarities.sort(
        key=lambda item: (-item[1], item[0]["id"])
    )

    nearest = similarities[:k]

    prediction, votes, similarity_totals, tied = choose_winner(nearest)

    print("\nNew ticket:", text)
    print("Number of neighbors:", k)

    print("\nNearest training examples:")

    for ticket, score in nearest:
        print(
            f"{ticket['id']} | "
            f"{ticket['category']} | "
            f"similarity: {score:.4f} | "
            f"{ticket['text']}"
        )

    print("\nTop-k vote shares:")

    for category in CATEGORIES:
        share = votes.get(category, 0) / len(nearest)
        print(f"{category}: {share:.0%}")

    print("\nDecision trace:")
    print("Votes:", votes)
    print("Combined similarity scores:", {
        category: round(score, 4)
        for category, score in similarity_totals.items()
    })

    if len(tied) > 1:
        print("Vote tie:", tied)
        print("Tie-break: highest combined similarity, then alphabetical")

    print("Predicted category:", prediction)

    return prediction


if __name__ == "__main__":

    test_tickets = [
        "My payment was charged twice and I need a refund",
        "I forgot my password and cannot log in",
        "The app crashes whenever I open it"
    ]

    for text in test_tickets:
        for k in (1, 5):
            classify(text, k=k)

    # Verify the tie-breaking rule with a small controlled example
    print("\nTie-breaking verification:")

    example = [
        ({"category": "billing"}, 0.95),
        ({"category": "account"}, 0.80),
        ({"category": "billing"}, 0.70),
        ({"category": "account"}, 0.70)
    ]

    winner, votes, totals, tied = choose_winner(example)

    print("Votes:", votes)
    print("Combined similarities:", totals)
    print("Tied categories:", tied)
    print("Winner:", winner)
