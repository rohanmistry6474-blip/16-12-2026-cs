# imports stuff
import pygame
from usefulls.global_constants import WIDTH, HEIGHT, CAPTION
from State_handles.state_manager import State_Manager
from states.navigation.loading_screen import Loading_screen
from states.navigation.main_menu_state import Main_Menu
from states.navigation.new_game import Tribe_Selection
from states.navigation.bot_level import Bot_Level
from map_generation.board import Board

pygame.init()

# gets the desktop width / height as window reference
desktop_size = pygame.display.get_desktop_sizes()
desk_width, desk_height = desktop_size[0] if desktop_size else (WIDTH,HEIGHT)

# 80% to avoid task bar cover up
window_width = int(desk_width * 0.8)                                             # 80% to avoid task bar cover up
window_height = int(desk_height * 0.8)

# make screen and can resize it
screen = pygame.display.set_mode((window_width, window_height),pygame.RESIZABLE) # to adjust size 
pygame.display.set_caption(CAPTION)

# virtual window making
GAME_WIDTH, GAME_HEIGHT = 1280,720
game_display = pygame.Surface((GAME_WIDTH, GAME_HEIGHT))                        
clock = pygame.time.Clock() 

# manages the different states
state_manager = State_Manager()
state_manager.add_screen("loading", Loading_screen(state_manager))
state_manager.add_screen("menu", Main_Menu(state_manager))
state_manager.add_screen("playing", Tribe_Selection(state_manager))
state_manager.add_screen("bot difficulty", Bot_Level(state_manager))
state_manager.add_screen("map generation", Board(state_manager))
state_manager.switch_to("loading")

# game loop starters - loop and mouse
running = True
MOUSE_EVENTS = (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP, pygame.MOUSEMOTION)

while running: 
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            running = False
            
        # virtual surface logic to actual window -- mouse inputs
        elif event.type in MOUSE_EVENTS:                                        
            if hasattr(event, 'pos'):
                win_w, win_h = screen.get_size()
                scale_w = win_w / GAME_WIDTH
                scale_h = win_h / GAME_HEIGHT
                
                # limiting scale factor (otherwise min)
                if scale_w < scale_h:
                     scale = scale_w
                else:
                     scale = scale_h
                
                # maps mouse position virtual / window
                new_w = int(GAME_WIDTH * scale)
                new_h = int(GAME_HEIGHT * scale)
                x_offset = (win_w - new_w) // 2         
                y_offset = (win_h - new_h) // 2
                real_x, real_y = event.pos
                virt_x = int((real_x - x_offset) / scale)   
                virt_y = int((real_y - y_offset) / scale)
                event.pos = (virt_x,virt_y)  

        state_manager.handle_event(event)
        
    state_manager.update()
    
    # state management in game loop
    game_display.fill("black")
    state_manager.draw(game_display)
    
    # scaling virtual to window
    win_w, win_h = screen.get_size()        
    scale_w = win_w / GAME_WIDTH            
    scale_h = win_h / GAME_HEIGHT
    
    # limiting scale factor (otherwise min)
    if scale_w < scale_h:
        scale = scale_w
    else:
        scale = scale_h
        
    # object positioning on virtual to window relation   
    new_w = int(GAME_WIDTH * scale)
    new_h = int(GAME_HEIGHT * scale)
    x_offset = (win_w - new_w) // 2    
    y_offset = (win_h - new_h) // 2
    screen.fill("black")
    scaled_surface = pygame.transform.smoothscale(game_display, (new_w,new_h))
    screen.blit(scaled_surface, (x_offset, y_offset))                   
    
    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()

