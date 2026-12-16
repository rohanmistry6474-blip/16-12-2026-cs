import random
import pygame

from usefulls.assets import Tribe_game_assets
from State_handles.State_base import state_template
from Interface_assets.button import Button

class Tile(state_template):
    def __init__(self, manager):
        super().__init__(manager)
      
        
    def tile_dictionary(self):
        tiles_stuff = Tribe_game_assets.get("tiles",{})
        grass_tile = tiles_stuff.get("grass_tile")
        water_tile = tiles_stuff.get("water_tile")
        mountain_tile = tiles_stuff.get("mountain_tile")
        hive_tile = tiles_stuff.get("hive_tile")
        tile_ID = {
            1: grass_tile,
            2: water_tile,
            3: mountain_tile,
            4: hive_tile,
            }
        return tile_ID 
        
        
                

class Board(state_template):
    def __init__(self, manager):
        super().__init__(manager)
        self.tile_helper = Tile(manager)
        
        self.board_width, self.board_height = 16,16
        self.grid = [
            [random.randint(1,4) for columns in range(self.board_height)]
            for rows in range(self.board_width)]
        
        self.tile_size = 180
        self.x_offset = 10
        self.y_offset = 10
        self.grid_colour = ("blue")
        self.is_dragging = False
        self.last_mouse_pos = (0,0)  #smooth draggin'
        
        self.clock = pygame.time.Clock()
        self.zoom = 1.0
        self.max_zoom = 1.5
        self.min_zoom = 0.5
        self.zoom_scale = 1.2
        
        self.timer = 0
        self.double_click = 0.5
        self.delta_time = 0
        self.sub_state = "map generation"
   
        
    def handle_event(self,event):
        if self.sub_state == "map generation":
            surface = pygame.display.get_surface()
            if surface:
                center_x, center_y = surface.get_rect().center
            else:
                center_x, center_y = (0,0)
                
            center_tile_x = (center_x - self.x_offset) / self.tile_size    
            center_tile_y = (center_y - self.y_offset) / self.tile_size    
            
            
            if event.type == pygame.KEYDOWN:
                 if event.key == pygame.K_a:
                    self.zoom = min(self.max_zoom, self.zoom * self.zoom_scale)
                    self.tile_size = int(180 * self.zoom)
                    self.x_offset = center_x - center_tile_x * self.tile_size
                    self.y_offset = center_y - center_tile_y * self.tile_size
            
            
                 elif event.key == pygame.K_l:
                    self.zoom = max(self.min_zoom, self.zoom / self.zoom_scale)
                    self.tile_size = int(180 * self.zoom)
                    self.x_offset = center_x - center_tile_x * self.tile_size
                    self.y_offset = center_y - center_tile_y * self.tile_size
                    
                 elif event.key == pygame.K_r:
                    self.zoom = 1.0
                    self.tile_size = int(180 * self.zoom)
                    self.x_offset = center_x - center_tile_x * self.tile_size
                    self.y_offset = center_y - center_tile_y * self.tile_size
                    
            
            
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.is_dragging = True
                self.last_mouse_pos = event.pos
                
                
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.is_dragging = False
                
                
            elif event.type == pygame.MOUSEMOTION and self.is_dragging == True:
                
                new_virt_pos_x, new_virt_pos_y = event.pos
                last_virt_x, last_virt_y = self.last_mouse_pos
                
                changed_x = (new_virt_pos_x - last_virt_x) * 0.85
                changed_y = (new_virt_pos_y - last_virt_y) * 0.85
                
                self.x_offset +=  changed_x
                self.y_offset +=  changed_y
                
                self.last_mouse_pos = (new_virt_pos_x, new_virt_pos_y)
            
    def draw(self,screen):
        self.update()
        
        tile_ID = self.tile_helper.tile_dictionary()
        tile_list = []
        for i in range(1,4):
            tile = tile_ID.get(i)
            tile_list.append(tile)
          

        for total_square in range(256):
            rows = total_square // self.board_width
            columns = total_square % self.board_height
            x_coordinate = self.x_offset + columns * self.tile_size
            y_coordinate = self.y_offset + rows * self.tile_size
            
            
            cell_rectangle = pygame.Rect(x_coordinate, y_coordinate, self.tile_size, self.tile_size)
            pygame.draw.rect(screen, self.grid_colour, cell_rectangle, 1)  #pixel thick
            
            tile_number = self.grid[rows][columns]
            tile_surface = tile_ID.get(tile_number)
            if tile_surface is not None:
                scaled_surface = pygame.transform.scale(tile_surface, (self.tile_size,self.tile_size))
                screen.blit(scaled_surface, (x_coordinate, y_coordinate))            
            