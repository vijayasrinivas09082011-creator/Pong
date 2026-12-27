import pygame


class Ball:
    def __init__(self, x, y, screenWidth, screenHeight):
        self.sw = screenWidth
        self.sh = screenHeight
        self._x = x
        self._y = y
        self._loc = [x, y]
        self.hitbox = pygame.Rect(x, y, self.r * 2, self.r * 2)
        self.vel = 1
        self.x_speed = self.vel
        self.y_speed = self.vel

    def draw(self, color, win):
        pygame.draw.circle(surface=win, color=color, center=self.loc, radius=self.r)

    @property
    def r(self):
        return 20

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @x.setter
    def x(self, val):
        if val >= 0 and self.r * 2 + val <= self.sw:
            self._x = val
            self.hitbox.x = val
            self._loc[0] = val

    @y.setter
    def y(self, val):
        if val >= 0 and self.r * 2 + val <= self.sh:
            self._y = val
            self.hitbox.y = val
            self._loc[1] = val

    @property
    def loc(self):
        return tuple(self._loc)

    @property
    def sw(self):
        return self._sw

    @sw.setter
    def sw(self, val):
        self._sw = val

    @property
    def sh(self):
        return self._sh

    @sh.setter
    def sh(self, val):
        self._sh = val

    @property
    def hitbox(self):
        return self._hitbox

    @hitbox.setter
    def hitbox(self, val):
        self._hitbox = val

    @property
    def vel(self):
        return self._vel

    @vel.setter
    def vel(self, val):
        self._vel = val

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

