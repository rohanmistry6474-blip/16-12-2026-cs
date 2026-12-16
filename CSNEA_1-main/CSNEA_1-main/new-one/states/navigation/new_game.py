# imports from my other files

import pygame
from State_handles.State_base import state_template 
from Interface_assets.button import Button
from usefulls.global_constants import FONT_GRADE_3, WIDTH, HEIGHT, FONT_GRADE_1
from usefulls.assets import Tribe_game_assets


# main class sorting the tribe selection
class Tribe_Selection(state_template):
  def __init__(self, manager):
    super().__init__(manager)
    
    # text stuff
    self.title_surface = FONT_GRADE_3.render("Tribe Game", True, ("white"))

    
    # info box
    self.info_rect = pygame.Rect(500,205,300,300)
    self.info_lines = "Select your Tribe!"
    self.text_surface = FONT_GRADE_1.render(self.info_lines, True, ("violet red"))
    
    # island areas (at start)
    self.himba_area = pygame.Rect(0,0,0,0)
    self.tuareg_area = pygame.Rect(0,0,0,0)
    
    # buttons individual here
    self.back_button = Button(50, 620, 200, 50, ("red"), "Back", ("white"), action = "menu")
    self.confirm_button = Button(545, 620, 200, 50, ("grey"), "Confirm?", ("white"), action = "bot difficulty")

    self.buttons = [self.back_button, self.confirm_button]    
    
    # state / game feature managment
    self.selected_tribe = None
    self.sub_state = "playing"
       
            
  def handle_event(self,event):
      if self.sub_state == "playing":
          if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
              
              # himba selection
              if self.himba_area.collidepoint(event.pos):               
                  self.selected_tribe = "Himba"
                  self.info_lines = "Himba: Attacker Unit"
                  self.confirm_button.colour = "green"
                  
              # Tuareg selection      
              elif self.tuareg_area.collidepoint(event.pos):
                  self.selected_tribe = "Tuareg"
                  self.info_lines = "TUAREG: Harvest node"
                  self.confirm_button.colour = "green"
       
          # Back button logic
          if self.back_button.is_clicked(event):
              self.manager.switch_to("menu")
              self.selected_tribe = None
              self.info_lines = "Select your Tribe!!!!"
              
          # confirm button logic    
          elif self.confirm_button.is_clicked(event) and self.selected_tribe:
              self.manager.switch_to("bot difficulty")
          
         
         
    
  # text updates (info box)
  def update(self):
    self.text_surface = FONT_GRADE_1.render(self.info_lines, True, ("violet red"))


  def draw(self,screen):
      
      # get images
      new_game_stuff = Tribe_game_assets.get("new_game",{})
      
      himba_island = new_game_stuff.get("Himba_island")
      tuareg_island = new_game_stuff.get("Tuareg_island")
      
      # draws text stuff first
      if self.sub_state == "playing":
          screen.fill("black")
          screen.blit(self.title_surface, (535,50))
          pygame.draw.rect(screen, ("SeaGreen2"), self.info_rect)
          screen.blit(self.text_surface, self.text_surface.get_rect(center=self.info_rect.center))
          

          #  call for buttons 
          for buttons in self.buttons:
              buttons.draw(screen)
        
        
          # Himba display
          if himba_island:
            self.himba_area = pygame.Rect(-160, 110, himba_island.get_width(), himba_island.get_height())
            screen.blit(himba_island, (-160,110))
            if self.selected_tribe == "Himba":
                himba_mask = pygame.mask.from_surface(himba_island, threshold = 1)
                red_tint = himba_mask.to_surface( setcolor = ("red"), unsetcolor = (0,0,0,0),).convert_alpha()
                himba_area = himba_island.get_rect(center=(-160,110))
                screen.blit(red_tint, (-160, 110))
                  
              
          # Tuareg display  
          if tuareg_island:
              self.tuareg_area = pygame.Rect(600, 100, tuareg_island.get_width(), tuareg_island.get_height())
              screen.blit(tuareg_island, (600,100))
              if self.selected_tribe == "Tuareg":
                  tuareg_mask = pygame.mask.from_surface(tuareg_island, threshold = 1)
                  blue_tint = tuareg_mask.to_surface( setcolor = ("blue"), unsetcolor = (0,0,0,0),).convert_alpha()
                  tuareg_area = tuareg_island.get_rect(center=(600,100))
                  screen.blit(blue_tint, (600,100))
 



      

