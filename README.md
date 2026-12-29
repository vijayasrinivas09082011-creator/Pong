# Pong
This was built in pygame, you can play somebody else or a bot
![Game Screenshot](gameplay)

[web demo](https://vijayasrinivas09082011-creator.github.io/Pong/)
After the game is over you will need to reload the tab to play again


#Controls
- W/S to move player 1(left player)
- Up arrow/Down Arrow to move player 2(right player)
- Left Click for all buttons
- If you need to know how to play you can click the question mark on the start screen or pause the game while it is running

# Code changes
## If you want to swap which player is the bot, go to these lines in main.py
```python
self.p1.move(keys, up_key=pygame.K_w, down_key=pygame.K_s)
        if self.p2.isBot:
            self.p2.move(self.ball)
        else:
            self.p2.move(keys,up_key=pygame.K_UP, down_key=pygame.K_DOWN)
```
to 
```python
self.p2.move(keys,up_key=pygame.K_UP, down_key=pygame.K_DOWN)
        if self.p1.isBot:
            self.p1.move(self.ball)
        else:
            self.p1.move(keys, up_key=pygame.K_w, down_key=pygame.K_s)
```
This makes it so when you play a bot, the bot will be the one on the left
## If you want to make the bot harder
go to this line in bot.py `chance = random.random() > 0.7` and increase the decimal(don't make it 1)

# Disclaimer
Making the collision was hard so it might be buggy

# Development
1. Make sure python is installed from the [python](python.org)
2. Go to your terminal
3. Go into the folder you want to open the project in(ex: Desktop)
4. Run `git clone https://github.com/vijayasrinivas09082011-creator/Pong.git`
5. Go into the folder
6. Make sure project directory is
```text
Pong/
├── main.py
├── ball.py
├── bot.py
├── game_utils.py
├── main.py
├── paddle.py
├── sprites/
│   ├── how_to_play.png
│   ├── pause.png
│   ├── play.png
│   ├── play_bot.png
│   ├── play_player.png
│   ├── question.png
``` 
You don't need README.md, gameplay.png, or build
7. run `python main.py`
8. Have fun playing
### Or just play the web demo
