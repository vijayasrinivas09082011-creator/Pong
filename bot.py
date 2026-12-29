from paddle import Player
from game_utils import vars
import random

class Bot(Player):
    def __init__(self, x, y):
        super().__init__(x,y, True)

    def move(self, ball):
        chance = random.random() > 0.7
        if ball.x == vars["WIDTH"]//2 and ball.y == vars["HEIGHT"]//2:
            self.y = ball.y - vars["P_HEIGHT"]//2
        if chance:
            if abs(ball.y - self.hitbox.centery) < vars["P_WIDTH"]:
                pass
            elif ball.y > self.hitbox.centery:
                self.y += self.vel
            elif ball.y < self.hitbox.centery:
                self.y -= self.vel