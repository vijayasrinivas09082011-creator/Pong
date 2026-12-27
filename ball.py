import pygame
from game_utils import WIDTH, HEIGHT, WHITE, BLACK


class Ball:
    def __init__(self, x, y,):
        self._x = x
        self._y = y
        self._loc = [x, y]
        self._hitbox = pygame.Rect(x, y, self.r * 2, self.r * 2)
        self._vel = 1
        self._x_speed = self.vel
        self._y_speed = self.vel

    def draw(self, color, win):
        pygame.draw.circle(surface=win, color=color, center=self.loc, radius=self.r)

    @property
    def r(self):
        return self.r

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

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
    def x_speed(self):
        return self._x_speed

    @property
    def y_speed(self):
        return self._y_speed


