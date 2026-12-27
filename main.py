import pygame
from ball import Ball
from paddle import Player
from game_utils import WIDTH, HEIGHT, BLACK, P_WIDTH, P_HEIGHT
pygame.font.init()


class Pong():
    
    
    def __init__(self):
        self.WIN =  pygame.display.set_mode((WIDTH, HEIGHT)) # type: ignore
        self.run = True
        self.CLOCK = pygame.time.Clock()
        self.ball = Ball(WIDTH//2, HEIGHT//2) # type: ignore
        self.p1 = Player(P_WIDTH, HEIGHT//2 - P_HEIGHT//2)
        self.p2 = Player(WIDTH - 2 * P_WIDTH, HEIGHT//2 - P_HEIGHT//2)
        self.font = pygame.font.SysFont("comicsans", 50)

    def draw(self):
        self.WIN.fill(BLACK)     # type: ignore
        self.ball.draw(self.WIN)
        self.p1.draw(self.WIN)
        self.p2.draw(self.WIN)
        self.draw_life_count()
        pygame.display.update()

    def draw_life_count(self):
        p1Text = self.font.render(f"{self.p1.lives}", 1, "#2277CC")
        p2Text = self.font.render(f"{self.p2.lives}",1, "#2277CC")

        self.WIN.blit(p1Text, (10,10))
        self.WIN.blit(p2Text, 
            (WIDTH - 10 - p2Text.get_width(), 10)
        )


    def check_movement(self):
        keys = pygame.key.get_pressed()
        self.p1.move(keys, up_key=pygame.K_w, down_key=pygame.K_s)
        self.p2.move(keys,up_key=pygame.K_UP, down_key=pygame.K_DOWN)




    def run_game(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    break
            if self.run:
                self.check_movement()
                self.draw()
                self.CLOCK.tick(60)
        




if __name__ == "__main__":
    pygame.init()
    game = Pong()
    game.run_game()
