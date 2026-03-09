# Water Jug Problem using BFS 


def water_jug_bfs(jug1_capacity, jug2_capacity, target):
    
    queue = []
    visited = set() 

   
    queue.append((0, 0))

    while queue:
       
        current_state = queue[0]
        queue = queue[1:]

        jug1, jug2 = current_state

       
        if jug1 == target or jug2 == target:
            print(f"Reached target: {current_state}")
            return True

      
        if current_state in visited:
            continue
        visited.add(current_state)

       
        next_states = []

       
        next_states.append((jug1_capacity, jug2))
       
        next_states.append((jug1, jug2_capacity))
       
        next_states.append((0, jug2))
      
        next_states.append((jug1, 0))
       
        pour = min(jug1, jug2_capacity - jug2)
        next_states.append((jug1 - pour, jug2 + pour))
       
        pour = min(jug2, jug1_capacity - jug1)
        next_states.append((jug1 + pour, jug2 - pour))

       
        for state in next_states:
            if state not in visited:
                queue.append(state)

    print("No solution found.")
    return False



if __name__ == "__main__":
    jug1_capacity = 4
    jug2_capacity = 3
    target = 2
    water_jug_bfs(jug1_capacity, jug2_capacity, target)
