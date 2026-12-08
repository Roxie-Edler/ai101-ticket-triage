from router import route_ticket # type: ignore

tickets = [
    "I got an email saying my payment failed, but my bank shows the money was taken.",
    "My notes are not syncing between my laptop and phone.",
]

for ticket in tickets:
    print("Ticket:", ticket)
    print("Routed category:", route_ticket(ticket))
    print()