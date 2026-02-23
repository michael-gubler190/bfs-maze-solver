# Maze Pathfinding with Breadth-First Search (BFS)

## Overview

This project implements a **maze-solving agent** using the **Breadth-First Search (BFS)** algorithm.

The system models a maze as a grid and computes the shortest path from a starting location to a goal location. The solution is returned as an ordered list of movement directions:

```python
['U', 'D', 'L', 'R']
```

Because BFS explores level-by-level, it guarantees the **shortest path in an unweighted grid**.

---

## Project Structure

### `Maze` Class

Represents the maze state.

Each `Maze` instance contains:
- `grid` — 1D list of strings representing walls and open spaces
- `location` — the current position of the agent

#### Key Methods

**`display()`**
- Prints the maze
- Marks the agent’s current location with `*`

**`moves()`**
- Returns a list of valid moves from the current location:
  - `"U"` — up
  - `"D"` — down
  - `"L"` — left
  - `"R"` — right
- Includes boundary checks to prevent index errors
- Prevents movement into walls

**`neighbor(move)`**
- Returns a new `Maze` instance representing the state after making a move

---

### `Agent` Class

Implements the BFS algorithm to solve the maze.

#### `bfs(maze, goal)`

Returns:
- A list of movement directions from start to goal
- `None` if no path exists

Algorithm details:
- Uses a queue for the frontier
- Tracks visited locations using a `set`
- Stores parent relationships to reconstruct the shortest path
- Stops when the goal is reached

---

## How BFS Works in This Project

1. Start at the initial location
2. Explore all valid neighboring cells
3. Add unseen neighbors to the queue
4. Continue level-by-level exploration
5. When the goal is found:
   - Reconstruct the path using stored parent + move data
6. Return the ordered move list

Because BFS explores evenly outward, the first time the goal is reached is guaranteed to be the shortest path.

---

## Example Output

For a simple maze:

```python
['R', 'R', 'D', 'D']
```

Meaning:
- Move Right twice
- Move Down twice

---

## Key Concepts Demonstrated

- Breadth-First Search (BFS)
- Graph traversal
- State space exploration
- Shortest-path in unweighted graphs
- Parent-pointer path reconstruction
- Queue-based search

---

## Possible Extensions

- Convert to A* with heuristics
- Visualize the search process
- Add weighted paths
- Add diagonal movement
- Animate the solution path
- Compare BFS vs DFS performance

---

## Learning Objectives

This project demonstrates:
- How search problems can be modeled as state transitions
- How to implement BFS correctly
- How to reconstruct paths from parent relationships
- How to handle grid boundary conditions safely