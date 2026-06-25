import pygame

class HealthBar:
  def __init__(self, max_health, x, y, color):
    
    self.image= pygame.image.load('healthbarframe.png')
    self.width, self. height = self.image.get_size()
    x -= self.width/2 #adjust x position
    self.rect = self.image.get_rect()
    self.rect.topleft = (x,y) #frame position

    self.color = color #color of the top
    self.x = x +8
    self.y = y +8
    self.width -=16
    self.height -= 16
    self.max = max_health
    self.health = max_health

    
  def update_health(self, health):
    self.health = health

  def draw(self, screen):
    pygame.draw.rect(screen, (141,0,2),(self.x, self.y, self.width, self.height)) #draw the red bar
    health_length = self.width * (self.health /self.max) 
    pygame.draw.rect(screen, self.color ,(self.x, self.y, health_length, self.height)) #draw the good bar
    screen.blit(self.image, self.rect) #drawing the frame