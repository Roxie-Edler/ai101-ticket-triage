
from tickets import load_tickets # type: ignore
from vectors import tokenize, vocabulary, vectors, cosine # type: ignore
import math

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



def bayes_scores(text, examples, alpha=1.0):
    """Return normalized Naive Bayes scores for each category."""
    words = set(tokenize(text))
    categories = sorted({
        example["category"] for example in examples
    })

    vocabulary = set()
    for example in examples:
        vocabulary.update(tokenize(example["text"]))

    scores = {}

    for category in categories:
        category_examples = [
            example for example in examples
            if example["category"] == category
        ]

        category_prior = (
            len(category_examples) / len(examples)
        )

        score = math.log(category_prior)

        for word in words:
            count = sum(
                1 for example in category_examples
                if word in tokenize(example["text"])
            )

            # Beta smoothing for two outcomes:
            # word present or word absent.
            likelihood = (count + alpha) / (
                len(category_examples) + 2 * alpha
            )

            score += math.log(likelihood)

        scores[category] = score

    # Convert log scores into normalized probabilities.
    maximum = max(scores.values())

    exp_scores = {
        category: math.exp(score - maximum)
        for category, score in scores.items()
    }

    total = sum(exp_scores.values())

    return {
        category: score / total
        for category, score in exp_scores.items()
    }


def bayes_classify(text, examples, alpha=1.0):
    """Predict the category with the highest Bayes score."""
    scores = bayes_scores(text, examples, alpha)

    return sorted(
        scores,
        key=lambda category: (-scores[category], category)
    )[0]



if __name__ == "__main__":

    self_written_tickets = [
        "My payment was charged twice and I need a refund",
        "I forgot my password and cannot log in",
        "The app crashes whenever I open it"
    ]

    examples = tickets

    print("\nBayes and KNN comparison")

    for text in self_written_tickets:

        scores = bayes_scores(text, examples)
        prediction = bayes_classify(text, examples)

        print("\nTicket:", text)
        print("Bayes scores:")

        for category, score in sorted(scores.items()):
            print(f"{category}: {score:.4f}")

        print("Scores sum to 1:", math.isclose(
            sum(scores.values()), 1.0
        ))

        print("Bayes prediction:", prediction)

        knn_prediction = classify(text, k=5)
        print("KNN prediction:", knn_prediction)

