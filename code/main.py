import pygame
from random import randint
from settings import*
from endscreen import*
from player import*
from groups import*
from collectables import*
from meteors import*
from heart import*
from monster import*


def collisions():
    global collide_time, invincible_time, running

    #meteor_collisions
    collision_sprites = pygame.sprite.spritecollide(player, meteor_sprites, not player.invincible, pygame.sprite.collide_mask)
    if collision_sprites and not player.invincible:
        got_damage()
        eye_frames()

    #monster_collisions
    collision_sprites1 = pygame.sprite.spritecollide(player, monster_sprites, False, pygame.sprite.collide_mask)
    for monster in collision_sprites1:
        if monster not in collided_monsters and not player.invincible:
            got_damage()
            eye_frames()
            collided_monsters.add(monster)
    #laser und meteors
    for laser in laser_sprites:
        colided_sprites = pygame.sprite.spritecollide(laser, meteor_sprites, True, pygame.sprite.collide_mask)
        
        if colided_sprites:
            laser.kill()
            Explosion(explosion_frames, laser.rect.midtop, all_sprites)
     
            meteor_sound.play()
    #collecting stars
    collision_sprites_star = pygame.sprite.spritecollide(player, star_sprites, True, pygame.sprite.collide_mask)
    if collision_sprites_star:
        player.star_count += 1
        


    curr_time = pygame.time.get_ticks()
    if curr_time - collide_time >= invincible_time:
        player.invincible = False


def eye_frames():
    global collide_time
    collide_time = pygame.time.get_ticks()
    player.invincible = True

    
def got_damage():
    global running
    player.hp -= 1
    player_sound.play()
    if player.hp == 0:
        running = False


def display_score(current_time):
    t = pygame.time.get_ticks()
    t-=current_time
    score = str(int(t/1000))
    text_surf = font.render(score, True, 'blue')
    text_rect = text_surf.get_frect(midbottom = (w/2, h - 50)) 
    display_surface.blit(text_surf, text_rect)


def display_hp():
        text_surf = font.render(str(player.hp), True, (255, 0, 0))
        text_rect = text_surf.get_frect(midtop = heart.rect.midbottom)
        display_surface.blit(text_surf, text_rect)


def display_star_count():
        text_surf = font.render(str(player.star_count), True, (242, 238, 2))
        text_rect = text_surf.get_frect(midtop = heart.rect.midbottom)
        text_rect.y += 50
        display_surface.blit(text_surf, text_rect)


def clean():
    for meteor in meteor_sprites:
        meteor.kill()
    for laser in laser_sprites:
        laser.kill()
    for monster in monster_sprites:
        monster.kill()
    collided_monsters.clear()
    for star in star_sprites:
        star.kill()
    
#setup
pygame.init()
display_surface = pygame.display.set_mode((w, h))
pygame.display.set_caption('Space fight')
running = True
clock = pygame.time.Clock()
start_time = 0
invincible_time = 1200
collide_time = 0
meteor_reset_time = 0

#import
player_frames = [pygame.image.load(join('images', 'player_animation', f'player{i}.png')).convert_alpha() for i in range(1, 4)]
laser_surf = pygame.image.load('images/laser.png').convert_alpha()
star_surf = pygame.image.load('images/star.png').convert_alpha()
meteor_surf = pygame.image.load('images/meteor.png').convert_alpha()
heart_surf = pygame.image.load('images/heart.png')
monster_frames = [pygame.image.load(join('images', 'monster_animation', f'monster{i}.png')).convert_alpha() for i in range(1, 4)]
font = pygame.font.Font('fonts/pixel_font.ttf', 30)
sky =  pygame.image.load('images/sky.jpeg').convert_alpha()
explosion_frames = [pygame.image.load(join('images', 'explosions', f'explosion{i}.png')).convert_alpha() for i in range(1, 4)]
collided_monsters = set()

#music
main_music = pygame.mixer.Sound(join('audio', 'music', 'main_music.mp3'))
main_music.play(loops = -1)

#sound effects
laser_sound = pygame.mixer.Sound(join('audio', 'sound_effects', 'laser_sound.mp3'))
laser_sound.set_volume(0.25)
meteor_sound = pygame.mixer.Sound(join('audio', 'sound_effects', 'meteor_sound.mp3'))
meteor_sound.set_volume(0.5)
player_sound = pygame.mixer.Sound(join('audio', 'sound_effects', 'player_hurt.mp3'))

#sprites
for i in range(5):
    Star((all_sprites, star_sprites), star_surf)
player = Player(all_sprites, player_frames[0], laser_surf, laser_sound, player_frames)
heart = Heart(all_sprites, heart_surf)

#custom events
meteor_event = pygame.event.custom_type()
pygame.time.set_timer(meteor_event, 500)

monster_event = pygame.event.custom_type()
pygame.time.set_timer(monster_event, 1000)

while True:
    dt = clock.tick() / 1000
   
    #event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            pygame.quit()
            exit()
        if event.type == meteor_event and running == True:
            Meteor((all_sprites, meteor_sprites), meteor_surf, meteor_surf, meteor_reset_time)
        if event.type == monster_event and running == True and randint(1, 5) == 1:
            Monster((all_sprites, monster_sprites), monster_frames[0], monster_frames, meteor_reset_time)

        #restarting
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and running == False:
            running = True
            main_music.play(loops = -1)
            player.hp = 3
            player.star_count = 0
            start_time = pygame.time.get_ticks()
            player.rect.center = (w/2, h/2)
            meteor_reset_time = pygame.time.get_ticks()
            for i in range(5):
                Star((all_sprites, star_sprites), star_surf)
    
    #main game
    if running == True:

        #stars
        if not star_sprites:
            for i in range(5):
                Star((all_sprites, star_sprites), star_surf)
        if player.star_count >= 20:
            player.star_count -= 20
            player.hp += 1

        #update
        all_sprites.update(dt)
        collisions()
    
        #draw
        display_surface.blit(sky, (0,0))
        all_sprites.draw(display_surface)
        display_score(start_time)
        display_hp()
        display_star_count()
        
    #begining/ending
    else:
        clean()
        Endscreen(display_surface, main_music, sky, player_frames[2], star_surf)
    pygame.display.update()

pygame.quit()