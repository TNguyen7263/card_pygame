#import code from other files
from cardDeck import *
from path import *

from button import *
from text import *
from Healthbar import *
import pygame
import random
import time

#initialized pygame
pygame.init()
clock = pygame.time.Clock()

#constants
SCREEN_WIDTH = 1510
SCREEN_HEIGHT = 915
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
FIGHT_TEXT = Text(x = (SCREEN_WIDTH * 0.5), y = (SCREEN_HEIGHT * 0.3)) #<- How to use the text

#images for buttons normal
attackb = pygame.image.load('buttons/attack.png')
defendb = pygame.image.load('buttons/defend.png')
healb = pygame.image.load('buttons/heal.png')
leftb = pygame.image.load('buttons/left.png')
rightb = pygame.image.load('buttons/right.png')
forwardb = pygame.image.load('buttons/forward.png')
buyb = pygame.image.load('buttons/buy.png')
sellb = pygame.image.load('buttons/sell.png')
leaveb = pygame.image.load('buttons/leave.png')

#images for buttons when hovered
attackh = pygame.image.load('buttonshovered/attackh.png')
defendh = pygame.image.load('buttonshovered/defendh.png')
healh = pygame.image.load('buttonshovered/healh.png')
lefth = pygame.image.load('buttonshovered/lefth.png')
righth = pygame.image.load('buttonshovered/righth.png')
forwardh = pygame.image.load('buttonshovered/forwardh.png')
buyh = pygame.image.load('buttonshovered/buyh.png')
sellh = pygame.image.load('buttonshovered/sellh.png')
leaveh = pygame.image.load('buttonshovered/leaveh.png')

#images for buttons when pressed
attackp = pygame.image.load('buttonspressed/attackp.png')
defendp = pygame.image.load('buttonspressed/defendp.png')
healp = pygame.image.load('buttonspressed/healp.png')
leftp = pygame.image.load('buttonspressed/leftp.png')
rightp = pygame.image.load('buttonspressed/rightp.png')
forwardp = pygame.image.load('buttonspressed/forwardp.png')
buyp = pygame.image.load('buttonspressed/buyp.png')
sellp = pygame.image.load('buttonspressed/sellp.png') 
leavep = pygame.image.load('buttonspressed/leavep.png')

#buttons
button_attk = Button(attackb, attackh, attackp, SCREEN_WIDTH * 0.25, 800)
button_def = Button(defendb, defendh, defendp, SCREEN_WIDTH * 0.5, 800)
button_heal = Button(healb, healh, healp, SCREEN_WIDTH * 0.75, 800)
button_left = Button(leftb, lefth, leftp, SCREEN_WIDTH * 0.25, 800)
button_right = Button(rightb, righth, rightp, SCREEN_WIDTH * 0.75, 800)
button_forward = Button(forwardb, forwardh, forwardp, SCREEN_WIDTH * 0.5, 800)
button_buy = Button(buyb, buyh, buyp, SCREEN_WIDTH * 0.25, 700)
button_sell = Button(sellb, sellh, sellp, SCREEN_WIDTH * 0.5, 700)
button_leave = Button(leaveb, leaveh, leavep, SCREEN_WIDTH * 0.75, 700)

#images for items
"""
img_bonkbat = pygame.image.load('items/BonkBat.png')
img_sandwich = pygame.image.load('items/BiblicallyAccurateSandwich.png')
img_uno = pygame.image.load('items/UNOReversecard.png')
img_soul = pygame.image.load('items/DysonSoulHarvester.png')
img_tankslip = pygame.image.load('items/BattleSlippers.png')
"""



#variables for game play
deck_maker = Deck() #makes the deck
player_items = []
player_deck = deck_maker.player_deck_init()
current_card = player_deck[random.randint(0, len(player_deck)-1)]

monsters = deck_maker.enemy_deck_init()
current_monster = monsters[random.randint(0,len(monsters)-1)]

#boss_cards = [] #fill with class objects         coming soon

path = Path()
action = ""


#comming soon
"""
items_in_shop = []
items = {} #fill with class objects variables
shopleft = ""
shopmid = ""
shopright = ""

win = False

item_dmg = 0
item_def = 0
item_hp = 0
gold = 0
"""

#variables for sprite groups
card_visible = pygame.sprite.Group()
card_visible.add(current_card, current_monster)

fight_scene = pygame.sprite.Group()
fight_scene.add(button_attk, button_def, button_heal)

path_scene = pygame.sprite.Group()
path_scene.add(button_left, button_right, button_forward)

def buttons_update(detected_click, valid_click):
  #checks if hover and change image
  pos = pygame.mouse.get_pos()
  button_attk.selected(pos)
  button_def.selected(pos)
  button_heal.selected(pos)

  #checks if clicked down and change image
  button_attk.clicked(detected_click)
  button_def.clicked(detected_click)
  button_heal.clicked(detected_click)


  #checks if to do the action
  playerturn = True
  if button_attk.action(valid_click):
    current_card.attack(current_monster, player_items)
    playerturn = False
  elif button_def.action(valid_click):
    current_card.defend()
    playerturn = False
  elif button_heal.action(valid_click):
    current_card.heal(player_items)
    playerturn = False
  return playerturn


