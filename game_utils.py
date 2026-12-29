import pygame
pygame.font.init()


WIDTH = 1280
HEIGHT = 720
BLACK = (0,0,0)
WHITE = (255, 255, 255)
P_WIDTH = 20
P_HEIGHT = HEIGHT//4
BLUE = "#2277CC"
LIVES = 1

vars = {
    "WIDTH" : WIDTH,
    "HEIGHT" : HEIGHT,
    "BLACK" : BLACK,
    "WHITE" : WHITE,
    "P_WIDTH": P_WIDTH,
    "P_HEIGHT" : P_HEIGHT,
    "BLUE" : BLUE,
    "LIVES": LIVES
}   

class StartScreen:
    def __init__(self):
        self.isDone = False
        self.choice = 0 # 1 = player v player, 2 = player v bot
        self.font = pygame.sysfont.Font(None, 200)
        self.w = WIDTH
        self.h = HEIGHT
        self.WIN = pygame.display.set_mode((self.w, self.h))
        self.button_width = self.w//3
        self.button_height = self.h//8
        self.TITLE = self.font.render("PONG", 1, WHITE)
        self.play_player = pygame.Rect(self.w//2 - self.button_width//2, self.h//2 - self.button_height//2, self.button_width, self.button_height)
        self.play_bot = pygame.Rect(self.w//2 - self.button_width//2, self.play_player.bottomright[1] + self.button_height//2, self.button_width, self.button_height)

    def draw(self):
        self.WIN.fill(BLACK)
        self.draw_buttons()
        self.draw_title()
        pygame.display.update()


    def draw_buttons(self):
        pygame.draw.rect(surface=self.WIN, rect=self.play_player, color=WHITE, border_radius=100)
        pygame.draw.rect(surface=self.WIN, rect=self.play_bot, color=BLUE, border_radius=100)


    def draw_title(self):
        self.WIN.blit(self.TITLE,
            (self.w//2 - self.button_width//2, self.play_player.bottomright[1] - self.button_height - self.TITLE.get_height())          
        )

    def main_loop(self):
        while not self.isDone:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.isDone = True
                    break
                self.draw()

if __name__ == "__main__":
    g = StartScreen()
    g.main_loop()