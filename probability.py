
import numpy as np # type: ignore
from tickets import load_tickets # type: ignore


# Load training tickets only
tickets = load_tickets("train")


def prior(category):
    """Calculate the probability of a category."""
    count = sum(
        1 for ticket in tickets
        if ticket["category"] == category
    )
    return count / len(tickets)


def p_word_given_category(word, category):
    """Calculate the probability of a word given a category."""
    category_tickets = [
        ticket for ticket in tickets
        if ticket["category"] == category
    ]

    count = sum(
        1 for ticket in category_tickets
        if word.lower() in ticket["text"].lower().split()
    )

    return count / len(category_tickets)


def p_category_given_word(category, word):
    """Calculate the probability of a category given a word."""
    matching_tickets = [
        ticket for ticket in tickets
        if word.lower() in ticket["text"].lower().split()
    ]

    if not matching_tickets:
        return 0.0

    count = sum(
        1 for ticket in matching_tickets
        if ticket["category"] == category
    )

    return count / len(matching_tickets)


# Calculate the billing prior
billing_prior = prior("billing")

# Calculate refund given billing
refund_given_billing = p_word_given_category(
    "refund", "billing"
)

# Calculate billing given refund
billing_given_refund = p_category_given_word(
    "billing", "refund"
)


# Print plain-Python results
print("Training tickets:", len(tickets))
print("Billing prior:", billing_prior)
print("Refund given billing:", refund_given_billing)
print("Billing given refund:", billing_given_refund)


# Verify using NumPy
categories = np.array([
    ticket["category"] for ticket in tickets
])

texts = np.array([
    ticket["text"].lower().split() for ticket in tickets
], dtype=object)

billing_mask = categories == "billing"
refund_mask = np.array([
    "refund" in words for words in texts
])

numpy_prior = np.mean(billing_mask)
numpy_refund_given_billing = np.sum(
    refund_mask & billing_mask
) / np.sum(billing_mask)

if np.sum(refund_mask) == 0:
    numpy_billing_given_refund = 0.0
else:
    numpy_billing_given_refund = np.sum(
        refund_mask & billing_mask
    ) / np.sum(refund_mask)


print("\nNumPy results")
print("Billing prior:", numpy_prior)
print("Refund given billing:", numpy_refund_given_billing)
print("Billing given refund:", numpy_billing_given_refund)


# Compare results
print("\nVerification")
print("Prior matches:", np.isclose(
    billing_prior, numpy_prior
))
print("Refund given billing matches:", np.isclose(
    refund_given_billing, numpy_refund_given_billing
))
print("Billing given refund matches:", np.isclose(
    billing_given_refund, numpy_billing_given_refund
))

word = "password"
category = "account"

prior_value = prior(category)
likelihood = p_word_given_category(word, category)
direct_posterior = p_category_given_word(category, word)

bayes_posterior = (
    prior_value * likelihood
) / (
    sum(
        word in ticket["text"].lower().split()
        for ticket in load_tickets("train")
    ) / len(load_tickets("train"))
)

print("\nPassword verification")
print("Prior:", prior_value)
print("Likelihood:", likelihood)
print("Bayes calculation:", bayes_posterior)
print("Direct posterior:", direct_posterior)
print("Results match:", abs(bayes_posterior - direct_posterior) < 1e-9)