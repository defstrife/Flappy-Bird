import pygame
import random
import bird as Bird
import sys
import os

PIPE_GAP = 200
PIPE_SPEED = 10

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."),relative_path)

class Pipe(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(resource_path("pipe.png"))
        self.image = pygame.transform.scale(self.image, (50, 600))
        self.height = random.randint(100,400)
        self.width = 15
        self.x = 1000
        self.top_pipe = pygame.Rect(self.x, 0, 50, self.height)
        self.bottom_pipe = pygame.Rect(self.x, self.height + 2 * PIPE_GAP, 50, 700 - PIPE_GAP - self.height)
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED
        self.top_pipe.x = self.x
        self.bottom_pipe.x = self.x

    def draw(self, screen):
        tp = pygame.transform.flip(self.image, False, True)
        screen.blit(tp, (self.x, 0), (0, 0, 50, self.height))
        screen.blit(self.image, (self.x, self.height + PIPE_GAP), (0, 0, 50, 800 - self.height - PIPE_GAP))

    def collide(self, bird):
        bird_mask = bird.get_mask()
        return bird_mask.colliderect(self.top_pipe) or bird_mask.colliderect(self.bottom_pipe)