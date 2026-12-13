from tickets import load_tickets # type: ignore
from router import route # type: ignore
from classifier import bayes_classify # type: ignore # type: ignore
from tune import split_training # type: ignore


# Load the same fit data used for the classifier
fit_tickets, _ = split_training(seed=101)

# Load held-out test tickets
test_tickets = load_tickets("test")

# Generate predictions
both_correct = 0
both_wrong = 0
rule_only_wrong = 0
bayes_only_wrong = 0

rule_correct = 0
bayes_correct = 0

for ticket in test_tickets:
    actual = ticket["category"]
    text = ticket["text"]

    rule_prediction = route(text)
    bayes_prediction = bayes_classify(
        text, fit_tickets, alpha=0.1
    )

    rule_right = rule_prediction == actual
    bayes_right = bayes_prediction == actual

    if not rule_right or not bayes_right:
        print(
            ticket["id"],
            "| Expected:", actual,
            "| Rule:", rule_prediction, 
            "| Bayes:", bayes_prediction,
            "| Text:", text
        )

    if rule_right:
        rule_correct += 1

    if bayes_right:
        bayes_correct += 1

    if rule_right and bayes_right:
        both_correct += 1
    elif not rule_right and not bayes_right:
        both_wrong += 1
    elif not rule_right and bayes_right:
        rule_only_wrong += 1
    else:
        bayes_only_wrong += 1


total = len(test_tickets)

print("Router comparison")
print("-----------------")
print("Total tickets:", total)

print("\nRule-based router")
print("Correct:", rule_correct)
print("Incorrect:", total - rule_correct)
print("Accuracy:", f"{rule_correct / total:.2%}")

print("\nNaive Bayes classifier")
print("Correct:", bayes_correct)
print("Incorrect:", total - bayes_correct)
print("Accuracy:", f"{bayes_correct / total:.2%}")

print("\nTicket-by-ticket comparison")
print("Both correct:", both_correct)
print("Both wrong:", both_wrong)
print("Only rule-based wrong:", rule_only_wrong)
print("Only Naive Bayes wrong:", bayes_only_wrong)