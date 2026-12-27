import pygame
from main import HEIGHT



class Player:
    P_WIDTH = 20
    P_HEIGHT = HEIGHT//5
    def __init__(self, x, y, ScreenWidth, ScreenHeight):
        self._x = x
        self._y = y
        self._hitbox = pygame.rect(x,y, Player.P_HEIGHT, Player.P_WIDTH)
        self._vel = 10
        self._lives = 11
        self._sw = ScreenWidth
        self._sh = ScreenHeight
        self._loc = [self.x, self.y]

    def draw(self, color, win):
        pygame.draw.rect(win, color, self.hitbox)


    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, val):
        if val >= 0 and val + Player.P_HEIGHT <= self.sh:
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

    @property
    def sw(self):
        return self._sw

    @property
    def sh(self):
        return self._sh
    