class state_template:
  def __init__(self,manager):
    self.manager = manager
  def handle_event(self, event):  # mouse inputs
    pass
  def update(self):               # make changes
    pass
  def draw(self,screen):          # visualise it on screen
    pass 
    
  # In State_handles/State_base.py


# base class for screens