import pygame
from game_utils import *




class Player:

    def __init__(self, x, y):
        self._x = x
        self._y = y
        self._hitbox = pygame.Rect(x,y, P_WIDTH, P_HEIGHT)
        self._vel = 10
        self._lives = 11
        self._loc = [self.x, self.y]

    def draw(self, win):
        pygame.draw.rect(win, WHITE, self.hitbox)


    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, val):
        if val >= 0 and val + P_HEIGHT <= HEIGHT:
            self.y = val
            self.hitbox.y = val
            self._loc[1] = val

    @property
    def loc(self):
        return tuple(self._loc)

    @property
    def hitbox(self):
        return self._hitbox

    @property
    def vel(self):
        return self._vel

    @property
    def lives(self):
        return self._lives
