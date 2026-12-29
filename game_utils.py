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
PAUSE_BUTTON = pygame.transform.scale(
    pygame.image.load("sprites/pause.png"),
    (100,100)
)
PLAY_BUTTON = pygame.transform.scale(
    pygame.image.load("sprites/play.png"),
    (100,100)
)
HELP_SCREEN = pygame.transform.scale(
    pygame.image.load("sprites/how_to_play.png"),
    (500,500)
)
HOW_TO_PLAY_BUTTON = pygame.transform.scale(
    pygame.image.load("sprites/question.png"),
    (100,100)
)
PLAY_PLAYER = pygame.transform.scale(
    pygame.image.load("sprites/play_player.png"),
    (426, 90)
)
PLAY_BOT = pygame.transform.scale(
    pygame.image.load("sprites/play_bot.png"),
    (426, 90)
)

vars = {
    "WIDTH" : WIDTH,
    "HEIGHT" : HEIGHT,
    "BLACK" : BLACK,
    "WHITE" : WHITE,
    "P_WIDTH": P_WIDTH,
    "P_HEIGHT" : P_HEIGHT,
    "BLUE" : BLUE,
    "LIVES": LIVES,
    "PAUSE_BUTTON" : PAUSE_BUTTON,
    "PLAY_BUTTON" : PLAY_BUTTON,
    "HELP_SCREEN" : HELP_SCREEN,
}   

class StartScreen:
    def __init__(self):
        self.isDone = False
        self.choice = 0 # 1 = player v player, 2 = player v bot
        self.font = pygame.sysfont.Font(None, 200)
        self.small_font = pygame.sysfont.Font(None, 100)
        self.w = WIDTH
        self.h = HEIGHT
        self.WIN = pygame.display.set_mode((self.w, self.h))
        self.button_width = self.w//3
        self.button_height = self.h//8
        self.TITLE = self.font.render("PONG", 1, WHITE)
        self.play_player = pygame.Rect(self.w//2 - self.button_width//2, self.h//2 - self.button_height//2, self.button_width, self.button_height)
        self.play_player = Button(self.w//2 - self.button_width//2, self.h//2 - self.button_height//2, self.button_width, self.button_height, PLAY_PLAYER)
        self.play_bot = Button(self.w//2 - self.button_width//2, self.play_player.rect.bottomright[1] + self.button_height//2, self.button_width, self.button_height, PLAY_BOT)
        self.how_to_play_button = Button(self.w - 110, 10, 100, 100, HOW_TO_PLAY_BUTTON)
        self.is_showing_help_screen = False

    def draw(self, do_not_draw_button = None):
        if self.is_showing_help_screen:
            self.WIN.blit(HELP_SCREEN, (
                self.w//2 - 250,
                self.h//2 - 250
            ))
        else:
            self.WIN.fill(BLACK)
            self.draw_buttons(do_not_draw_button)
            self.draw_title()
        pygame.display.update()


    def draw_buttons(self, do_not_draw_button = None):
        if do_not_draw_button != self.how_to_play_button:
            self.how_to_play_button.draw(self.WIN)
        if do_not_draw_button != self.play_player:
            self.play_player.draw(self.WIN)
        if do_not_draw_button != self.play_bot:
            self.play_bot.draw(self.WIN)

    def draw_title(self):
        self.WIN.blit(self.TITLE,
            (self.w//2 - self.button_width//2, self.play_player.rect.bottomright[1] - self.button_height - self.TITLE.get_height())          
        )

    def self_handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.how_to_play_button.rect.collidepoint(event.pos):
                self.is_showing_help_screen = not self.is_showing_help_screen
                self.how_to_play_button.animate(self.WIN)
            elif self.play_player.rect.collidepoint(event.pos):
                self.choice = 1
                self.draw(self.play_player)
                self.play_player.animate(self.WIN)
                self.isDone = True
            elif self.play_bot.rect.collidepoint(event.pos):
                self.draw(self.play_bot)
                self.play_bot.animate(self.WIN)
                self.choice = 2
                self.isDone = True

    def main_loop(self):
        while not self.isDone:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.isDone = True
                    break
                self.self_handle_event(event)
                self.draw()

class Button:
    def __init__(self, x, y, width, height, image):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = image
        self.rect = pygame.Rect(x,y,width,height)
        self.scale_factor = 0.9
    def draw(self, win):
        win.blit(self.image, self.rect)

    def animate(self, win):
        offset_x = (self.width - (self.width * self.scale_factor))/2
        offset_y = (self.height - (self.height * self.scale_factor))/2
        win.blit(
            pygame.transform.scale(self.image, (self.width * self.scale_factor, self.height * self.scale_factor)),
            pygame.Rect(self.x + offset_x, self.y + offset_y, self.width * self.scale_factor, self.height * self.scale_factor)
        )
        pygame.display.update()
        pygame.time.delay(250)
        self.draw(win)
        pygame.display.update()
        pygame.time.delay(250)



if __name__ == "__main__":
    g = StartScreen()
    g.main_loop()
