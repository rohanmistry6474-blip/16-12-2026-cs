import pygame
from State_handles.State_base import state_template
from Interface_assets.button import Button
from usefulls.global_constants import FONT_GRADE_1, FONT_GRADE_3
from usefulls.assets import Tribe_game_assets


# main menu and description screens
class Main_Menu(state_template):
    def __init__(self,manager):
      super().__init__(manager)
      self.title_surface = FONT_GRADE_3.render("Tribe Game", True, ("white"))
        # makes the buttons as objects 
      self.new_game = Button(50, 180, 200, 50, ("red"), "New Game", ("white"), action = "playing")
      self.load_game = Button(50, 240, 200, 50, ("red"), "Load Game", ("white"), action = "resume")
      self.view_data = Button(50, 300, 200, 50, ("red"), "View Data", ("white"), action = "past data")
      self.description = Button(50, 360, 200, 50, ("red"), "Description", ("white"), action = "description")
      self.back_button = Button(50, 620, 200, 50, ("red"), "Back", ("white"), action = "menu") 
      
      self.buttons = [self.new_game, self.load_game, self.view_data, self.description]
      
      game_description =  [
            "Welcome...to Tribe Game!", 
            "This is a 4X strategy game meaning:", 
            "                                   ",
            "EXPLORE - spawn units to traverse the 16 x 16 map!", 
            "EXPAND  - conquer villages to expand your tribe!", 
            "EXPLOIT - use resources to increase your star income! ", 
            "EXTERMINATE - fight the bot by placing units down!", 
            "                                                  ",
            "Your objective is to either capture the capital city or all the cities", 
            "to win the game. Earn stars through owning more cities and make",  
            "sure to invest in units. The technology tree helps you unlock differ-", 
            "rent methods benfitting each aspect of the 4X experience. Enjoy >:)"
      ]
      self.description_title_surface = FONT_GRADE_1.render("Game description", True, "white")
      self.description_surface = [
          FONT_GRADE_1.render(line, True, "white") for line in game_description
      ]

      self.sub_state = "menu"
    
    def handle_event(self, event):
      if self.sub_state == "menu":
        for button in self.buttons:
          if button.is_clicked(event):
            if button.action == "description":
              self.sub_state = "description"
            else:
              self.manager.switch_to(button.action)
            break
      elif self.sub_state == "description":
        if self.back_button.is_clicked(event):
          self.sub_state = "menu"
  
    def update(self):
      pass
        
    def draw(self, screen):
      self.map_image = Tribe_game_assets.get("map")
      self.main_menu_bar_image = Tribe_game_assets.get("colour_bar")
      self.desc_map_image = Tribe_game_assets.get("desc_map")
      
      if self.sub_state == "menu":
        screen.fill("black")
        screen.blit(self.title_surface, (50, 100))
        for buttons in self.buttons:
            buttons.draw(screen)
        screen.blit(self.map_image, (500, 20))
        screen.blit(self.main_menu_bar_image, (200, 0))
    
      elif self.sub_state == "description":
        screen.fill("black")
        screen.blit(self.description_title_surface, (50,50))              
        y_vertical = 100                                    # loops for all lines to be displayed
        for surface in self.description_surface:
            screen.blit(surface, (50, y_vertical))
            y_vertical += 30
        self.back_button.draw(screen)
        screen.blit(self.desc_map_image, (720, -30))
                                                            # temporary before next sprint 
  
    
    
      
              
    

