
from tickets import load_tickets # type: ignore

for split in ["train", "test"]:
    tickets = load_tickets(split)

    print(f"\n{split.upper()} SAMPLE:")
    print(tickets[0])
    print("Available fields:", list(tickets[0].keys()))
