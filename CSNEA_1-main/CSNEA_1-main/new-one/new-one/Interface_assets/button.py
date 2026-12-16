# button class 
import pygame 
from usefulls.global_constants import FONT_GRADE_1

class Button:
    def __init__(self, x, y, width, height, colour, text, text_colour,action):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text                     
        self.text_colour = text_colour
        self.colour = colour
        self.action = action       
        self.text_surface = FONT_GRADE_1.render(text, True, text_colour)

    # visual
    def draw(self, screen):
        pygame.draw.rect(screen, self.colour, self.rect)
        text_rect = self.text_surface.get_rect(center=self.rect.center)
        screen.blit(self.text_surface, text_rect)   

    # mouse input detection 
    def is_clicked(self,event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True                 # T/F if clicked or not
        return False
                    