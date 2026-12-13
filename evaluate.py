
from collections import Counter
from tickets import load_tickets # type: ignore
from router import route # type: ignore
from classifier import bayes_classify # type: ignore

def accuracy(predict, tickets):
    """Return the fraction of correctly classified tickets."""
    if not tickets:
        return 0.0

    correct = 0

    for ticket in tickets:
        if predict(ticket["text"]) == ticket["category"]:
            correct += 1

    return correct / len(tickets)


def misses(predict, tickets):
    """Return details of every incorrectly classified ticket."""
    incorrect = []

    for ticket in tickets:
        predicted = predict(ticket["text"])
        expected = ticket["category"]

        if predicted != expected:
            incorrect.append({
                "id": ticket["id"],
                "channel": ticket["channel"],
                "text": ticket["text"],
                "expected": expected,
                "predicted": predicted
            })

    return incorrect


if __name__ == "__main__":

    # Load both datasets.
    train_tickets = load_tickets("train")
    test_tickets = load_tickets("test")

    # Find the most common build category.
    category_counts = Counter(
        ticket["category"] for ticket in train_tickets
    )
    majority_category = category_counts.most_common(1)[0][0]

    # Baseline always predicts the majority category.
    def baseline_predict(text):
        return majority_category

    # Calculate accuracy.
    build_accuracy = accuracy(route, train_tickets)
    test_accuracy = accuracy(route, test_tickets)
    baseline_accuracy = accuracy(baseline_predict, test_tickets)
    # Evaluate Naive Bayes using the selected tuning parameter.
    bayes_predict = lambda text: bayes_classify(
        text, train_tickets, alpha=0.1
    )

    bayes_accuracy = accuracy(bayes_predict, test_tickets)

    print("Evaluation results:")
    print(f"Majority category: {majority_category}")
    print(f"Router build accuracy: {build_accuracy:.2%}")
    print(f"Router held-out accuracy: {test_accuracy:.2%}")
    print(f"Baseline held-out accuracy: {baseline_accuracy:.2%}")
    print(f"Naive Bayes held-out accuracy: {bayes_accuracy:.2%}")
    print(f"Build tickets: {len(train_tickets)}")
    print(f"Held-out tickets: {len(test_tickets)}")

    # Inspect training mistakes only.
    training_misses = misses(route, train_tickets)
    print("\nMistakes grouped by expected category:")

    mistake_counts = Counter(
        (miss["expected"], miss["predicted"])
        for miss in training_misses
    )

    for (expected, predicted), count in mistake_counts.items():
        print(f"{expected} predicted as {predicted}: {count}")

    print("\nTraining mistakes:")
    print(f"Total misses: {len(training_misses)}")

    mistake_counts = Counter(
        (miss["expected"], miss["predicted"])
        for miss in training_misses
    )

    print("\nMistakes by category:")
    for (expected, predicted), count in mistake_counts.items():
        print(f"{expected} -> {predicted}: {count}")

    for miss in training_misses:
        print("\nID:", miss["id"])
        print("Channel:", miss["channel"])
        print("Text:", miss["text"])
        print("Expected:", miss["expected"])
        print("Predicted:", miss["predicted"])
