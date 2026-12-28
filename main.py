import pygame
from ball import Ball
from paddle import Player
from game_utils import vars
from bot import Bot
import asyncio
pygame.font.init()


class Pong():
    
    
    def __init__(self):
        pygame.init()
        self.WIN =  pygame.display.set_mode((vars["WIDTH"], vars["HEIGHT"]))
        self.run = True
        self.CLOCK = pygame.time.Clock()
        self.ball = Ball(vars["WIDTH"]//2, vars["HEIGHT"]//2)
        self.p1 = Player(vars["P_WIDTH"], vars["HEIGHT"]//2 - vars["P_HEIGHT"]//2)
        self.p2 = Bot(vars["WIDTH"] - 2 * vars["P_WIDTH"], vars["HEIGHT"]//2 - vars["P_HEIGHT"]//2)
        self.font = pygame.font.SysFont(None, 100)

    def draw(self):
        self.WIN.fill(vars["BLACK"])  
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
            (vars["WIDTH"] - 10 - p2Text.get_width(), 10)
        )


    def check_movement(self):
        keys = pygame.key.get_pressed()
        self.p1.move(keys, up_key=pygame.K_w, down_key=pygame.K_s)
        if self.p2.isBot:
            self.p2.move(self.ball)
        else:
            self.p2.move(keys,up_key=pygame.K_UP, down_key=pygame.K_DOWN)
        self.ball.move()
        self.handle_collisions()

    def handle_collisions(self):
        self.p1.hit(self.ball)
        self.p2.hit(self.ball)
        if self.ball.x <= 0:
            self.p1.lives -= 1
            self.ball.reset_ball()
        if self.ball.radius * 2 + self.ball.x >= vars["WIDTH"]:
            self.p2.lives -= 1
            self.ball.reset_ball()
            
    async def run_game(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    break
            if self.run:
                self.check_movement()
                self.draw()
                self.CLOCK.tick(60)
                await asyncio.sleep(0)
        

if __name__ == "__main__":
    game = Pong()
    asyncio.run(game.run_game())
