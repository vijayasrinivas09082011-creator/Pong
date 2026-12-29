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
    def draw(self):
        self.WIN.fill(BLACK)

    def main_loop(self):
        while not self.isDone:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.isDone = True
                    break


g = StartScreen()
g.main_loop()