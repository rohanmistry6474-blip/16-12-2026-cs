# import stuff
import pygame
from State_handles.State_base import state_template 
from Interface_assets.button import Button
from usefulls.global_constants import FONT_GRADE_3, WIDTH, HEIGHT, FONT_GRADE_1
from usefulls.assets import Tribe_game_assets

# bot level class
class Bot_Level(state_template):
    def __init__(self, manager):
        super().__init__(manager)
        
        self.title_surface = FONT_GRADE_3.render("Tribe Game", True, ("white"))
        
        # buttons to this class
        self.back_button = Button(50, 620, 200, 50, ("red"), "Back", ("white"), action = "menu")
        self.confirm_button = Button(548, 620, 200, 50, ("grey"), "Confirm?", ("white"), action = "bot difficulty")
        self.buttons = [self.back_button, self.confirm_button]
        
        # image areas
        self.easy_area = pygame.Rect(0,0,0,0)
        self.medium_area = pygame.Rect(0,0,0,0) 
        self.hard_area = pygame.Rect(0,0,0,0)
        
        # position of assets (top left)
        self.easy_pos = -140, 150
        self.medium_pos = 306,180
        self.hard_pos = 750,150
        
        # info box
        self.info_rect = pygame.Rect(500,100,300,150)
        self.info_lines = "Select Difficulty!"
        self.text_surface = FONT_GRADE_1.render(self.info_lines, True, ("violet red"))
        
        # state management 
        self.selected_level = None
        self.sub_state = "bot difficulty"
        
    def handle_event(self, event):
        if self.sub_state == "bot difficulty":
          if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
              
              # easy level picking
              if self.easy_area.collidepoint(event.pos):
                  self.selected_level = "Easy"
                  self.info_lines = "Easy Difficulty"
                  self.confirm_button.colour = "green"
                  
              # medium level picking    
              elif self.medium_area.collidepoint(event.pos):
                  self.selected_level = "Medium"
                  self.info_lines = "Medium Difficulty"
                  self.confirm_button.colour = "green"
              
              # hard level picking   
              elif self.hard_area.collidepoint(event.pos):
                  self.selected_level = "Hard"
                  self.info_lines = "Hard Difficulty"
                  self.confirm_button.colour = "green"
          
          # back button logic
          if self.back_button.is_clicked(event):
              self.manager.switch_to("playing")
              self.selected_level = None
              self.info_lines = "Select Difficulty!"
              self.confirm_button.colour = "grey"
              
          # confirm button logic    
          elif self.confirm_button.is_clicked(event) and self.selected_level:
              self.manager.switch_to("map generation")
    
    def update(self):
        self.text_surface = FONT_GRADE_1.render(self.info_lines, True, ("violet red"))
        
    def draw(self,screen):
        # assets: easy, hard and medium flag
        new_game_stuff = Tribe_game_assets.get("new_game",{})
        
        easy_level = new_game_stuff.get("easy_level")
        medium_level = new_game_stuff.get("medium_level")
        hard_level = new_game_stuff.get("hard_level")
        
        if self.sub_state == "bot difficulty":
            
            # info box
            screen.fill("black")
            screen.blit(self.title_surface, (535,50))
            pygame.draw.rect(screen, ("SeaGreen2"), self.info_rect)
            screen.blit(self.text_surface, self.text_surface.get_rect(center=self.info_rect.center))
             
            # buttons 
            for buttons in self.buttons:
                buttons.draw(screen)
            
            # easy image
            if easy_level:
                self.easy_area = pygame.Rect(*self.easy_pos, easy_level.get_width(), easy_level.get_height())
                screen.blit(easy_level, (self.easy_pos))
                if self.selected_level == "Easy":
                    easy_mask = pygame.mask.from_surface(easy_level, threshold = 1)
                    green_tint = easy_mask.to_surface( setcolor = ("green"), unsetcolor = (0,0,0,0),).convert_alpha()
                    easy_area = easy_level.get_rect( center=(self.easy_pos))
                    screen.blit(green_tint, (self.easy_pos))
                    
            # medium level 
            if medium_level:
                self.medium_area = pygame.Rect(*self.medium_pos, medium_level.get_width(), medium_level.get_height())
                screen.blit(medium_level, (self.medium_pos))
                if self.selected_level == "Medium":
                    medium_mask = pygame.mask.from_surface(medium_level, threshold = 1)
                    orange_tint = medium_mask.to_surface( setcolor = ("orange"), unsetcolor = (0,0,0,0),).convert_alpha()
                    medium_area = medium_level.get_rect( center = (self.medium_pos))
                    screen.blit(orange_tint, (self.medium_pos))
            
            # hard level     
            if hard_level:
                self.hard_area = pygame.Rect(*self.hard_pos, hard_level.get_width(), hard_level.get_height())
                screen.blit(hard_level, (self.hard_pos))
                if self.selected_level == "Hard":
                    hard_mask = pygame.mask.from_surface(hard_level, threshold = 1)
                    red_tint = hard_mask.to_surface( setcolor = ("red"), unsetcolor = (0,0,0,0),).convert_alpha()
                    hard_area = hard_level.get_rect( center = (self.hard_pos))
                    screen.blit(red_tint, (self.hard_pos))
           
            
        
        
 
        
    