import pygame
from usefulls.global_constants import WIDTH, HEIGHT


# finally, the assets are in a central spot
Tribe_game_assets = {
    "main_menu": {},
    "new_game": {},
    "tiles": {},
    
    }

def load_game_assets():  #controls when / how to load the images/assets
  
  # Main menu assets
  map_image = pygame.image.load("Interface_assets/main menu/MAIN_MENU_UI_MAP.png").convert_alpha()
  Tribe_game_assets["main_menu"]["map"] = pygame.transform.scale(map_image, (1000, 650))
  
  desc_map_image = pygame.image.load("Interface_assets/main menu/MAIN_MENU_UI_MAP.png").convert_alpha()
  Tribe_game_assets["main_menu"]["desc_map"] = pygame.transform.scale(map_image, (750, 500))
  
  main_menu_bar_image = pygame.image.load("Interface_assets/main menu/Rainbow_bar.png").convert_alpha() 
  Tribe_game_assets["main_menu"]["colour_bar"] = pygame.transform.scale(main_menu_bar_image, (500, HEIGHT))
  
  
  # New game
  himba_menu_island = pygame.image.load("Interface_assets/New_game/FINAL_HIMBA_ISLAND.png").convert_alpha()
  Tribe_game_assets["new_game"]["Himba_island"] = pygame.transform.scale(himba_menu_island, (900,500))  

  tuareg_menu_island = pygame.image.load("Interface_assets/New_game/tuareg_island.png").convert_alpha()
  Tribe_game_assets["new_game"]["Tuareg_island"] = pygame.transform.scale(tuareg_menu_island, (900,500))
  
  easy_level = pygame.image.load("Interface_assets/New_game/easy_level.png").convert_alpha()
  Tribe_game_assets["new_game"]["easy_level"] = pygame.transform.scale(easy_level, (700,400))
  
  medium_level = pygame.image.load("Interface_assets/New_game/medium_level.png").convert_alpha()
  Tribe_game_assets["new_game"]["medium_level"] = pygame.transform.scale(medium_level, (700,400))
  
  hard_level = pygame.image.load("Interface_assets/New_game/hard_level.png").convert_alpha()
  Tribe_game_assets["new_game"]["hard_level"] = pygame.transform.scale(hard_level, (700,400)) 


  # tiles
  grass_tile = pygame.image.load("Interface_assets/map_gen/grass.png").convert_alpha()
  Tribe_game_assets["tiles"]["grass_tile"] = pygame.transform.scale(grass_tile, (200,200))
  
  water_tile = pygame.image.load("Interface_assets/map_gen/water.png").convert_alpha()
  Tribe_game_assets["tiles"]["water_tile"] = pygame.transform.scale(water_tile, (200,200))
  
  mountain_tile = pygame.image.load("Interface_assets/map_gen/mountain.png").convert_alpha()
  Tribe_game_assets["tiles"]["mountain_tile"] = pygame.transform.scale(mountain_tile, (200,200))
  
  hive_tile = pygame.image.load("Interface_assets/map_gen/hive.png").convert_alpha()
  Tribe_game_assets["tiles"]["hive_tile"] = pygame.transform.scale(hive_tile, (200,200))

  
  

  

