import numpy as np
import matplotlib.pyplot as plt
from maze_env import make_maze, plot_maze

dist = {} 	# shortest path to each node
graph = {}
prev = {} 	# stores the fastest node to current node
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
size = 101
maze, start = make_maze(n=size, seed = 22345)

def count_open_neighbor(maze, x, y):
    """Counts surrounding open cells (where maze[nx][ny] == False / 0).""" 
    count = 0 
    for dx, dy in directions: 
        if maze[y + dy, x + dx] == False:
            count += 1
    return count
def dead_end_filling(maze,size):
    """
    SUMMARY.

    Parameters
    ----------
    maze : TYPE
        DESCRIPTION.

    Returns
    -------
    None
    """
    while True:
        prev_maze = maze.copy()
        for x in range(1, size-1):
            for y in range(1, size-1):
                 if count_open_neighbor(maze, x, y) < 2 and not maze[y, x]:
                     maze[y, x] = True
        if np.array_equal(prev_maze, maze):
            break
    return maze

#maze = dead_end_filling(maze, size)

end_pos = [100, 22] # temporary



# find the nodes
for x in range(1, size-1):
    for y in range(1, size-1):
        if maze[y, x] == False:
            if (x, y) == tuple(start) or (x, y) == tuple(end_pos) or count_open_neighbor(maze, x, y) > 2:
                graph[(x,y)] = {}

# find the distances between nodes
for x, y in graph: 	# run for each key
	for i in range(len(directions)):
		dx, dy = directions[i]
		cur_x, cur_y = x + dx, y + dy

		# if there is instantly a wall in this direction, skip this direction
		if maze[cur_y, cur_x] == True:
			continue

		distance = 1
		prev_x, prev_y = x, y

		while True:
			if (cur_x, cur_y) in graph:
				graph[(x, y)][(cur_x, cur_y)] = distance
				break
			
			for step_x, step_y in directions:
				step_x, step_y = step_x + cur_x, step_y + cur_y
				if maze[step_y, step_x] == False and (step_x, step_y) != (prev_x, prev_y):
					prev_x, prev_y = cur_x, cur_y
					cur_x, cur_y = step_x, step_y
					distance += 1
					break
print('Done')