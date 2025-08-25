import pygame

class Button(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color, text, text_color):
        pygame.sprite.Sprite.__init__(self)
        self.rect = pygame.Rect(x, y, height, width)
        self.text = text
        self.color = color
        self.text_color = text_color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=10)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2, border_radius=10)
        font = pygame.font.SysFont(None, 40)
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)