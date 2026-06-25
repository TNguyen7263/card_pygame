import pygame
import random
from Healthbar import  *

SCREEN_WIDTH = 1510
SCREEN_HEIGHT = 915

class Card(pygame.sprite.Sprite):
  def __init__(self,image,health,attk,defense, name):
    pygame.sprite.Sprite.__init__(self) #makes into sprite
    
    # ** image on screen **
    width, height = image.get_size()
    self.image = pygame.transform.scale(image, (width/4, height/4))
    self.rect = self.image.get_rect()


    # ** keeps track of card details **
    self.name = name
    self.health = health
    self.attk = attk
    self.defense = defense
    self.maxhealth = health
    self.defended = False
    self.cooldown = 10 #so card does not change too fast
