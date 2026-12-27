import pygame
from game_utils import vars


class Ball:
    def __init__(self, x, y, radius=20):
        self._x = x
        self._y = y
        self._loc = [x, y]
        self._vel = 1
        self.radius = radius
        self._hitbox = pygame.Rect(x, y, radius * 2, radius * 2)
        self._x_speed = self.vel
        self._y_speed = self.vel

    def draw(self, win):
        pygame.draw.circle(surface=win, color=vars["WHITE"], center=self.loc, radius=self.radius)
    
    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, r):
        self._radius = r

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @x.setter
    def x(self, val):
        if val >= 0 and self.radius * 2 + val <= vars["WIDTH"]:
            self._x = val
            self.hitbox.x = val
            self._loc[0] = val

    @y.setter
    def y(self, val):
        if val >= 0 and self.radius * 2 + val <= vars["HEIGHT"]:
            self._y = val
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
    def x_speed(self):
        return self._x_speed

    @property
    def y_speed(self):
        return self._y_speed


