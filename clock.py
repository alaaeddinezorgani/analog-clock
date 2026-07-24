import pygame
import pygame.gfxdraw

DARK_GREY = (45, 45, 45)
LIGHT_GREY = (229, 229, 229)
WHITE = (255, 255, 255)

class AnalogClock:
    def __init__(self, size, position):
        self.__size = size
        self.__position = position

    def update(self):
        pass

    def draw(self, window):
        self.__draw_face(window)


    def __draw_circle(self, window, position, size, color):
        pygame.gfxdraw.aacircle(window, position[0], position[1], size, color)
        pygame.gfxdraw.filled_circle(window, position[0], position[1], size, color)
    
    def __draw_face(self, window):
        self.__draw_circle(window, self.__position, self.__size, DARK_GREY)
        self.__draw_circle(window, self.__position, self.__size - 30, LIGHT_GREY)
        self.__draw_circle(window, self.__position, self.__size - 40, WHITE)

