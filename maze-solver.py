import numpy as np
import matplotlib.pyplot as plt
from maze_env import make_maze, plot_maze


size = 119
maze, start = make_maze(n=size, seed = 22345)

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
                 if [maze[x, y+1], maze[x+1, y], maze[x-1, y], maze[x, y-1]].count(False) == 1 and not maze[x,y]:
                     maze[x, y] = True
        if np.array_equal(prev_maze, maze):
            break
    return maze

maze = dead_end_filling(maze,size)
    