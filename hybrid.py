from tickets import load_tickets
from classifier import bayes_scores
from tune import split_training

# Use the same training split as final_test.py
fit_tickets, _ = split_training(seed=101)

# Untouched held-out test tickets
test_tickets = load_tickets("test")

CUTOFF = 0.70

automatic = 0
human_reviews = 0
automatic_correct = 0
automatic_wrong = 0

for ticket in test_tickets:
    scores = bayes_scores(ticket["text"], fit_tickets, alpha=0.1)

    prediction = sorted(
        scores,
        key=lambda category: (-scores[category], category)
    )[0]

    confidence = scores[prediction]

    if confidence < CUTOFF:
        human_reviews += 1
    else:
        automatic += 1

        if prediction == ticket["category"]:
            automatic_correct += 1
        else:
            automatic_wrong += 1

print("\nHybrid Router Results")
print("---------------------")
print("Confidence cutoff:", CUTOFF)
print("Total test tickets:", len(test_tickets))
print("Automatic predictions:", automatic)
print("Human reviews:", human_reviews)
print("Correct automatic predictions:", automatic_correct)
print("Incorrect automatic predictions:", automatic_wrong)

if automatic:
    print(
        "Automatic error rate:",
        f"{automatic_wrong / automatic:.2%}"
    )

print(
    "Human review rate:",
    f"{human_reviews / len(test_tickets):.2%}"
)
