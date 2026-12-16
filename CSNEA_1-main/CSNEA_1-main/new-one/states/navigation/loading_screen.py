# imports
import pygame 
from State_handles.State_base import state_template
from usefulls.global_constants import WIDTH, HEIGHT, FONT_GRADE_3
from usefulls.assets import load_game_assets

# Loading screen before visual switches
class Loading_screen(state_template):
    def __init__(self, manager):
        super().__init__(manager)              # init attributes using base class state_template
        self.message = "Loading Tribe Game..."
        self.target_state = "menu"
        self.timer = 1
        self.load_duration = 70 
        self.completed_loading = False 

    def handle_events(self,event):
        pass                                  # can't take inputs it's loading still

    def update(self):                         # this is the process switching to next screen
        if self.completed_loading == False:   # it still preloads by using a timer and 
            load_game_assets()                # the load_game_assets from usefulls file
            self.completed_loading = True
        if self.timer < self.load_duration:
            self.timer += 1
        else:
            self.manager.switch_to(self.target_state)
    
    def draw(self,screen):                   # visualies the change
        screen.fill("white")
        surface = FONT_GRADE_3.render(self.message,True,"purple")
        screen.blit(surface, ((WIDTH - surface.get_width()) // 2, HEIGHT // 2 - 30))
        pygame.display.flip()
        
 