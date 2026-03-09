# 8-Puzzle Solver using A* Algorithm (No external libraries)
# Author: Senior Programming Expert

from typing import List, Tuple, Optional

# Define the goal state
GOAL_STATE = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]  # 0 represents the blank tile
]

# Directions for moving the blank tile: up, down, left, right
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class PuzzleState:
    def __init__(self, board: List[List[int]], g_cost: int, parent: Optional['PuzzleState']):
        self.board = board
        self.g_cost = g_cost  # Cost from start node
        self.h_cost = self.heuristic()  # Estimated cost to goal
        self.f_cost = self.g_cost + self.h_cost  # Total cost
        self.parent = parent

    def heuristic(self) -> int:
        """Manhattan distance heuristic."""
        distance = 0
        for i in range(3):
            for j in range(3):
                value = self.board[i][j]
                if value != 0:
                    goal_x = (value - 1) // 3
                    goal_y = (value - 1) % 3
                    distance += abs(i - goal_x) + abs(j - goal_y)
        return distance

    def get_blank_position(self) -> Tuple[int, int]:
        """Find the position of the blank (0)."""
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return i, j
        return -1, -1  # Should never happen

    def generate_neighbors(self) -> List['PuzzleState']:
        """Generate all possible moves from current state."""
        neighbors = []
        x, y = self.get_blank_position()
        for dx, dy in MOVES:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 3 and 0 <= ny < 3:
                new_board = [row[:] for row in self.board]
                # Swap blank with the target tile
                new_board[x][y], new_board[nx][ny] = new_board[nx][ny], new_board[x][y]
                neighbors.append(PuzzleState(new_board, self.g_cost + 1, self))
        return neighbors

    def __eq__(self, other):
        return self.board == other.board

    def __hash__(self):
        return hash(str(self.board))


def a_star(start_board: List[List[int]]) -> Optional[PuzzleState]:
    """A* search to solve the 8-puzzle."""
    start_state = PuzzleState(start_board, 0, None)
    open_set = {start_state}
    closed_set = set()

    while open_set:
        # Pick state with lowest f_cost
        current = min(open_set, key=lambda o: o.f_cost)

        if current.board == GOAL_STATE:
            return current  # Goal reached

        open_set.remove(current)
        closed_set.add(current)

        for neighbor in current.generate_neighbors():
            if neighbor in closed_set:
                continue
            if neighbor not in open_set:
                open_set.add(neighbor)
            else:
                # If found a cheaper path to neighbor
                existing = next(s for s in open_set if s == neighbor)
                if neighbor.g_cost < existing.g_cost:
                    existing.g_cost = neighbor.g_cost
                    existing.parent = current
                    existing.f_cost = existing.g_cost + existing.h_cost
    return None


def reconstruct_path(state: PuzzleState) -> List[List[List[int]]]:
    """Reconstruct path from start to goal."""
    path = []
    while state:
        path.append(state.board)
        state = state.parent
    return path[::-1]  # Reverse to get start → goal


def print_board(board: List[List[int]]):
    """Pretty print the puzzle board."""
    for row in board:
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print()


if __name__ == "__main__":
    # Example start state (solvable)
    start_state = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]

    print("Initial State:")
    print_board(start_state)

    result = a_star(start_state)

    if result:
        path = reconstruct_path(result)
        print(f"Solution found in {len(path) - 1} moves:\n")
        for step in path:
            print_board(step)
    else:
        print("No solution exists for the given puzzle.")