def path_buttons_update(detected_click, valid_click):
  #checks if hover and change image
  pos = pygame.mouse.get_pos()
  action = ""
  if button_left.appear:
      button_left.selected(pos)
      button_left.clicked(detected_click)
      button_left.draw(screen)
      if button_left.action(valid_click):
        return "left"
      
  if button_right.appear:
      button_right.selected(pos)
      button_right.clicked(detected_click)
      button_right.draw(screen)
      if button_right.action(valid_click):
        return "right"
  
  if button_forward.appear:
      button_forward.selected(pos)
      button_forward.clicked(detected_click)
      button_forward.draw(screen)
      if button_forward.action(valid_click):
        return "forward"
  
  return ""
    
  
# ** continuous portion of the game **
detected_click = False
viaild_click = False
#**maybe one with less health
playertuen = True
cooldown = 0
scene = "battle"
monsters_left = 3 #each battle round is 3 monsters
scene_cooldown = 0

while True:

  viaild_click = False #lasts only one loop

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      quit()
    if event.type == pygame.MOUSEBUTTONDOWN:
      detected_click = True
    if event.type == pygame.MOUSEBUTTONUP:
      if detected_click:
        detected_click = False
        viaild_click = True
  
  if scene_cooldown > 0:
    scene_cooldown -= 1
    continue

  #Battle scene
  if scene == "battle":
    pause = False

    if current_monster.is_dead():
        pause = True
        if monsters_left <= 0: #all three monsters defeated
          #reset for next round
          monsters_left = 3
          player_deck =  deck_maker.player_deck_init() #resets the deck
          current_card = player_deck[random.randint(0, len(player_deck)-1)]
          scene = "path"
        else:
          current_monster = monsters[random.randint(0,len(monsters)-1)]
          FIGHT_TEXT.message( f"new enemy: {current_monster.name}")
          monsters_left -= 1
        
    #checks if anything is dead
    if current_card.is_dead():
        pause = True
        player_deck.remove(current_card)
        #pick another card
        if len(player_deck) >= 0:
          current_card = player_deck[random.randint(0, len(player_deck)-1)]
        else:
          #ran out of card, what do you want to do?
          FIGHT_TEXT.message("game over")
          time.sleep(1)
          pygame.quit()
    
    if not pause:
      #determine the move if all cards are good
      if playertuen:
        if cooldown <= 0:
          playertuen = buttons_update(detected_click, viaild_click)
        else:
          cooldown -= 1
      else:
        current_monster.move(current_card,player_items)
        playertuen = True
        cooldown = 10

    
      #draw the update on screen
      screen.fill((0,0,0))
      current_card.draw(screen, FIGHT_TEXT)
      current_monster.draw(screen, FIGHT_TEXT)
      fight_scene.draw(screen)
      FIGHT_TEXT.draw(screen)
    else:
      time.sleep(0.2) #time buffer


  #Path scene
  elif scene == "path":
    screen.fill((0,0,0)) # standard backgroun

    num_path = path.get_num_choices()
    if num_path == 3:
      button_left.on_screen()
      button_right.on_screen()
      button_forward.on_screen()
    elif num_path == 2:
      button_left.on_screen()
      button_right.on_screen()
      button_forward.off_screen()
    elif num_path == 1:
      button_left.off_screen()
      button_right.off_screen()
      button_forward.on_screen()
    
    if action == "": #no action yet
      action = path_buttons_update(detected_click, viaild_click)
    else:
      if path.update(action): #if update position successful
        scene = path.get_scene()
        scene_cooldown = 10
        action = "" #resets it
    
    #update drawing on the screen
    path.draw(screen)

  #chest scene 
  elif scene == "chest":
    #draws the chest in the background using screen.blit
    #draws the item the on top of the chest using screen.blit
    
    #make a button update function for sell and collect on line 172
    #the function will return true or false for if the action was completed
    #if action completed:
    #example if chest_button_update():
    scene = "path"
    #pick next chest scene item

    #else do nothing, we will still me on chest scene
    
  #shop scene
  elif scene == "shop":
    scene = "path" #delete this
    #draw any background using screen.blit / solid color screen.fill
    #if part == 1: #where we buy or leave
      #shop_button_update() here, it will be similar to the path
      #if action was buy
        #part = 2
      #elif action was leave
        #reset part to 1
        #set scene to "path"
    #if part == 2:
      #show the items cards on the screen <- you will need to make a class for this
      #same as battle to detect which card to buy
    

  elif scene == "boss":
    print("the end")
    pygame.quit()
  #boss scene

    
  pygame.display.update()
  clock.tick(60)

