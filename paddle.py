import pygame
from game_utils import vars




class Player:

    def __init__(self, x, y):
        self._x = x
        self._y = y
        self._hitbox = pygame.Rect(x,y, vars["P_WIDTH"],  vars["P_HEIGHT"])
        self._vel = 10
        self._lives = 11
        self._loc = [self.x, self.y]

    def draw(self, win):
        pygame.draw.rect(win, vars["WHITE"], self.hitbox)

    def move(self, keys, up_key, down_key,):
        if keys[up_key]:
            self.y -= self.vel
        if keys[down_key]:
            self.y += self.vel


    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, val):
        if val >= 5 and val +  vars["P_HEIGHT"] + 5 <= vars["HEIGHT"]: # a little padding so it doesn't go all the way to the edge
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
    def lives(self):
        return self._lives
