import pygame
import sys

pygame.init()
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Analog Clock")

clock = pygame.time.Clock()


while True:
    # 1. event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    # 2. updating state

    # 3. drawing
    pygame.display.update()
    clock.tick(15)
