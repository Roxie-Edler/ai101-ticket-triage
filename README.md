# ai101-ticket-triage

Practice data for **AI101 Introduction to AI Concepts & Math Foundations**.

The support inbox of a note-taking app gets hundreds of messages a week, and each one has to reach the right team. In this course you build two ways to sort them. In Unit 2 you write the rules yourself. In Unit 3 you build a system that learns from labeled examples. In Unit 4 you check both for fairness.

The tickets were written for this course. They are not real customer messages. The app is fictional: it has web and mobile versions and three plans (Free, Pro and Team).

## What's in the repo

| File | What it is |
|---|---|
| `data/tickets.csv` | 240 labeled tickets. Build, explore and tune with these. |
| `data/test_tickets.csv` | 60 held-out tickets. Use them only to **measure** a finished system. |
| `data/maze.txt` | A small grid maze for the search lessons in Unit 2. |
| `tickets.py` | `load_tickets(split)` reads either file into a list of dictionaries. |
| `maze.py` | `load_maze()` reads the maze and finds the start and goal. |

You need Python 3.9 or newer. The loaders use only the standard library; numpy comes in when Unit 3 asks for it.

## Quick start

```bash
git clone https://github.com/Maestro-College-AI-Software-Engineering/ai101-ticket-triage.git
cd ai101-ticket-triage
python tickets.py
python maze.py
```

`python tickets.py` should report 240 training tickets and 60 test tickets. In your own code:

```python
from tickets import load_tickets

tickets = load_tickets("train")
print(tickets[0]["text"], "->", tickets[0]["category"])
```

## Columns

| Column | Meaning |
|---|---|
| `id` | Ticket number, `T001` to `T300`. The numbers say nothing about the category. |
| `channel` | Where the ticket was written: `web` (the website's help form) or `mobile` (the phone app's help button). |
| `text` | The message exactly as the customer typed it, typos and abbreviations included. |
| `category` | The team that should handle it: `billing`, `technical`, `account` or `other`. |

## How the tickets were labeled

Each ticket is labeled with the team that has to act on it, even when it mentions another topic.

- **billing**: charges, refunds, invoices and receipts, prices and discounts, changing or cancelling a paid plan, and payment methods.
- **account**: signing in, passwords, two-factor codes, locked or suspended accounts, changing an email or username, profiles, deleting or merging accounts, and suspicious sign-ins.
- **technical**: the app misbehaving, such as crashes, sync problems, slowness, error messages, missing or damaged notes, failed exports or uploads, and notifications.
- **other**: feature requests, feedback, how-to questions about existing features, and business questions.

Some tickets are hard to label, just like a real inbox. When you disagree with a label, say so in your write-up rather than changing the file.

## Rules for fair measurement

1. Build and tune only with `data/tickets.csv`.
2. Use `data/test_tickets.csv` to measure. If you change your system after looking at individual test tickets, your test score is no longer honest. Say so when you report it.
3. Write the logic yourself. No machine-learning libraries (scikit-learn, pandas and the like) in this course.

## The maze

In `data/maze.txt`, `#` is a wall, `.` is open floor, `S` is the start and `G` is the goal. You can move up, down, left or right, one cell per step, and never through a wall.


Final Model Evaluation

I selected the Multinomial Naive Bayes classifier with a smoothing parameter of α = 0.1 because it achieved the lowest tuning error of 0.2667 (16 incorrect predictions out of 60 tuning tickets).

I then evaluated the selected classifier on the untouched test dataset of 60 tickets.

The classifier incorrectly classified 21 tickets, producing a test error of 0.3500 and a test accuracy of 65.00%.

The test error was higher than the tuning error, demonstrating that performance on unseen data can differ from performance during model selection. The held-out test dataset provides a more independent assessment of the classifier's ability to generalize.

The rule-based router achieved 80% accuracy on the 60 held-out test tickets, while the Naive Bayes classifier achieved 65%. Both classifiers correctly classified 38 tickets and incorrectly classified 11 tickets. The rule-based router was wrong on only one ticket that Naive Bayes classified correctly, whereas Naive Bayes was wrong on ten tickets that the rule-based router classified correctly. This suggests that the rule-based approach performed better on this particular test set, although both approaches made some errors.

Error Analysis

I inspected misclassified tickets from both the rule-based router and the Naive Bayes classifier.

The rule-based router sometimes failed when tickets used unexpected wording or lacked keywords covered by its rules. For example, ticket T145 described an incorrect note count but was classified as other.

Naive Bayes also made mistakes when words in a ticket were associated with a different category. For example, ticket T034 described resetting two-factor authentication but was classified as billing.

Some tickets were difficult for both approaches, particularly when the descriptions were short or ambiguous.

Overall, the errors demonstrate that keyword-based rules can miss unfamiliar descriptions, while statistical classifiers can assign too much weight to misleading words. Neither approach correctly handles every type of customer request.

Final Classifier Recommendation

I recommend the rule-based router over the Naive Bayes classifier. The rule-based router achieved 80% accuracy (48 out of 60 correct), compared with 65% accuracy (39 out of 60 correct) for Naive Bayes. The ticket-level comparison also showed that the rule-based router made only 1 error that Naive Bayes got right, while Naive Bayes made 10 errors that the rule-based router got right. Although both classifiers made mistakes, the rule-based router performed better overall on the held-out test data.


Why I Chose the Hybrid Approach

I chose a hybrid routing approach because it combines the strengths of keyword rules and machine-learning classification while providing a human-review option for uncertain predictions.

There are several reasons for this decision:

Keyword rules are interpretable. They provide predictable decisions for tickets that match specific patterns, and their reasoning can be inspected through routing traces.
Naive Bayes handles tickets that rules cannot classify. The project contains 240 labeled training tickets that can be used to learn patterns from examples rather than relying entirely on manually written keywords.
Human review provides a fallback. The confidence cutoff allows uncertain predictions to be sent for review instead of automatically assigning every ticket.
The tuning results demonstrate a measurable trade-off. At a cutoff of 0.50, the hybrid system produced 9 incorrect automatic predictions and 1 human review on the 60 tuning tickets, giving a total cost of 10 under the unweighted objective. Higher cutoffs increased the total cost.

The hybrid approach therefore combines interpretability, learned classification, and a mechanism for handling uncertainty.