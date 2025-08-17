import pygame as py
import time, random
import numpy as np
from itertools import zip_longest

rows, columns = int(input("Enter number of rows: ")), int(input("Enter number of columns: "))
line_wd, cell_wd, border = 1, 9, 20
cpl = line_wd + cell_wd
width, height = (cpl)*columns + 2*border, (cpl)*rows + 2*border
white, black = (255, 255, 255), (0, 0, 0)
prev_direct = 1

maze_directions = [[3 if j == columns - 1 else 2 for j in range(columns)] for i in range(rows)]
maze_directions[rows-1][columns-1] = 0
maze_points = np.array([[[(j, i), (j, i-1), (j+1, i), (j, i+1), (j-1, i)]
                for j in range (border, (columns+1)*cpl + border, cpl)]
                for i in range (border, (rows+1)*cpl + border, cpl)])

py.init()
screen = py.display.set_mode((width, height))
screen.fill(white)
py.draw.rect(screen, black, (border, border, width-2*border+1, height-2*border+1), line_wd)
for row in maze_points[:-1]:
    py.draw.line(screen, black, row[0][0], row[-2][0], line_wd)
py.display.flip()

origin = (rows - 1, columns - 1)
direction_hash = {1: (-1, 0), 2: (0, 1), 3: (1, 0), 4: (0, -1)}
prev_direct_hash = {1: 3, 2: 4, 3: 1, 4: 2}
maze_points_hash = {1: ((0, 0, 2), (0, 1, 4)),
                    2: ((0, 1, 3), (1, 1, 1)),
                    3: ((1, 0, 2), (1, 1, 4)),
                    4: ((0, 0, 3), (1, 0, 1))}

running = True
while running:
    available_directions = [direction for condition, direction in [
                            (origin[0] != rows - 1, 3),
                            (origin[0] != 0, 1),
                            (origin[1] != columns - 1, 2),
                            (origin[1] != 0, 4)] if condition]
    available_directions.remove(prev_direct)

    origin_direction = random.choice(available_directions)
    maze_directions[origin[0]][origin[1]] = origin_direction

    points1 = (tuple(a+b for a,b in zip_longest(origin, maze_points_hash[origin_direction][0], fillvalue=0)),
              tuple(a+b for a,b in zip_longest(origin, maze_points_hash[origin_direction][1], fillvalue=0)))
    origin = np.add(origin, direction_hash[origin_direction])
    prev_direct = prev_direct_hash[origin_direction]
    origin_direction = maze_directions[origin[0]][origin[1]]
    points2 = (tuple(a+b for a,b in zip_longest(origin, maze_points_hash[origin_direction][0], fillvalue=0)),
              tuple(a+b for a,b in zip_longest(origin, maze_points_hash[origin_direction][1], fillvalue=0)))

    py.draw.line(screen, black, maze_points[points2[0]], maze_points[points2[1]], line_wd)
    py.draw.line(screen, white, maze_points[points1[0]], maze_points[points1[1]], line_wd)
    maze_directions[origin[0]][origin[1]] = 0
    py.display.flip()

    for event in py.event.get():
        if event.type == py.QUIT:
            running = False

time.sleep(3)
py.quit()