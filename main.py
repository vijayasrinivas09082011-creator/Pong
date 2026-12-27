import pygame
from ball import Ball
from paddle import Player
from game_utils import WIDTH, HEIGHT, WHITE, BLACK

class Pong():
    
    
    def __init__(self):
        self.WIN =  pygame.display.set_mode((Pong.WIDTH, Pong.HEIGHT))
        self.run = True
        self.CLOCK = pygame.time.Clock()
        self.ball = Ball(WIDTH//2, HEIGHT//2, WIDTH,HEIGHT)
        self.player1 = Player(10 + Player.P_WIDTH, HEIGHT//2, Player.P_WIDTH, Player.P_HEIGHT)

    def draw(self):
        self.WIN.fill(BLACK)    
        self.ball.draw(WHITE, self.WIN)
        self.player1.draw(WHITE, self.WIN)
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
