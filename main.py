import pygame
from functions import *


cell_size = 10
cols = 80
rows = 60

grid = create_grid(cols, rows)
grid = random_cells(grid)
pygame.init()
background_color = (32, 32, 32) 
cell_color = (255, 255, 255)
(width, height) = (800, 620)

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Conway Game of Life')
clock = pygame.time.Clock()

screen.fill(background_color)

run = True
while run:
    screen.fill(background_color)
    grid = update_grid(grid)

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == 1:
                pixel_x = col * cell_size
                pixel_y = row * cell_size 
                pygame.draw.rect(screen, cell_color, (pixel_x, pixel_y, cell_size, cell_size))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    
    pygame.display.update()
    clock.tick(10)

pygame.quit()
