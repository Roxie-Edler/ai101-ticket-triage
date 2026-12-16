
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



def route_with_trace(text):
    """Return the predicted category and ordered rules that fired."""
    words = normalize_text(text)
    trace = []
    facts = set()

    payment_keywords = {
        "payment", "pymt", "pay", "paid",
        "charge", "charged", "card"
    }

    failure_keywords = {
        "failed", "failure", "declined", "blocked"
    }

    # Billing has priority when payment evidence and failure coincide.
    if (words.intersection(payment_keywords)
            and words.intersection(failure_keywords)):
        trace.append("billing_payment_failure")
        return "billing", trace

    # Rule 1: Derive the intermediate sign-in fact.
    sign_in_clues = {
        "login", "signin", "signed", "password", "otp"
    }

    if words.intersection(sign_in_clues):
        facts.add("sign_in_problem")
        trace.append("Rule 1: derive sign_in_problem")

    # Rule 2: Use the intermediate fact to assign Account.
    if "sign_in_problem" in facts:
        trace.append("Rule 2: assign account")
        return "account", trace

    # Technical rule runs after the more specific rules.
    if words.intersection(TECHNICAL_KEYWORDS):
        trace.append("technical_keyword_match")
        return "technical", trace

    # No specific rule matched.
    trace.append("no_rule_match")
    return None, trace


def route(text):
    """Return only the predicted category."""
    category, _ = route_with_trace(text)
    return category


def route_ticket(text):
    """Maintain compatibility with the existing router interface."""
    return route(text)

