class State_Manager:
  def __init__(self):
    self.states = {}          # stores all the game screens as states 
    self.current_state = None # tracks next state 

  def add_screen(self, name, state):
    self.states[name] = state            # for when new screens are added - given a string
                                         # name to then assign as in the dictionary
  def switch_to(self, name):
    if name in self.states:
      self.current_state = self.states[name]   # handle screen switches - like main menu to new game
                                             
  def handle_event(self,event):               # tracks for mouse inputs as they cause changes
    if self.current_state:
      self.current_state.handle_event(event)

  def update(self):                           # knows what to do in case of a change (background)
    if self.current_state:
      self.current_state.update()
      
  def draw(self,screen):                      # visualises the change if needed (surface)
    if self.current_state:
      self.current_state.draw(screen)
    