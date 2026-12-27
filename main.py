import pygame
from ball import Ball
class Pong():
    WIDTH = 1280
    HEIGHT = 720
    BLACK = (0,0,0)
    WHITE = (255, 255, 255)
    PADDLE_WIDTH = 20
    PADDLE_HEIGHT = HEIGHT//5
    def __init__(self):
        self.WIN =  pygame.display.set_mode((Pong.WIDTH, Pong.HEIGHT))
        self.run = True
        self.CLOCK = pygame.time.Clock()
        self.ball = Ball(Pong.WIDTH//2, Pong.HEIGHT//2, Pong.WIDTH, Pong.HEIGHT)

    def draw(self):
        self.WIN.fill(Pong.BLACK)    
        self.ball.draw(Pong.WHITE, self.WIN)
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
