Router Evaluation Results
Accuracy measurements
Measurement	Accuracy
Router build accuracy	27.50%
Router held-out accuracy	18.33%
Majority category baseline (held-out)	33.33%
Dataset sizes
Build tickets: 240
Held-out tickets: 60
Observations

The router achieved 27.50% accuracy on the build set and 18.33% on the held-out set.

The majority-category baseline achieved 33.33% on the held-out set, outperforming the current router.

This shows that the keyword-based router does not yet generalize well to unseen tickets. Further improvements to keyword coverage and rule priority are needed.


## Forward-Chaining Router Results

### Accuracy
- Router build accuracy: 33.33%
- Router held-out accuracy: 20.00%
- Majority-category baseline held-out accuracy: 33.33%
- Build tickets: 240
- Held-out tickets: 60
- Training misses: 160

### Forward-Chaining Decision Trace

Added a two-rule chain to identify account sign-in problems.

**T001:** "How do I see which devices are signed in to my account?"

1. Rule 1: derive `sign_in_problem`.
2. Rule 2: assign `account`.

The ordinary `route()` function continues to return only the predicted category. The new `route_with_trace()` function returns the category and ordered rule names.

**T060:** "My notes are not syncing between my laptop and my phone."

- Rule fired: `technical_keyword_match`
- Predicted category: `technical`

### Evaluation and Data Separation

The forward-chaining rule was motivated by T001, an incorrectly classified training ticket. The training data was used to identify and improve the rule.

The held-out test data was kept separate and used only for evaluation, not for developing or changing the rules.

The router achieved 33.33% build accuracy and 20.00% held-out accuracy, compared with a 33.33% majority-category baseline on held-out data.

The results show that the new chain improved account-ticket recognition, but overall router coverage remains limited.

Breadth-First Search (BFS)

Implemented breadth-first search using a FIFO deque frontier.

Marks states visited when discovered to prevent duplicate visits.
Records parent relationships to reconstruct the route.
Returns the shortest path when a goal is reachable.
Returns None when no route exists.
Tracks path length, explored states, and maximum frontier size.
Test results

Reachable goal

bfs | maze | path 4, explored 7, max frontier 2

Route: (0,0) → (1,0) → (1,1) → (2,1) → (2,2)

Unreachable goal

bfs | maze | path None, explored 2, max frontier 1

Both tests passed.

Depth-First Search (DFS)

Implemented DFS using a Python list as a LIFO stack.

Uses append() to add states and pop() to explore the most recently added state.
Marks states visited when discovered.
Records parent relationships for path reconstruction.
Returns None when the goal is unreachable.
Tracks path length, explored states, and maximum frontier size.
Test results

Reachable goal

dfs | maze | path 4, explored 5, max frontier 3

Route: (0,0) → (0,1) → (1,1) → (1,2) → (2,2)

Unreachable goal

dfs | maze | path None, explored 2, max frontier 1

Both DFS tests passed. Existing BFS tests also continue to pass.

BFS vs DFS: Shortest-path comparison

Tested both algorithms on a maze designed to make DFS follow a longer branch first.

Algorithm	Path length	Explored states	Max frontier
BFS	3	6	3
DFS	7	8	2

BFS found the shortest route in 3 moves, while DFS found a route of 7 moves.

This demonstrates that DFS does not guarantee shortest paths. BFS guarantees a shortest path when all moves have equal cost because it explores states in increasing order of path length.

Both algorithms also passed their existing reachable and unreachable goal tests.