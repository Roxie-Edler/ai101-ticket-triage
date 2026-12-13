
import random
from tickets import load_tickets # type: ignore
from classifier import tokenize, bayes_classify # type: ignore
from vectors import cosine # type: ignore
import matplotlib.pyplot as plt # type: ignore


def split_training(seed=101):
    """Split 240 training tickets into 180 fit and 60 tuning tickets."""
    tickets = load_tickets("train")

    shuffled = tickets.copy()
    random.Random(seed).shuffle(shuffled)

    fit_tickets = shuffled[:180]
    tuning_tickets = shuffled[180:]

    return fit_tickets, tuning_tickets


def make_vector(text, vocabulary):
    words = tokenize(text)
    return [words.count(word) for word in vocabulary]


def knn_predict(text, fit_tickets, k, vocabulary):
    """Predict using cosine similarity and k nearest fit examples."""
    vector = make_vector(text, vocabulary)

    similarities = []

    for ticket in fit_tickets:
        ticket_vector = make_vector(ticket["text"], vocabulary)
        score = cosine(vector, ticket_vector)
        similarities.append((ticket, score))

    similarities.sort(
        key=lambda item: (-item[1], item[0]["id"])
    )

    nearest = similarities[:k]

    votes = {}
    totals = {}

    for ticket, score in nearest:
        category = ticket["category"]
        votes[category] = votes.get(category, 0) + 1
        totals[category] = totals.get(category, 0) + score

    return sorted(
        votes,
        key=lambda category: (
            -votes[category],
            -totals[category],
            category
        )
    )[0]


def evaluate(predict, tuning_tickets):
    wrong = sum(
        predict(ticket["text"]) != ticket["category"]
        for ticket in tuning_tickets
    )

    error = wrong / len(tuning_tickets)

    return wrong, error


if __name__ == "__main__":
    fit_tickets, tuning_tickets = split_training()

    vocabulary = sorted({
        word
        for ticket in fit_tickets
        for word in tokenize(ticket["text"])
    })

    #Calculate k-NN fit-data error using k=1.
    fit_predict = lambda text: knn_predict(
        text, fit_tickets, 1, vocabulary
    )

    fit_wrong, fit_error = evaluate(fit_predict, fit_tickets)

    print("\nk-NN fit-data error (k=1):")
    print("Wrong:", fit_wrong)
    print(f"Fit error: {fit_error:.4f}")

    print("Fit tickets:", len(fit_tickets))
    print("Tuning tickets:", len(tuning_tickets))
    print("\nTuning results")
    print("-" * 55)

    print("Classifier | Setting | Wrong | Tuning error")

    for k in [1, 3, 5, 7, 9]:
        predict = lambda text, k=k: knn_predict(
            text, fit_tickets, k, vocabulary
        )

        wrong, error = evaluate(predict, tuning_tickets)

        print(f"k-NN       | k={k:<5} | {wrong:>5} | {error:.4f}")

    for alpha in [0.1, 0.5, 1.0, 2.0]:
        predict = lambda text, alpha=alpha: bayes_classify(
            text, fit_tickets, alpha
        )

        wrong, error = evaluate(predict, tuning_tickets)

        print(
            f"Bayes      | alpha={alpha:<3} | "
            f"{wrong:>5} | {error:.4f}"
        )

k_values = [1, 3, 5, 7, 9]
errors = [0.4000, 0.3833, 0.4333, 0.4500, 0.4833]

plt.plot(k_values, errors, marker="o")

# Highlight the best value.
plt.scatter([3], [0.3833], color="red", zorder=3)
plt.annotate("Best: k=3", (3, 0.3833))

plt.xlabel("Number of neighbors (k)")
plt.ylabel("Tuning error")
plt.title("k-NN Error vs. k")
plt.xticks(k_values)
plt.grid(True)

plt.show()


