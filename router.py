
from classifier import bayes_classify, bayes_scores # type: ignore
from tickets import load_tickets # type: ignore

BEST_ALPHA = 0.1
tickets_for_routing = load_tickets("train")


def route_with_trace(text):
    """Classify a ticket using the tuned Naive Bayes classifier."""

    scores = bayes_scores(text, tickets_for_routing, BEST_ALPHA) # type: ignore

    prediction = sorted(
        scores,
        key=lambda category: (-scores[category], category)
    )[0]

    trace = [
        f"Naive Bayes alpha={BEST_ALPHA}",
        f"Category scores: {scores}",
        f"Predicted category: {prediction}"
    ]

    return prediction, trace


def route(text):
    """Return only the predicted category."""
    prediction, trace = route_with_trace(text)
    return prediction


def route_ticket(text):
    """Maintain compatibility with the existing router interface."""
    return route(text)
