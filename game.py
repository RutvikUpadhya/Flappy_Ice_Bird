import pygame as pg
import sys
import time

from bird import Bird
from pipe import Pipe
pg.init()

class Game:
    def __init__(self):
        self.width = 600
        self.height = 768
        self.scale_factor = 0.60
        self.win = pg.display.set_mode((self.width, self.height))
        self.clock = pg.time.Clock()
        self.move_speed = 200
        self.start_monitoring = False
        self.score = 0
        self.font = pg.font.Font("oth/font.ttf", 24)
        self.score_text = self.font.render("Score: 0", True, (255, 0, 0))
        self.score_text_rect = self.score_text.get_rect(center=(100, 30))

        self.restart_text = self.font.render("Restart: 0", True, (255, 0, 0))
        self.restart_text_rect = self.restart_text.get_rect(center=(300, 700))
        self.bird = Bird(0.15)
        self.is_enter_pressed = False
        self.is_game_started = True
        self.pipes = []
        self.pipe_generate_counter = 126
        self.bgSetUpAndWater()



        self.gameLoop()
    
    def gameLoop(self):
        last_time = time.time()

        while True:
            new_time = time.time()
            dt = new_time-last_time
            last_time = new_time
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                if event.type == pg.KEYDOWN and self.is_game_started:
                    if event.key==pg.K_RETURN:
                        self.is_enter_pressed = True
                        self.bird.update_on = True
                    if event.key == pg.K_SPACE and self.is_enter_pressed:
                        self.bird.flap(dt)
                if event.type==pg.MOUSEBUTTONUP:
                    if self.restart_text_rect.collidepoint(pg.mouse.get_pos()):
                        self.restartGame()

            self.updateEverything(dt)
            self.checkCollisions()
            self.checkScore()
            self.displayEverything()
            pg.display.update()
            self.clock.tick(75)

    def restartGame(self):
        self.score = 0
        self.score_text = self.font.render("Score: 0", True, (255, 0, 0))
        self.is_enter_pressed = False
        self.is_game_started = True
        self.bird.resetPosition()
        self.pipes.clear()
        self.pipe_generate_counter = 126
        self.bird.update_on = False

    def checkScore(self):
        for pipe in self.pipes:
            if not pipe.passed and self.bird.rect.left > pipe.rect_up.right:
                pipe.passed = True
                self.score += 1
                self.score_text = self.font.render(
                    f"Score: {self.score}", True, (255, 0, 0)
                )


    def checkCollisions(self):
        
        if len(self.pipes):
            if (self.bird.rect.bottom>598):
                self.bird.update_on = False
                self.is_enter_pressed = False
                self.is_game_started = False
                self.bird.image = self.bird.drowned
            if(self.bird.rect.colliderect(self.pipes[0].rect_down) or self.bird.rect.colliderect(self.pipes[0].rect_up)):
                self.is_enter_pressed = False
                self.is_game_started = False
                

    def bgSetUpAndWater(self):
        self.bg_img = pg.transform.scale_by(pg.image.load("images/bg.png").convert(), self.scale_factor)
        self.water1_img = pg.transform.scale_by(pg.image.load("images/water5.png").convert(), self.scale_factor)
        self.water2_img = pg.transform.scale_by(pg.image.load("images/water5.png").convert(), self.scale_factor)
        
        self.water1_rect = self.water1_img.get_rect()
        self.water2_rect = self.water2_img.get_rect()
        
        self.water1_rect.x = 0
        self.water2_rect.x = self.water1_rect.right
        self.water1_rect.y = 568
        self.water2_rect.y = 568

    def displayEverything(self):
        self.win.blit(self.bg_img, (0, -106.5))
        for pipe in self.pipes:
            pipe.displayPipe(self.win)
        self.win.blit(self.water1_img, self.water1_rect)
        self.win.blit(self.water2_img, self.water2_rect)
        self.win.blit(self.bird.image, self.bird.rect)
        self.win.blit(self.score_text, self.score_text_rect)
        if not self.is_game_started:
            self.win.blit(self.restart_text, self.restart_text_rect)
        
    def updateEverything(self, dt):
        # flowing water
        if self.is_enter_pressed:
            self.water1_rect.x -= int(self.move_speed*dt)
            self.water2_rect.x -= int(self.move_speed*dt)

            if self.water1_rect.right<0:
                self.water1_rect.x = self.water2_rect.right
            if self.water2_rect.right<0:
                self.water2_rect.x = self.water1_rect.right
            
            # Generationn of the pipes
            if self.pipe_generate_counter>125:
                self.pipes.append(Pipe(0.3, self.move_speed))
                self.pipe_generate_counter = 0

            self.pipe_generate_counter +=1

            # Moving the pipes 
            for pipe in self.pipes:
                pipe.update(dt)

            if len(self.pipes)!=0:
                if self.pipes[0].rect_up.right<0:
                    self.pipes.pop(0)

            #Moving the birds
            
            
        self.bird.update(dt)
        
game = Game()
