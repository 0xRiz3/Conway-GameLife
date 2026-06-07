import random

def create_grid(width, height):
    # Add ghost rows and columns - default (10, 10)
    return [[0 for j in range(width)] for i in range(height)]

def show_grid(grid):
    for row in grid:
        print(row)

def neighbor_cells(grid, row, column):

    cells = grid[row-1][column-1:column+2].count(1)
    cells += grid[row+1][column-1:column+2].count(1)
    if grid[row][column] == 0:
        cells += grid[row][column-1:column+2].count(1)
    else:
        cells += grid[row][column-1:column+2].count(1) - 1

    return cells

def update_grid(grid):
    new_grid = create_grid(len(grid[0]), len(grid))
    for row in range(1, len(grid)-1):
        for column in range(1, len(grid[0])-1):
            neighbors = neighbor_cells(grid, row, column)
            if grid[row][column] == 0:
                if  neighbors == 3:
                    new_grid[row][column] = 1
                
            else:
                if neighbors == 2 or neighbors == 3:
                    new_grid[row][column] = 1

    return new_grid

def random_cells(grid):
    for row in range(1, len(grid)-1):
        for column in range(1, len(grid[0])-1):
            if random.randint(1, 8) == 1:
                grid[row][column] = 1

    return grid