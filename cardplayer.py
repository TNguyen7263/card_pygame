from card import *


class Player(Card):

  def __init__(self, image, health, attk, defense, name):
    Card.__init__(self, image, health, attk, defense, name)
    self.rect.center = (int(SCREEN_WIDTH*0.25), 450) #card position
    self.healthbarthing = HealthBar(self.maxhealth, SCREEN_WIDTH*0.25 , 100, (26,255,0)) #added health bar
    self.damage_overtime = False
    self.damage_overtime_counter = 0
    
    self.words = []
    
  
  def attack(self, enemy, player_items):
    self.words.append("player is attacking")
    enemy.takedamage(self.attk)

  def defend(self):
    self.words.append("player is defending")
    self.defended = True
  
  def heal(self, player_items):
    if 'biblically accurate sandwich' in player_items:
      self.health += 50
      self.words.append('your held more')
    elif 'big mac' in player_items:
      self.health += 100 
      self.words.append('*nom**nom**nom*')
    else:
      self.health += 25
    
    if self.health > self.maxhealth:
      self.health = self.maxhealth
      self.words.append("you are already at max health")
    else:
      self.words.append("you healed")

  def takedamage(self, damage, enemyname):
    if self.defended:
        if self.defense < damage:
          self.words.append("You ran out of defense.")
          self.health -= 10
        else:
          self.words.append("You blocked the attack.")
        self.defended = False
    else:
      self.words.append(f"{enemyname} dib {damage} damage")
      self.health -= self.attk

  def is_dead(self):
    if self.health <= 0:
      self.words.append("your current card died")
      return True
    return False

  def dmg_overmovetimething(self):
    if self.damage_overtime and self.damage_overtime_counter < 5:
      self.health -= 15
      self.damage_overtime_counter += 1
    if self.damage_overtime_counter >= 5:
      self.damage_overtime = False
      self.damage_overtime_counter = 0

  def draw(self, screen, text):
    self.healthbarthing.update_health(self.health) #pass in most updated card health into health bar
    self.healthbarthing.draw(screen)
    screen.blit(self.image, self.rect)
    
    for word in self.words:
      text.message(word) #add words to be printed

    self.words.clear() #clear
    
  
  

 