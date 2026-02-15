import pygame as pg

class Bird(pg.sprite.Sprite):
    def __init__(self, scale_factor):
        super(Bird, self).__init__()
        self.img_list=[pg.transform.scale_by(pg.image.load("images/wos.png").convert_alpha(), 0.14), pg.transform.scale_by(pg.image.load("images/WingDownTemp.png").convert_alpha(), scale_factor)]
        self.drowned = pg.transform.scale_by(pg.image.load("images/drowneds.png").convert_alpha(), scale_factor)
        self.image_index = 0
        self.image = self.img_list[self.image_index]
        self.rect = self.image.get_rect(center = (100, 100))
        self.y_velocity = 0
        self.gravity = 1200
        self.flap_speed = 350
        self.anim_counter = 0
        self.update_on = False

    def update(self, dt):
        if self.update_on:
            self.playAnimation()
            self.applyGravity(dt)

            if self.rect.y<=0 and self.flap_speed==350:
                self.rect.y=0
                self.flap_speed = 0
                self.y_velocity = 0
            elif self.rect.y>0 and self.flap_speed == 0:
                self.flap_speed = 350

    def applyGravity(self, dt):
        self.y_velocity += self.gravity * dt
        self.rect.y += self.y_velocity * dt
    
    def flap(self, dt):
        self.y_velocity = -self.flap_speed
    
    def playAnimation(self):
        if self.anim_counter == 12:
            self.image = self.img_list[self.image_index]
            if self.image_index == 0: 
                self.image_index =1
            else: 
                self.image_index =0
            self.anim_counter = 0
        self.anim_counter +=1
    def resetPosition(self):
        self.rect.center = (100, 100)
        self.y_velocity = 0
        self.anim_counter = 0
