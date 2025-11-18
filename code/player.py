import pygame
from settings import*
from groups import*


class Player(pygame.sprite.Sprite):
    def __init__ (self, groups, player_image, laser_image, laser_sound, player_frames):
        super().__init__(groups)
        self.image = player_image
        self.rect = self.image.get_frect(center = (w/2, h/2))
        self.laser_image = laser_image
        self.laser_sound = laser_sound
        self.player_frames = player_frames
        self.direction = pygame.Vector2(1,1)
        self.speed = 500
        self.frame_index = 0
        self.hp = 3
        self.alpha = 255
        self.star_count = 0
        
        self.invincible = False
        self.blit_index = 0
    
        #shooting
        self.can_shoot = True
        self.cooldown_duration = 500
        self.laser_shoot_time = 0

        #mask
        self.mask = pygame.mask.from_surface(self.image)
 

    def update(self, dt):

        #movement
        keys = pygame.key.get_pressed()
        recent_keys = pygame.key.get_just_pressed()
    
        self.direction.y = (int(keys[pygame.K_s]) - int(keys[pygame.K_w])) 
        self.direction.x = (int(keys[pygame.K_d]) - int(keys[pygame.K_a])) 
        self.direction = self.direction.normalize() if self.direction else self.direction
        self.rect.center += self.direction * self.speed * dt

        #limitting player's movement
        if self.rect.bottom >= h:
            self.rect.bottom = h
        if self.rect.top <= 0:
            self.rect.top = 0    
        if self.rect.right >= w:
            self.rect.right = w
        if self.rect.left <= 0:
            self.rect.left = 0
        
        #animation
        self.frame_index += 4 * dt
        self.blit_index += 125 *  dt
        self.image =  self.player_frames[int(self.frame_index) % len(self.player_frames)]
        if self.invincible:
            self.image.set_alpha(255 - (self.blit_index % 100))
        else:
            self.image.set_alpha(255)
        

        #firing
        recent_keys = pygame.key.get_just_pressed()
        if recent_keys[pygame.K_SPACE] and self.can_shoot:
             Laser(self.laser_image, self.rect.midtop, (all_sprites, laser_sprites))
             self.laser_sound.play(loops = 0)
             self.can_shoot = False
             self.laser_shoot_time = pygame.time.get_ticks()
        self.cooldown_timer()



        
    def cooldown_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.laser_shoot_time >= self.cooldown_duration:
               self.can_shoot = True
    
  



class Laser(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(midbottom = pos)
        self.laser_speed = 700
       

    def update(self, dt):
        self.rect.centery -= self.laser_speed  * dt
        if self.rect.bottom < 0:
            self.kill()