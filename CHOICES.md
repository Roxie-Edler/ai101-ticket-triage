Project Design Choices
1. Classifier Selection

I chose Naive Bayes with alpha = 0.1 based on the tuning results.

The classifier was evaluated using a training split with 180 fitting tickets and 60 tuning tickets. The test dataset was kept separate for final evaluation.

2. Hybrid Router

The hybrid router uses three stages:

Keyword rules handle tickets that match specific patterns.
Naive Bayes classifies tickets that do not match a keyword rule.
Human review handles predictions below the selected confidence cutoff.

This approach combines predictable rule-based decisions with statistical classification while allowing uncertain tickets to be reviewed by a person.

Why I Chose the Hybrid Approach

I chose a hybrid routing approach because it combines the strengths of keyword rules and machine-learning classification while providing a human-review option for uncertain predictions.

There are several reasons for this decision:

1. Keyword rules are interpretable. They provide predictable decisions for tickets that match specific patterns, and their reasoning can be inspected through routing traces.
2. Naive Bayes handles tickets that rules cannot classify. The project contains 240 labeled training tickets that can be used to learn patterns from examples rather than relying entirely on manually written keywords.
3. Human review provides a fallback. The confidence cutoff allows uncertain predictions to be sent for review instead of automatically assigning every ticket.
4. The tuning results demonstrate a measurable trade-off. At a cutoff of 0.50, the hybrid system produced 9 incorrect automatic predictions and 1 human review on the 60 tuning tickets, giving a total cost of 10 under the unweighted objective. Higher cutoffs increased the total cost.

The hybrid approach therefore combines interpretability, learned classification, and a mechanism for handling uncertainty.

3. Confidence Cutoff

I evaluated confidence cutoffs of 0.50, 0.60, 0.70, and 0.80.

I selected 0.50 because it produced the lowest total cost using the objective:

Total Cost = Incorrect Predictions + Human Reviews.

The tuning results were:

| Cutoff | Wrong | Reviews | Total Cost |
|---|---:|---:|---:|
| 0.50 | 9 | 1 | 10 |
| 0.60 | 6 | 7 | 13 |
| 0.70 | 4 | 15 | 19 |
| 0.80 | 3 | 20 | 23 |

The total cost is calculated using:

Total Cost = Incorrect Predictions + Human Reviews

I selected a cutoff of 0.50 because it produced the lowest total cost of 10.

4. Evaluation

The final hybrid evaluation used the selected confidence cutoff of 0.50.

The test dataset was not used to select the cutoff.

5. Maze Search Design
Problem Representation

The maze is represented as a 2D grid containing walls, open spaces, a starting position, and a goal.

# represents a wall.
. represents an open cell.
S represents the starting position.
G represents the goal.

The maze contains 13 rows and 12 columns.

Search Formulation
States: The current position represented by a (row, column) tuple.
Start state: (1, 1).
Goal state: (11, 10).
Legal moves: Up, down, left, and right.
Transition: Move one cell in a legal direction.
Restrictions: Moves cannot enter walls or leave the grid.
Step cost: One per move.
Algorithm Selection: Breadth-First Search

I chose Breadth-First Search (BFS) because every move has an equal cost, and BFS finds the shortest path in an unweighted maze.

Two reasons for choosing BFS:

1. BFS explores positions level by level, guaranteeing the shortest path when a solution exists.

2. BFS is complete for this finite maze and will find a reachable goal.

Depth-First Search (DFS) can find a path, but it does not guarantee the shortest path.

Actual Maze Results

I tested both BFS and DFS using the actual course maze.

Both algorithms successfully reached the goal at position (11, 10).

| Algorithm | Path length | Explored states | Maximum frontier |
|---|---:|---:|---:|
| BFS | 22 moves | 53 | 4 |
| DFS | 22 moves | 22 | 4 |

Both algorithms found a valid path of 22 moves.

DFS explored fewer states in this particular maze. However, BFS remains my preferred algorithm because it guarantees the shortest path in an unweighted maze, whereas DFS does not.

These results demonstrate that both implementations work, while BFS provides the shortest-path guarantee.