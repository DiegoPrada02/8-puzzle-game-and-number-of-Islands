import heapq

# Helper function to compute the Manhattan distance
def manhattan_distance(state, goal_state):
    distance = 0
    for i in range(1, 9):  # Tiles numbered 1 to 8
        x1, y1 = divmod(state.index(i), 3)
        x2, y2 = divmod(goal_state.index(i), 3)
        distance += abs(x1 - x2) + abs(y1 - y2)
    return distance

# A* search algorithm for the 8-puzzle
def a_star(start_state, goal_state):
    open_set = []
    heapq.heappush(open_set, (0, start_state))  # (f_value, state)
    
    came_from = {}
    g_score = {tuple(start_state): 0}
    f_score = {tuple(start_state): manhattan_distance(start_state, goal_state)}
    
    while open_set:
        _, current = heapq.heappop(open_set)
        
        if current == goal_state:
            return reconstruct_path(came_from, current)
        
        for neighbor in get_neighbors(current):
            tentative_g_score = g_score[tuple(current)] + 1
            
            if tuple(neighbor) not in g_score or tentative_g_score < g_score[tuple(neighbor)]:
                came_from[tuple(neighbor)] = current
                g_score[tuple(neighbor)] = tentative_g_score
                f_score[tuple(neighbor)] = tentative_g_score + manhattan_distance(neighbor, goal_state)
                heapq.heappush(open_set, (f_score[tuple(neighbor)], neighbor))
    
    return None  # No solution found

# Reconstruct the path from the came_from map
def reconstruct_path(came_from, current):
    path = [current]
    while tuple(current) in came_from:
        current = came_from[tuple(current)]
        path.append(current)
    return path[::-1]

# Function to get neighboring states by sliding the blank space (0)
def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)
    x, y = divmod(zero_index, 3)
    
    # Possible moves: up, down, left, right
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for dx, dy in moves:
        new_x, new_y = x + dx, y + dy
        if 0 <= new_x < 3 and 0 <= new_y < 3:
            new_state = state[:]
            new_zero_index = new_x * 3 + new_y
            new_state[zero_index], new_state[new_zero_index] = new_state[new_zero_index], new_state[zero_index]
            neighbors.append(new_state)
    
    return neighbors

# Example usage
start_state = [0, 2, 4, 6, 1, 3, 7, 8, 5]
goal_state = [1, 2, 3, 4, 5, 6, 7, 8, 0]

solution_path = a_star(start_state, goal_state)
print(solution_path)
