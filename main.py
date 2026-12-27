import pygame
from ball import Ball
from paddle import Player
from game_utils import *


class Pong():
    
    
    def __init__(self):
        self.WIN =  pygame.display.set_mode((WIDTH, HEIGHT)) # type: ignore
        self.run = True
        self.CLOCK = pygame.time.Clock()
        self.ball = Ball(WIDTH//2, HEIGHT//2) # type: ignore
        self.p1 = Player(P_WIDTH, HEIGHT//2 - P_HEIGHT//2)
        self.p2 = Player(WIDTH - 2 * P_WIDTH, HEIGHT//2 - P_HEIGHT//2)

    def draw(self):
        self.WIN.fill(BLACK)     # type: ignore
        self.ball.draw(self.WIN)
        self.p1.draw(self.WIN)
        self.p2.draw(self.WIN)
        pygame.display.update()

    def run_game(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    break
            if self.run:
                self.draw()
                self.CLOCK.tick(60)
        




if __name__ == "__main__":
    pygame.init()
    game = Pong()
    game.run_game()
