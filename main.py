import pygame

class Pong():
    WIDTH = 1280
    HEIGHT = 720
    BLACK = (0,0,0)
    PADDLE_WIDTH = 20
    PADDLE_HEIGHT = HEIGHT//5
    def __init__(self):
        self.WIN =  pygame.display.set_mode((Pong.WIDTH, Pong.HEIGHT))
        self.run = True
        self.CLOCK = pygame.time.Clock()

    def draw(self):
        self.WIN.fill(Pong.BLACK)    


    def run_game(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    break
                if self.run:
                    self.draw
        




if __name__ == "__main__":
    game = Pong()
    game.run_game()
