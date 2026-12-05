
import re

def normalize_text(text):
    """Lowercase text, remove punctuation, and return unique words."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    words = text.split()
    return set(words)


BILLING_KEYWORDS = {
    "charged",
    "charge",
    "refund",
    "payment",
    "pymt",
    "invoice",
    "receipt",
    "subscription",
    "cancel",
    "billing",
    "price",
    "discount",
    "card",
    "money",
    "paid",
    "pay",
    "trial",
    "renew",
    "cost",
}

TECHNICAL_KEYWORDS = {
    "error",
    "bug",
    "crash",
    "crashing",
    "sync",
    "syncing",
    "broken",
    "missing",
    "upload",
    "download",
    "freeze",
    "freezes",
    "slow",
    "stuck",
    "failed",
    "failure",
    "notification",
    "blank",
    "glitch",
    "save",
    "saving",
}


def route_ticket(text):
    """Determine the ticket category using keyword matching."""
    words = normalize_text(text)

    payment_keywords = {
        "payment", "pymt", "pay", "paid",
        "charge", "charged", "card"
    }

    failure_keywords = {
        "failed", "failure", "declined", "blocked"
    }

    # Billing priority: require both payment evidence and failure.
    if (words.intersection(payment_keywords)
            and words.intersection(failure_keywords)):
        return "billing"

    # Technical is checked after the specific billing rule.
    elif words.intersection(TECHNICAL_KEYWORDS):
        return "technical"

    # Default category.
    else:
        return "other"
    

def route(text):
    """Route a ticket using the existing classifier."""
    return route_ticket(text)
