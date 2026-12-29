from paddle import Player
from game_utils import vars
import random

class Bot(Player):
    def __init__(self, x, y):
        super().__init__(x,y, True)

    def move(self, ball):
        chance = random.randint(0, 10000) / 10000
        percent = 0.6
        futurey = ball.y + ball.y_speed        
        if chance >= 1 - percent:
            y = self.hitbox.centery
            if y < futurey and self.y <= vars["HEIGHT"] - vars["P_HEIGHT"]:
                self.y += self.vel  
            elif y > futurey and self.y >= 0:
                self.y -= self.vel 
            else:
                return 
