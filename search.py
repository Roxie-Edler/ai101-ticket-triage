def neighbors(maze, state):
    """Return valid neighboring open cells in up, down, left, right order."""
    row, col = state
    rows = len(maze)
    cols = len(maze[0])

    # A blocked starting cell has no valid neighbors.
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
                maze[new_row][new_col] == "."):
            valid.append((new_row, new_col))

    return valid

if __name__ == "__main__":
    maze = [
        ". . #".replace(" ", ""),
        "...",
        "#.."
    ]

    print("Corner cell (0, 0):")
    print(neighbors(maze, (0, 0)))

    print("\nBlocked cell (0, 2):")
    print(neighbors(maze, (0, 2)))

    print("\nCell with multiple neighbors (1, 1):")
    print(neighbors(maze, (1, 1)))