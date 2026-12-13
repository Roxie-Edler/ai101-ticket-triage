
from tickets import load_tickets # type: ignore
from classifier import bayes_classify # type: ignore
from tune import split_training # type: ignore

# Use the required seed.
fit_tickets, tuning_tickets = split_training(seed=101)

# Load untouched test data.
test_tickets = load_tickets("test")

# Evaluate the selected classifier.
wrong = sum(
    bayes_classify(ticket["text"], fit_tickets, 0.1)
    != ticket["category"]
    for ticket in test_tickets
)

error = wrong / len(test_tickets)

print("Final test results")
print("Classifier: Naive Bayes")
print("Alpha: 0.1")
print("Test tickets:", len(test_tickets))
print("Wrong:", wrong)
print(f"Test error: {error:.4f}")
print(f"Test accuracy: {1 - error:.2%}")
