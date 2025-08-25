import pygame
import math
import os
import sys

BIRD_JUMP = -10
GRAVITY = 0.5

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."),relative_path)

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(resource_path("bird.png"))
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.x = 100
        self.y = 400
        self.rect = self.image.get_rect(center=(self.x,self.y))
        self.velocity = 0
        self.radius = 25
        self.angle = 0
        self.rotation_speed = 10

    def jump(self):
        self.velocity = BIRD_JUMP
        # self.angle = - math.degrees(math.atan2(self.velocity, 10))
    
    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity
        self.angle = - math.degrees(math.atan2(self.velocity, 10))

    # def draw(self, screen):
    #     screen.blit(self.image, self.rect)
    #     pygame.draw.circle(screen, (255, 255, 0), (self.x, int(self.y)), self.radius)

    def get_mask(self):
        return pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2)
    
    def get_rotated_image(self):
        return pygame.transform.rotate(self.image, self.angle)