
from collections import Counter
from tickets import load_tickets # type: ignore
from router import route_ticket # type: ignore

tickets = load_tickets("train")

predictions = [
    route_ticket(ticket["text"])
    for ticket in tickets
]

counts = Counter(predictions)

print("Training ticket coverage:")
for category in ["billing", "technical", "account", "other"]:
    print(f"{category}: {counts[category]}")

print("Total:", sum(counts.values()))
