# Blocks World Problem using Simple & Steepest Ascent Hill Climbing


import copy

def heuristic(state, goal):
    misplaced = 0
    for stack_idx in range(len(goal)):
        for block_idx in range(len(goal[stack_idx])):
            if block_idx >= len(state[stack_idx]) or state[stack_idx][block_idx] != goal[stack_idx][block_idx]:
                misplaced += 1
    return misplaced

def generate_neighbors(state):
    neighbors = []
    for i in range(len(state)):
        if not state[i]: 
            continue
        for j in range(len(state)):
            if i != j:
                new_state = copy.deepcopy(state)
                block = new_state[i].pop()
                new_state[j].append(block)
                neighbors.append(new_state)
    return neighbors

def simple_hill_climbing(start, goal):
    current = start
    current_h = heuristic(current, goal)
    steps = 0

    while True:
        neighbors = generate_neighbors(current)
        found_better = False
        for neighbor in neighbors:
            h = heuristic(neighbor, goal)
            if h < current_h:
                current = neighbor
                current_h = h
                found_better = True
                steps += 1
                break 
        if not found_better:
            break  
    return current, current_h, steps

def steepest_ascent_hill_climbing(start, goal):
    current = start
    current_h = heuristic(current, goal)
    steps = 0

    while True:
        neighbors = generate_neighbors(current)
        best_neighbor = None
        best_h = current_h

        for neighbor in neighbors:
            h = heuristic(neighbor, goal)
            if h < best_h:
                best_h = h
                best_neighbor = neighbor

        if best_neighbor is None:
            break 
        else:
            current = best_neighbor
            current_h = best_h
            steps += 1
    return current, current_h, steps

if __name__ == "__main__":
    
    start_state = [["A", "B"], ["C"], []]
    goal_state = [["C", "B", "A"], [], []]

    print("Initial State:", start_state)
    print("Goal State:", goal_state)

   
    final_state_simple, h_simple, steps_simple = simple_hill_climbing(start_state, goal_state)
    print("\nSimple Hill Climbing:")
    print("Final State:", final_state_simple)
    print("Heuristic:", h_simple, "Steps:", steps_simple)

    
    final_state_steep, h_steep, steps_steep = steepest_ascent_hill_climbing(start_state, goal_state)
    print("\nSteepest Ascent Hill Climbing:")
    print("Final State:", final_state_steep)
    print("Heuristic:", h_steep, "Steps:", steps_steep)
