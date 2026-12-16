
from keyword_router import route_with_trace # type: ignore
from classifier import bayes_scores # type: ignore
from tune import split_training # type: ignore
from tickets import load_tickets # type: ignore

# Use the same training split as final_test.py
fit_tickets, _ = split_training(seed=101)

CUTOFF = 0.70


def hybrid_route(text):
    """Route using rules, then Naive Bayes, then human review."""

    # Stage 1: Keyword rules
    rule_prediction, rule_trace = route_with_trace(text)

    if rule_prediction is not None:
        return {
            "prediction": rule_prediction,
            "source": "rule",
            "confidence": None,
            "trace": rule_trace
        }

    # Stage 2: Naive Bayes
    scores = bayes_scores(text, fit_tickets, alpha=0.1)

    prediction = sorted(
        scores,
        key=lambda category: (-scores[category], category)
    )[0]

    confidence = scores[prediction]

    # Stage 3: Human review
    if confidence < CUTOFF:
        return {
            "prediction": None,
            "source": "human_review",
            "confidence": confidence,
            "trace": rule_trace + [
                f"Naive Bayes scores: {scores}",
                "Confidence below cutoff",
                "Human review required"
            ]
        }

    return {
        "prediction": prediction,
        "source": "classifier",
        "confidence": confidence,
        "trace": rule_trace + [
            f"Naive Bayes scores: {scores}",
            f"Predicted category: {prediction}"
        ]
    }

def tune_cutoff():
    """Choose the confidence cutoff using tuning data."""

    _, tuning_tickets = split_training(seed=101)

    cutoffs = [0.50, 0.60, 0.70, 0.80]

    print("\nHybrid Cutoff Tuning")
    print("-" * 60)
    print("Cutoff | Wrong | Reviews | Total Cost")

    results = []

    for cutoff in cutoffs:
        global CUTOFF
        CUTOFF = cutoff

        wrong = 0
        reviews = 0

        for ticket in tuning_tickets:
            result = hybrid_route(ticket["text"])

            if result["source"] == "human_review":
                reviews += 1

            elif result["prediction"] != ticket["category"]:
                wrong += 1

        total = wrong + reviews

        results.append((total, cutoff, wrong, reviews))

        print(
            f"{cutoff:.2f}   | {wrong:5} | "
            f"{reviews:7} | {total:5}"
        )

    best = min(results, key=lambda item: item[0])

    print("\nSelected cutoff:", best[1])
    print("Lowest total cost:", best[0])

    return best[1]


if __name__ == "__main__":

    selected_cutoff = tune_cutoff()

    CUTOFF = selected_cutoff

    print("\nFinal selected cutoff:", CUTOFF)

    test_tickets = load_tickets("test")

    results = {
        "rule": {"correct": 0, "wrong": 0},
        "classifier": {"correct": 0, "wrong": 0}
    }

    human_reviews = 0

    for ticket in test_tickets:
        result = hybrid_route(ticket["text"])

        source = result["source"]

        if source == "human_review":
            human_reviews += 1
            continue

        if result["prediction"] == ticket["category"]:
            results[source]["correct"] += 1
        else:
            results[source]["wrong"] += 1

    rule_correct = results["rule"]["correct"]
    rule_wrong = results["rule"]["wrong"]

    bayes_correct = results["classifier"]["correct"]
    bayes_wrong = results["classifier"]["wrong"]

    automatic = rule_correct + rule_wrong + bayes_correct + bayes_wrong
    automatic_correct = rule_correct + bayes_correct
    automatic_wrong = rule_wrong + bayes_wrong

    total = len(test_tickets)

    print("\nHybrid Router Results")
    print("---------------------")
    print("Confidence cutoff:", CUTOFF)
    print("Total test tickets:", total)

    print("\nRule predictions")
    print("Correct:", rule_correct)
    print("Incorrect:", rule_wrong)

    print("\nNaive Bayes predictions")
    print("Correct:", bayes_correct)
    print("Incorrect:", bayes_wrong)

    print("\nCombined results")
    print("Automatic predictions:", automatic)
    print("Correct automatic predictions:", automatic_correct)
    print("Incorrect automatic predictions:", automatic_wrong)
    print("Human reviews:", human_reviews)

    if automatic:
        print(
            "Automatic error rate:",
            f"{automatic_wrong / automatic:.2%}"
        )

    print(
        "Human review rate:",
        f"{human_reviews / total:.2%}"
    )
