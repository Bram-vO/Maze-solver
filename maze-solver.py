import numpy as np
import matplotlib.pyplot as plt
from maze_env import make_maze, plot_maze
from scipy.ndimage import shift
import time



dist = {} 	# shortest path to each node
graph = {}
prev = {} 	# stores the fastest node to current node
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
size = 1001
maze, start = make_maze(n=size, seed = 22345)
start_time = time.perf_counter()
end = [100, 22] # temporary

# find the nodes

# 1. Convert open paths (False) to 1, walls (True) to 0 
open_grid = (~maze).astype(int) 
# 2. Shift in all 4 directions and sum them together so you get a matrix with the values being the # of open neighbors
open_neighbors_grid = ( 
    shift(open_grid, (-1, 0), cval=0, order=0)
    + shift(open_grid, (1, 0), cval=0, order=0)
    + shift(open_grid, (0, -1), cval=0, order=0)
    + shift(open_grid, (0, 1), cval=0, order=0)
)
is_node = (~maze) & (open_neighbors_grid >= 3)
y_node, x_node = np.where(is_node)
nodes = set(zip(x_node.tolist(), y_node.tolist()))
nodes.add(tuple(start))
nodes.add(tuple(end))
graph = {node: {} for node in sorted(nodes)}
print('Nodes found in', round(time.perf_counter() - start_time, 2), 'seconds')
# find the distances between nodes
for x, y in graph:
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
                if (cur_x, cur_y) != (x, y): 
                    current_shortest = graph[(x, y)].get((cur_x, cur_y), float('inf')) 
                    graph[(x, y)][(cur_x, cur_y)] = min(current_shortest, distance)
                break 
            step_found = False 
            for step_x, step_y in directions: 
                nxt_x, nxt_y = step_x + cur_x, step_y + cur_y 
                if not maze[nxt_y, nxt_x] and (nxt_x, nxt_y) != (prev_x, prev_y): 
                    prev_x, prev_y = cur_x, cur_y 
                    cur_x, cur_y = nxt_x, nxt_y 
                    distance += 1 
                    step_found = True 
                    break
            if not step_found:
                break
print('Done in', round(time.perf_counter() - start_time, 2), 'seconds')