import pygame
from settings import*


class Endscreen:
    def __init__(self, display_surface, main_music, sky_surf, player_surf, star_surf):
        self.display_surface = display_surface
        self.main_music = main_music
        self.sky_surf = sky_surf
        self.player_surf = player_surf
        self.player_change()
        self.star_surf = star_surf
        self.star_rect = self.star_surf.get_frect(center = (w/4, h/2))
        self.font = pygame.font.Font('fonts/pixel_font.ttf', 60)
        self.text_surf = self.font.render('GAME OVER', True, 'white')
        self.text_rect = self.text_surf.get_frect(midbottom = (self.player_rect.midtop))
        self.text_surf1 = self.font.render('PRESS R TO RESTART', True, 'white')
        self.text_rect1 = self.text_surf1.get_frect(midbottom = (self.player_rect.midbottom))
        self.text_rect1.y+=50
        self.depict()


    def player_change(self):
         self.player_surf = pygame.transform.scale_by(self.player_surf, 1.5)
         self.player_surf = pygame.transform.grayscale(self.player_surf)
         self.player_rect = self.player_surf.get_frect(center =(w/2, h/2 + 50))


    def depict(self):

        self.display_surface.blit(self.sky_surf, (0,0))
        self.main_music.stop()
        self.display_surface.blit(self.player_surf, self.player_rect)
        self.display_surface.blit(self.star_surf, self.star_rect)
        self.display_surface.blit(self.text_surf, self.text_rect)
        self.display_surface.blit(self.text_surf1, self.text_rect1)

