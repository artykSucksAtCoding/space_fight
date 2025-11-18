import pygame 
from random import randint, uniform


class Meteor(pygame.sprite.Sprite):
    def __init__(self, groups, surf, original_surf, meteor_reset_time):
        super().__init__(groups)
        self.image = surf
        self.original_surface = original_surf
        self.meteor_reset_time = meteor_reset_time
        self.speed = randint(400, 500) 
        self.rotation = 0
        self.rotation_speed = randint(20, 40)
        self.rect = self.image.get_frect(center = (randint(0, 1270), randint(-300, -200)))
        self.pos = self.rect.center
        self.meteor_cooldown = 3000
        self.meteor_time = pygame.time.get_ticks()
        self.direction = pygame.Vector2(uniform(-0.5, 0.5), 1)
        self.mask = pygame.mask.from_surface(self.image)
        if (self.meteor_time - self.meteor_reset_time) / 200 < 500:
            self.speed += (self.meteor_time - self.meteor_reset_time) // 250
        else:
            self.speed += 500


    def update(self, dt):

        #movement
        self.rect.center +=(self.speed) * self.direction * dt 
        self.pos = self.rect.center

        #rotation
        self.rotation += self.rotation_speed * dt
        self.image = pygame.transform.rotozoom(self.original_surface, self.rotation, 1)
        self.rect = self.image.get_frect(center = self.rect.center)

        #meteor_manager
        self.cooldown_timer = pygame.time.get_ticks()
        if self.cooldown_timer -  self.meteor_time >= self.meteor_cooldown :
            self.kill()


class Explosion(pygame.sprite.Sprite):
    def __init__(self, frames, pos, groups):
        super().__init__(groups)
        self.frames = frames
        self.frame_index = 0
        self.image = frames[self.frame_index]
        self.rect = self.image.get_frect(center = pos)
    
    def update(self, dt):
        self.frame_index += 20 * dt
        if self.frame_index  < len(self.frames):
            self.image = self.frames[int(self.frame_index) % len(self.frames)]
        else:
            self.kill()