import pygame
from ball import Ball
from paddle import Player
from game_utils import vars, StartScreen, Button
from bot import Bot
import asyncio
pygame.font.init()


class Pong:
    def __init__(self):
        pygame.init()
        self.WIN =  pygame.display.set_mode((vars["WIDTH"], vars["HEIGHT"]))
        self.run = True
        self.CLOCK = pygame.time.Clock()
        self.font = pygame.font.Font(None, 100)
        self.ball = Ball(vars["WIDTH"]//2, vars["HEIGHT"]//2)
        self.p1 = None
        self.p2 = None
        self.pause_button = Button(vars["WIDTH"]//2 - 50, 10, 100, 100, vars["PAUSE_BUTTON"])
        self.play_button = Button (vars["WIDTH"]//2 - 50, 10, 100, 100, vars["PLAY_BUTTON"])
        self.is_paused = False
        self.is_paused_dict = {
            False : self.pause_button,
            True : self.play_button,
        }
        self.start_screen = StartScreen()
        pygame.display.set_caption("Pong")

    def draw(self):
        if self.is_paused:
            self.draw_help_screen()
            self.draw_pause_play_button()
        else:
            self.WIN.fill(vars["BLACK"])  
            self.draw_pause_play_button()
            self.p1.draw(self.WIN)
            self.p2.draw(self.WIN)
            self.draw_life_count()
            self.ball.draw(self.WIN)
        pygame.display.update()

    def draw_pause_play_button(self):
        self.is_paused_dict[self.is_paused].draw(self.WIN)

    def draw_help_screen(self):
        self.WIN.blit(
            vars["HELP_SCREEN"],
            (vars["WIDTH"]//2 - 250,
            vars["HEIGHT"]//2 - 250)
        )

    async def start_countdown(self,):
        for phrase in ("3","2", "1", "Start"):
            if not self.run : return
            self.draw()
            text = self.font.render(phrase, 1,"WHITE")
            self.WIN.blit(
                text,
                (vars["WIDTH"]//2 - text.get_width()//2,
                 vars["HEIGHT"]//2 - text.get_height()//2 - self.ball.r * 3)
            )
            pygame.display.update()
            await asyncio.sleep(500/1000)

    def draw_life_count(self):
        p1Text = self.font.render(f"{self.p1.lives}", 1, vars["BLUE"])
        p2Text = self.font.render(f"{self.p2.lives}",1, vars["BLUE"])

        self.WIN.blit(p1Text, (10,10))
        self.WIN.blit(p2Text, 
            (vars["WIDTH"] - 10 - p2Text.get_width(), 10)
        )


    async def check_movement(self):
        self.ball.move()
        if self.ball.is_out_of_bounds:
            await self.handle_out_of_bounds()
            self.ball.is_out_of_bounds = False
        keys = pygame.key.get_pressed()
        self.p1.move(keys, up_key=pygame.K_w, down_key=pygame.K_s)
        if self.p2.isBot:
            self.p2.move(self.ball)
        else:
            self.p2.move(keys,up_key=pygame.K_UP, down_key=pygame.K_DOWN)
        self.p1.handle_ball_paddle_collision(self.ball)
        self.p2.handle_ball_paddle_collision(self.ball)

    async def handle_out_of_bounds(self):
        if self.ball.hitbox.centerx < vars["WIDTH"]//2:# player 1
            self.p1.lives -= 1
        else: # player 2
            self.p2.lives -= 1
        await self.ball.reset_ball()
        await self.check_loser()

    async def check_loser(self):
        if self.p1.lives == 0 or self.p2.lives == 0:
            winner,loser = Player.get_lower_lives(self.p1, self.p2)
            await self.lose_screen(winner, loser)
            self.run = False


    async def lose_screen(self, winner, loser):
        self.draw()
        text = self.font.render(f"{winner} won, {loser} lost", 1, vars["BLUE"])
        print(f"{winner} won, {loser} lost")
        self.WIN.blit(text,
                    (vars["WIDTH"]//2  - text.get_width()//2,
                     vars["HEIGHT"] //2 - text.get_height()//2
                )
            )
        pygame.display.update()
        await asyncio.sleep(3000/1000)
        
    async def run_game(self):
        while self.run and not self.start_screen.isDone:
            self.start_screen.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    break
                await self.start_screen.handle_event(event)
            await asyncio.sleep(0)

        self.p1 = Player(vars["P_WIDTH"], vars["HEIGHT"]//2 - vars["P_HEIGHT"]//2)
        if self.start_screen.choice == 2:
            self.p2 = Bot(vars["WIDTH"] - 2 * vars["P_WIDTH"], vars["HEIGHT"]//2 - vars["P_HEIGHT"]//2)
        else:
            self.p2 = Player(vars["WIDTH"] - 2 * vars["P_WIDTH"], vars["HEIGHT"]//2 - vars["P_HEIGHT"]//2)
        await self.start_countdown()
        while self.run and self.start_screen.isDone:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    break
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.is_paused_dict[self.is_paused].rect.collidepoint(event.pos):
                    self.is_paused = not self.is_paused
            if self.run:
                if not self.is_paused:
                    await self.check_movement()
                self.draw()
                self.CLOCK.tick(60)
                await asyncio.sleep(0)
        

if __name__ == "__main__":
    game = Pong()
    asyncio.run(game.run_game())
