from card import *
from Healthbar import *

class Enemy(Card):

  def __init__(self,image,health,attk,defense, name):
    Card.__init__(self,image,health,attk,defense, name)
    self.rect.center = (int(SCREEN_WIDTH*0.75), 450)
    self.healthbarthing = HealthBar(self.maxhealth, SCREEN_WIDTH*0.75 , 100, (255,0,0))
    self.words = []

  def attack(self, enemy):
    self.words.append("enemy is attacking")
    enemy.takedamage(self.attk)

  def defend(self):
    self.words.append("enemy is defending")
    self.defended = True
  
  def heal(self):
    self.health += 10
    if self.health > self.maxhealth:
      self.health = self.maxhealth
      self.words.append("enemy is at max halth already")
    else:
      self.words.append("enemy healed")


  def is_dead(self):
    if self.health<= 0:
      self.words.append("The enemy died.")
      return True
    return False
  

  def takedamage(self, damage):
    if self.defended:
      if self.defense < damage:
        self.words.append("The enemy ran out of defense.")
        self.health -= 10
      else:
        self.words.append(f"{self.name} blocked the attack")
      self.defended = False
    else:
      self.health -= damage
      self.words.append(f"you did {damage}damage")



  def move(self, player, player_items):
    ememy_move = random.randint(1,3)
    if ememy_move == 1:
    
      if 'uno reverse card' in player_items:
        self.health -= self.attk*0.2
        self.words.append('the enemy was hit by their own attk abit')
    
      player.takedamage(self.attk, self.name)
      
    elif ememy_move == 2:
      self.defend()
      
      
    elif ememy_move == 3:
      self.heal()
      
    
    #draw function (look at card player)
  def draw(self, screen, text):
    self.healthbarthing.update_health(self.health) #pass in most updated card health into health bar
    screen.blit(self.image, self.rect)
    self.healthbarthing.draw(screen)

    for word in self.words:
      text.message(word) #add words to be printed

    self.words.clear() #clear