import pygame
from game_utils import vars
from ball import Ball


class Player:
    count = 0
    def __init__(self, x, y, isBot = False):
        Player.count += 1
        self._x = x
        self._y = y
        self.isBot = isBot
        self._hitbox = pygame.Rect(x,y, vars["P_WIDTH"],  vars["P_HEIGHT"])
        self._vel = 12
        self._lives = vars["LIVES"]
        self._loc = [self.x, self.y]
        self.title = "Player" if not isBot else "Bot"
        self.title += f" {Player.count}"

    def draw(self, win):
        pygame.draw.rect(win, vars["WHITE"], self.hitbox, border_radius=10)

    def move(self, keys, up_key, down_key):
        if keys[up_key]:
            self.y -= self.vel
        if keys[down_key]:
            self.y += self.vel

    def handle_ball_paddle_collision(self, ball : Ball):
        didCollide = self.didHit(ball)
        if didCollide:
            if self.x < vars["WIDTH"]//2: # paddle 1
                ball.x = self.hitbox.centerx + vars["P_WIDTH"]/2 + ball.r
            else: # paddle 2
                ball.x = self.hitbox.centerx - vars["P_WIDTH"]/2 - ball.r
            ball.x_speed *= -1
            if ball.x_speed < 0:
                ball.x_speed = max(ball.x_speed - 0.5, -ball.max_speed)
            else:
                ball.x_speed = min(ball.x_speed + 0.5, ball.max_speed)
            ball.move()
            self.position_based_y_speed(ball)

    def didHit(self, ball: Ball) -> bool:
        bx, by = ball.loc
        closest_x = max(self.hitbox.left, min(bx, self.hitbox.right))
        closest_y = max(self.hitbox.top, min(by, self.hitbox.bottom))

        dx = bx - closest_x
        dy = by - closest_y
        return (dx * dx + dy * dy) <= (ball.r * ball.r)



    def position_based_y_speed(self, ball):
        distanceFromCenter = abs(ball.y - self.hitbox.centery)
        ball.y_speed *= 1 + (distanceFromCenter)/(vars["P_HEIGHT"]//2) 
        if ball.y_speed < 0:
            ball.y_speed = max(ball.y_speed, -ball.max_speed)
        else:
            ball.y_speed = min(ball.y_speed, ball.max_speed )
        
    @staticmethod
    def get_lower_lives(p1 : Player, p2 : Player): # only used when one player has 0, so you don't need to check
        if p1.lives > p2.lives: # player 2 wins
            return p1.title, p2.title
        else: # player 1 wins
            return p2.title, p1.title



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

    @lives.setter
    def lives(self, l):
        self._lives = l
