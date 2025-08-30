import pygame, sys, random
from pygame.math import Vector2


pygame.init()


screen = pygame.display.set_mode((750, 750))
pygame.display.set_caption("reto snake")

bg_color = (173, 204, 96)
sanake_color = (43, 52, 25)

cell_zize = 30
number_of_cells = 25

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(bg_color)  # Fill the screen with black color
    pygame.display.update()  # Update the display
    