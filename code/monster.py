import pygame 
from random import randint, uniform
from settings import*

class Monster(pygame.sprite.Sprite):
    def __init__(self, groups, surf, frames, monster_reset_time):
        super().__init__(groups)
        self.image = surf
        self.image = pygame.transform.scale2x(self.image)
        self.rect = self.image.get_frect(center = (randint(100, 1170), randint(-300, -200)))
        self.frames = frames
        self.monster_reset_time = monster_reset_time
        self.speed = randint(300, 400)
        self.get_out_speed = randint(200, 300)
        self.monster_time = pygame.time.get_ticks()
        self.monster_cooldown = 1000
        self.direction = pygame.Vector2(0, 1)
        self.mask = pygame.mask.from_surface(self.image)
        if (self.monster_time - self.monster_reset_time) / 200 < 500:
            self.speed += (self.monster_time - self.monster_reset_time) / 250
        else:
            self.speed += 500

    def update(self, dt):
        
        if self.rect.bottom <= 300:
            self.rect.center += self.get_out_speed * self.direction * dt
        else:
            self.image = self.frames[1]
            self.image = pygame.transform.scale2x(self.image)
            #movement
            self.cooldown_timer = pygame.time.get_ticks()
            if self.cooldown_timer -  self.monster_time >= self.monster_cooldown :
                self.rect.center += self.speed * self.direction * dt 

        if self.rect.top >= h + 50:   
            self.kill()

            