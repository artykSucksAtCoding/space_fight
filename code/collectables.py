import pygame
from settings import*
from random import randint


class Star(pygame.sprite.Sprite):
    def __init__(self, groups, surf):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(center = (randint(100, w-100), randint(50, h-50)))