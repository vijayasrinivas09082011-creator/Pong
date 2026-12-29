from paddle import Player
from game_utils import vars
import random

class Bot(Player):
    def __init__(self, x, y):
        super().__init__(x,y, True)

    def move(self, ball):
            chance = random.random() > 0.5
            if ball.x == vars["WIDTH"]//2 and ball.y== vars["HEIGHT"]:
                self.y = ball.y
            if chance:
                if self.y - vars["P_WIDTH"] < ball.y < self.y:
                    pass
                elif ball.y < self.hitbox.centery:
                    self.y -= self.vel
                else:
                    self.y += self.vel