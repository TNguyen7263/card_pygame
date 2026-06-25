import pygame

class Text():
  def __init__(self, size = 20, color = (255,255,255), x = 700, y= 500, font = "arial"):
    font_name = pygame.font.match_font(font)
    self.text = []
    self.printing = ""
    self.size = size
    self.font = pygame.font.Font(font_name, self.size)
    self.color = color
    self.x = x
    self.y = y
    self.wait = 80 #You can change this

  def message(self, message):
    #adds the message you want the user to see
    self.text.append(message) #add it to the message queue
    
  def draw(self, screen):

    if self.wait <= 0:
      if len(self.text) != 0:
        self.printing = self.text.pop(0)
        self.wait = 80 # resets the wait
    else:
      self.wait -= 1

    text_surface = self.font.render(self.printing, True, self.color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (self.x, self.y)
    screen.blit(text_surface, text_rect)
  