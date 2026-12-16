
from collections import deque


def neighbors(maze, state):
    """Return valid neighbors in up, down, left, right order."""
    row, col = state
    rows = len(maze)
    cols = len(maze[0])

    if maze[row][col] == "#":
        return []

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    valid = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < rows and
                0 <= new_col < cols and
                maze[new_row][new_col] in {".", "G"}):
            valid.append((new_row, new_col))

    return valid


def bfs(maze, start, goal):
    """Find a shortest path using breadth-first search."""
    frontier = deque([start])
    visited = {start}
    parent = {start: None}

    explored = 0
    max_frontier = 1

    while frontier:
        current = frontier.popleft()
        explored += 1

        if current == goal:
            path = []
            state = goal

            while state is not None:
                path.append(state)
                state = parent[state]

            path.reverse()
            return path, explored, max_frontier

        for next_state in neighbors(maze, current):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = current
                frontier.append(next_state)

        max_frontier = max(max_frontier, len(frontier))

    return None, explored, max_frontier


def dfs(maze, start, goal):
    """Find a path using depth-first search."""
    frontier = [start]
    visited = {start}
    parent = {start: None}

    explored = 0
    max_frontier = 1

    while frontier:
        current = frontier.pop()
        explored += 1

        if current == goal:
            path = []
            state = goal

            while state is not None:
                path.append(state)
                state = parent[state]

            path.reverse()
            return path, explored, max_frontier

        for next_state in neighbors(maze, current):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = current
                frontier.append(next_state)

        max_frontier = max(max_frontier, len(frontier))

    return None, explored, max_frontier


if __name__ == "__main__":

    # Original reachable maze
    maze = [
        "..#",
        "...",
        "#.."
    ]

    # Original unreachable maze
    maze2 = [
        "..#",
        "###",
        "#.."
    ]

    # BFS reachable test
    path, explored, max_frontier = bfs(
        maze, (0, 0), (2, 2)
    )

    print("BFS reachable goal:")
    print(
        f"bfs | maze | path {len(path) - 1}, "
        f"explored {explored}, max frontier {max_frontier}"
    )
    print("Route:", path)

    # BFS unreachable test
    path, explored, max_frontier = bfs(
        maze2, (0, 0), (2, 2)
    )

    print("\nBFS unreachable goal:")
    print(
        f"bfs | maze | path {path}, "
        f"explored {explored}, max frontier {max_frontier}"
    )

    # DFS reachable test
    path, explored, max_frontier = dfs(
        maze, (0, 0), (2, 2)
    )

    print("\nDFS reachable goal:")
    print(
        f"dfs | maze | path {len(path) - 1}, "
        f"explored {explored}, max frontier {max_frontier}"
    )
    print("Route:", path)

    # DFS unreachable test
    path, explored, max_frontier = dfs(
        maze2, (0, 0), (2, 2)
    )

    print("\nDFS unreachable goal:")
    print(
        f"dfs | maze | path {path}, "
        f"explored {explored}, max frontier {max_frontier}"
    )

    # Comparison maze: DFS follows a longer branch first
    comparison_maze = [
        "##....",
        "##..#.",
        "###.#.",
        "###..."
    ]

    start = (3, 3)
    goal = (0, 3)

    print("\nBFS vs DFS comparison:")

    path, explored, max_frontier = bfs(
        comparison_maze, start, goal
    )

    print(
        f"bfs | maze | path {len(path) - 1}, "
        f"explored {explored}, max frontier {max_frontier}"
    )
    print("BFS route:", path)

    path, explored, max_frontier = dfs(
        comparison_maze, start, goal
    )

    print(
        f"dfs | maze | path {len(path) - 1}, "
        f"explored {explored}, max frontier {max_frontier}"
    )
    print("DFS route:", path)
