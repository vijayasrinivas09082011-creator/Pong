import pygame
from game_utils import vars
import random
import asyncio

class Ball:
    def __init__(self, x, y, radius=20):
        self._x = x
        self._y = y
        self._loc = [x, y]
        self._vel = 10
        self._r = radius
        self.max_speed = 18
        self._hitbox = pygame.Rect(x, y, self.r * 2, self.r * 2)
        self.hitbox.center = (x,y)
        self._x_speed = random.choice([-self.vel, self.vel])
        self._y_speed = random.choice([-self.vel, self.vel])
        self.is_out_of_bounds = False

    def draw(self, win):
        pygame.draw.circle(surface=win, color=vars["WHITE"], center=self.loc, radius=self.r)

    def move(self):
        self.x = self.x + self.x_speed
        self.y = self.y + self.y_speed

    async def reset_ball(self):
        self.x = vars["WIDTH"]//2
        self.y = vars["HEIGHT"]//2
        self._x_speed = random.choice([-self.vel, self.vel])
        self._y_speed = random.choice([-self.vel, self.vel])
        await asyncio.sleep(125/1000)

    @property
    def r(self):
        return self._r

    @r.setter
    def r(self, r):
        self._r = r

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @x.setter
    def x(self, val):
        if val - self.r >= 0 and self.r + val <= vars["WIDTH"]:
            self._x = val
            self.hitbox.center = (self._x, self._y)
            self._loc[0] = val
            return 
        self.is_out_of_bounds = True
        

    @y.setter
    def y(self, val):
        if val - self.r >= 0 and self.r + val <= vars["HEIGHT"]:
            self._y = val
            self._loc[1] = val
            self.hitbox.center = (self._x, self._y)
            return 
        self.y_speed *= -1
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

    @x_speed.setter
    def x_speed(self, val):
        self._x_speed = val

    @property
    def y_speed(self):
        return self._y_speed

    @y_speed.setter
    def y_speed(self, val):
        self._y_speed = val


