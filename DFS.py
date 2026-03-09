# Depth First Search for Water Jug Problem 


JUG_A_CAP = 4
JUG_B_CAP = 3
GOAL = 2


visited = []

def dfs(state):
    a, b = state

   
    if a == GOAL or b == GOAL:
        print(f"Reached goal state: {state}")
        return True

 
    visited.append(state)

  
    next_states = []

  
    next_states.append((JUG_A_CAP, b))
   
    next_states.append((a, JUG_B_CAP))
  
    next_states.append((0, b))
  
    next_states.append((a, 0))
   
    pour = min(a, JUG_B_CAP - b)
    next_states.append((a - pour, b + pour))
   
    pour = min(b, JUG_A_CAP - a)
    next_states.append((a + pour, b - pour))

  
    for ns in next_states:
        if ns not in visited:
            print(f"Visiting: {ns}")
            if dfs(ns):
                return True  

    return False


if __name__ == "__main__":
    start_state = (0, 0) 
    print(f"Starting DFS from: {start_state}")
    if not dfs(start_state):
        print("No solution found.")
