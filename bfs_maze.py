import time


class Maze():
    def __init__(self, grid: list[str], location: tuple[int]):
        self.grid = grid
        self.location = location


    def display(self):
        for r in range(len(self.grid)):
            for c in range(len(self.grid[r])):
                if (r, c) == self.location:
                    print('\033[96m*\x1b[0m', end=' ')
                else:
                    print(self.grid[r][c], end=' ')
            print()
        print()


    # Return a list of possible moves given the current agent location
    def moves(self):
        possible_moves = []
        r, c = self.location

        rows = len(self.grid)
        cols = len(self.grid[0])

        if r - 1 >= 0 and self.grid[r - 1][c] == " ":
            possible_moves.append("U")

        if r + 1 < rows and self.grid[r + 1][c] == " ":
            possible_moves.append("D")

        if c - 1 >= 0 and self.grid[r][c - 1] == " ":
            possible_moves.append("L")

        if c + 1 < cols and self.grid[r][c + 1] == " ":
            possible_moves.append("R")
        
        return possible_moves


    # Return another Maze instance with a move made
    def neighbor(self, move: str):
        if move == "U":
            return Maze(self.grid, (self.location[0] - 1, self.location[1]))

        if move == "D":
            return Maze(self.grid, (self.location[0] + 1, self.location[1]))

        if move == "L":
            return Maze(self.grid, (self.location[0], self.location[1] - 1))

        if move == "R":
            return Maze(self.grid, (self.location[0], self.location[1] + 1))


# Knows how to find the exit to a maze with BFS.
class Agent():
    
    # Return an ordered list of moves to get the maze to match the goal.
    def bfs(self, maze: Maze, goal: tuple[int]):
        frontier = []
        visited_locations = set()
        parent = {maze.location: None}

        frontier.append(maze.location)
        visited_locations.add(maze.location)

        while frontier:
            curr_location = frontier.pop(0)
            if curr_location == goal:
                path = []
                while parent[curr_location] is not None:
                    previous_location, move = parent[curr_location]
                    path.append(move)
                    curr_location = previous_location
                    
                path.reverse()
                return path
            
            current_maze = Maze(maze.grid, curr_location)
            for move in current_maze.moves():
                new_location = current_maze.neighbor(move).location

                if new_location not in visited_locations:
                    visited_locations.add(new_location)
                    parent[new_location] = (curr_location, move)
                    frontier.append(new_location)
        
        return None


if __name__ == "__main__":
    # Create a maze, solve it with BFS, and console-animate.

    grid = ["XXXXXXXXXXXXXXXXXXXX",
            "X     X    X       X",
            "X XXXXX XXXX XXX XXX",
            "X       X      X X X",
            "X X XXX XXXXXX X X X",
            "X X   X        X X X",
            "X XXX XXXXXX XXXXX X",
            "X XXX    X X X     X",
            "X    XXX       XXXXX",
            "XXXXX   XXXXXX     X",
            "X   XXX X X    X X X",
            "XXX XXX X X XXXX X X",
            "X     X X   XX X X X",
            "XXXXX     XXXX X XXX",
            "X     X XXX    X   X",
            "X XXXXX X XXXX XXX X",
            "X X     X  X X     X",
            "X X XXXXXX X XXXXX X",
            "X X                X",
            "XXXXXXXXXXXXXXXXXX X"]

    maze = Maze(grid, (1, 1))
    maze.display()

    agent = Agent()
    goal = (19, 18)
    path = agent.bfs(maze, goal)

    while path:
        move = path.pop(0)
        maze = maze.neighbor(move)
        time.sleep(0.50)
        maze.display()
