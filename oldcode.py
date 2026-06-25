import random


print("your deck:") 
print("1 smol doge")
print("2 smol doge")
print("3 smol doge")
print("4 buff doge")
print("5 buff doge")
print("6 emotional damage")
print("7 emotional damage")
print("8 gigachad")
print("9 gigachad")
print("10 GalaxyBrain")

items_in_shop = []
items = {'bonk bat':['attack ad',10], 
        'biblically accurate sandwich':['heal',2],
        'uno reverse card':['refect %',0.2],
        'dyson soul harvester':['lifesteel %',0.2],
        'battle slippers':'noteblock'
        }

player_items = []
monsters = ["stonks","kentucy fried cat","among us","Noot Noot","MRBeast","pop cat","pepe the frog","Rush E","john cena","kirby"]
player_deck = ["smol doge","smol doge","smol doge","buff doge","buff doge","emotional damage", "emotional damage","gigachad","gigachad","GalaxyBrain"]
player_ded_card = []
boss_cards = ["Ronald McDonk destroyer of worlds bringer of obesity","The Rolling Of The Ricks"]
shopleft = ""
shopmid = ""
shopright = ""
current_monster = monsters[random.randint(0,9)]
current_card = player_deck[random.randint(0,9)]
boss_card = boss_cards[random.randint(0,1)]
enemy_defend = False
player_defend = False
boss_defend = False
player_dmg_overtime = False
dmg_overtime_counter = 0
win = False
path_leftright0 = 0
path_leftright1 = 0
path_leftright2 = 0
path_leftright3 = 0
path_updown = 0
item_dmg = 0
item_def = 0
item_hp = 0
gold = 0
shop1 = 0

def monster_setup():
  global enemy_attk
  global enemy_def
  global enemy_health
  global enemy_max_health
  if current_monster == "stonks":
    enemy_max_health = 50
    enemy_health = 50
    enemy_attk = 40
    enemy_def = 55
  elif current_monster == "kentucy fried cat":
    enemy_max_health = 75
    enemy_health = 75 
    enemy_attk = 50
    enemy_def = 45
  elif current_monster == "among us":
    enemy_max_health = 80
    enemy_health = 80
    enemy_attk = 55
    enemy_def = 55
  elif current_monster == "Noot Noot":
    enemy_max_health = 55
    enemy_health = 55
    enemy_attk = 85
    enemy_def = 30
  elif current_monster == "MRBeast":
    enemy_max_health = 120
    enemy_health = 120
    enemy_attk = 70
    enemy_def = 45
  elif current_monster == "pop cat":
    enemy_max_health = 65
    enemy_health = 65
    enemy_attk = 65
    enemy_def = 85
  elif current_monster == "pepe the frog":
    enemy_max_health = 75
    enemy_health = 75
    enemy_attk = 75
    enemy_def = 45
  elif current_monster == "Rush E":
    enemy_max_health = 70
    enemy_health = 70
    enemy_attk = 95
    enemy_def = 60
  elif current_monster == "john cena":
    enemy_max_health = 130
    enemy_health = 130
    enemy_attk = 90
    enemy_def = 110
  elif current_monster == "kirbo":
    enemy_max_health = 140
    enemy_health = 140
    enemy_attk = 100
    enemy_def = 125
def card_setup():
  global player_attk
  global player_hp
  global player_def
  global player_max_health
  if current_card == "smol doge":
    player_max_health = 50
    player_hp = 50
    player_attk = 15
    player_def = 15
  elif current_card == "buff doge":
    player_max_health = 90
    player_hp = 90
    player_attk = 40
    player_def = 60
  elif current_card == "emotional damage":
    player_max_health = 100
    player_hp = 100
    player_attk = 50
    player_def = 90
  elif current_card == "gigachad":
    player_max_health = 175
    player_hp = 175
    player_attk = 75
    player_def = 100
  elif current_card == "GalaxyBrain":
    player_max_health = 125
    player_hp = 125
    player_attk = 80
    player_def = 125

def boss_setup():
  global boss_attk
  global boss_def
  global boss_hp
  global boss_max_health
  global boss_card
  global boss_attk1
  global boss_attk2
  global boss_attk3
  if boss_card == "Ronald McDonk destroyer of worlds bringer of obesity":
    boss_hp = 950
    boss_def = 300
    boss_max_health = 950
    boss_attk1 = "fries cannons"
    boss_attk2 = "big mac meateor"
    boss_attk3 = "sprite overload"
  elif boss_card == "The Rolling Of The Ricks":
    boss_hp = 800
    boss_def = 400
    boss_max_health = 800
    boss_attk1 = "roller rick"
    boss_attk2 = "'you know the rules and so do I, say goodbye'"
    boss_attk3 = "the astley paradox"

def enemy_move():

  global player_defend
  global player_hp
  global player_def
  global enemy_health
  global enemy_defend
  ememy_move = random.randint(1,3)
  if ememy_move == 1:
    print("the enemy attacked")
    #check for uno reverse
    if 'uno reverse card' in player_items:
      enemy_health -= enemy_attk*0.2
      print('the enemy was hit by there own attk abit')
    if player_defend:
      player_def -= enemy_attk
      if player_def <= 0:
        print("you ran out of defence")
        player_hp -= 10
        player_defend = False
      else:
        print("you blocked the attack")
        player_defend = False
    else:
      print("the enemy dib", enemy_attk,"damage")
      player_hp -= enemy_attk
  elif ememy_move == 2:
    print("the enemy defends")
    enemy_defend = True
  elif ememy_move == 3:
    enemy_health += 10
    if enemy_health > enemy_max_health:
      enemy_health = enemy_max_health
      print("enemy is at max halth already")
    else:
      print("emeny heald")

def death_function():
  global current_card
  global player_dmg_overtime
  if player_hp <= 0:
    print()
    player_ded_card.append(current_card)
    player_deck.remove(current_card)
    print("your current card died")
    if player_deck == []:
      print('u r lost')
      quit()
    else:
      current_card = player_deck[random.randint(0,len(player_deck)-1)]
      print("your new card is",current_card)
      player_dmg_overtime = False
      card_setup()
    print()


def player_choice_3Paths():
  global path_leftright0
  global shopright
  global shopmid
  global shopleft
  print("1. left", shopleft)
  print("2. forward", shopmid)
  print("3. right", shopright)
  path_leftright0 = int(input("which path do you choose? "))
  shopleft = ""
  shopmid = ""
  shopright = ""
  if path_leftright0 == 1:
    print("you go left")
  elif path_leftright0 == 2:
    print("you go forward")
  elif path_leftright0 == 3:
    print("you go right")
  print()

def player_choice_2Paths():
  global path_leftright0
  global shopleft
  global shopright
  print("1. left", shopleft)
  print("2. right", shopright)
  shopleft = ""
  shopright = ""
  path_leftright0 = int(input("which path do you choose? "))
  if path_leftright0 == 1:
    print("you go left")
  elif path_leftright0 == 2: 
    print("you go right")
  print()
def player_choice_1Path():
  print("u go foward")
  print()

def shop():
  global items
  global player_items
  global items_in_shop
  global item_dmg
  global item_def
  global item_hp
  global gold
  in_shop = True
  cost = 15
  tempitems = list(items.keys())
  shop_item1 = random.choice(tempitems)
  items_in_shop.append(shop_item1)
  tempitems.remove(shop_item1)
  shop_item2 = random.choice(tempitems)
  items_in_shop.append(shop_item2)
  tempitems.remove(shop_item2)
  shop_item3 = random.choice(tempitems)
  items_in_shop.append(shop_item3)
  tempitems.remove(shop_item3)
  print("you enter a shop")
  print("the shop keeper says: welcome to my shop you can:")
  while in_shop:
    print("1. buy")
    print("2. sell")
    print("3. leave")
    choice = input("what do you do? ")
    print()
    if choice == '1':
      print("you have",gold,"gold")
      print("all items costs",cost,"gold")
      print("1.",shop_item1)
      print("2.",shop_item2)
      print("3.",shop_item3)
      print("4. Go Back")
      choice = input("what would you like to buy? ")
      print()
      if gold < cost:
        print("u have no mony")
      elif choice == '1':
        player_items.append(shop_item1)
        items_in_shop.remove(shop_item1)
        print("you bought",shop_item1)
        gold -= cost
      elif choice == '2':
        player_items.append(shop_item2)
        items_in_shop.remove(shop_item2)
        print("you bought",shop_item2)
        gold -= cost
      elif choice == '3':
        player_items.append(shop_item3)
        items_in_shop.remove(shop_item3)
        print("you bought",shop_item3)
        gold -= cost
      elif choice == '4':
        "j"
      else:
        print("not vaild answer")
    elif choice == '2':
      sellingstuff = True
      while sellingstuff:
        print("1. sell")
        print("2. leave")
        if_sell = input("do you want to sell some stuff? ")
        if if_sell == '1':
          print("your items",player_items)
          sell_choice = int(input("what would you like to sell? "))
          player_items.remove(player_items[sell_choice])
          print()
        elif if_sell == '2':
          sellingstuff = False
          print()
    elif choice == '3':
      in_shop = False
      print("you leave the shop")
      items_in_shop = []
      print()
def chest():
  global gold
  print("you found a chest")
  chest_item = random.choice(list(items.keys()))
  print("you found",chest_item)
  print("1. collect")
  print("2. sell")
  choice = input("what you do? ")
  if choice == '1':
    print("you collected",chest_item)
    player_items.append(chest_item)
  elif choice == '2':
    print("you sold",chest_item)
    player_items.remove(chest_item)
    gold += 20
def dmg_overmovetimething():
  global player_dmg_overtime
  global player_hp
  global dmg_overtime_counter
  if player_dmg_overtime and dmg_overtime_counter < 5:
    player_hp -= 15
    dmg_overtime_counter += 1
  if dmg_overtime_counter >= 5:
    player_dmg_overtime = False
    dmg_overtime_counter = 0
def fight_sequence():
  global player_deck
  global player_ded_card
  global win
  global player_def
  global player_attk
  global player_dmg_overtime
  global player_hp
  global enemy_def
  global enemy_health
  global player_hp
  global enemy_defend
  global player_defend
  global gold
  global current_card
  global current_monster
  ertyesdg = False
  for i in range(3):
    win = False
    current_monster = monsters[random.randint(0,9)]
    print("your fighting",current_monster)
    monster_setup()
    while not win:
      ertyesdg = False
      while player_hp <= 0:
        death_function()
      while not ertyesdg:
        try:
          print("your current card is",current_card)
          print("1. attack")
          print("2. defend")
          print("3. heal")
          fight_choice = int(input("what do you want to do "))
        except:
          print()
          print("twry a gian")
        else:
          if fight_choice == 1:
            ertyesdg = True
            #check for battle slippers & bonkbat items
            if 'battle slippers' in player_items:
              enemy_defend = False
              print('enemy block no workin')
            if 'bonk bat' in player_items:
              player_attk += 10
              print('*Bonk*')
            if 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' in player_items:
              enemy_defend = False
              player_attk *= 2
            if enemy_defend:
              enemy_def -= player_attk
              if enemy_def <= 0:
                enemy_health -= 10
                enemy_defend = False
              else:
                print(f"the {current_monster} blocked the attack")
                enemy_defend = False
            else:
              enemy_health -= player_attk
              print("you did", player_attk,"damage")
      #check for dyson soul harvester item   
            if 'dyson soul harvester' in player_items:
              player_hp += player_attk*0.2
              if player_hp > player_max_health:
                player_hp = player_max_health
              print('your held from leafs still')
            if 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' in player_items:
              player_attk /= 1.8
              player_attk = round(player_attk)
          elif fight_choice == 2:
            ertyesdg = True
            print("you defend")
            player_defend = True
          elif fight_choice == 3:
            ertyesdg = True
            #check for bib accurate sandwich item
            if 'biblically accurate sandwich' in player_items:
              player_hp += 50
              print('your held more')
            elif 'big mac' in player_items:
              player_hp += 100 
              print('*nom**nom**nom*')
            else:
              player_hp += 25
            if player_hp > player_max_health:
              player_hp = player_max_health
              print("you are already at max health")
            else:
              print("you healed")
          else:
            print("twry a gian")
          print()
      #check for uno reverse card
      if enemy_health <= 0:
        print("you defeted one of the anemimes")
        print()
        win = True
      else:
        enemy_move()
        if enemy_health <= 0:
          print("you defeted one of the anemimes")
          print()
          win = True
        print()
        print("you have",player_hp,"health")
        print(f"the {current_monster}(enemy) has {enemy_health} health")
  print('you won')
  gold_Got = random.randint(20,35)
  print(f"you got {gold_Got} gold")
  gold += gold_Got
  player_deck += player_ded_card
  player_ded_card = []

def boss_turn():
  global player_defend
  global player_hp
  global player_def
  global player_dmg_overtime
  global boss_dmg
  global boss_defend
  global boss_hp
  global boss_attk1
  global boss_attk1
  global boss_attk2
  global boss_attk3
  if boss_hp < boss_max_health*0.3:
    boss_move = 5
  else:  
    boss_move = random.randint(1,4)
  if boss_card == "Ronald McDonk destroyer of worlds bringer of obesity":  
    if boss_move == 1 or boss_move == 2 or boss_move == 3:
      boss_fight_choice = random.randint(1,3)
      if boss_fight_choice == 1:
        print("the boss used",boss_attk1)
        if player_defend:
          print("the attack ignored your defence")
          print("you got hit by",boss_attk1)
          player_hp -= 90
          player_defend = False

        else:
          print("you got hit by",boss_attk1)
          player_hp -= 90
        if 'uno reverse card' in player_items:
          boss_hp -= 90*0.2
          print('the boss was hit by there own attk abit')
      elif boss_fight_choice == 2:
        print("the boss used",boss_attk2)
        if player_defend:
          player_def -= 100
          if player_def <= 0:
            player_hp -= 80
            player_defend = False
          else:
              print("you blocked the attack")
              player_defend = False
        else:
          print("you got hit by",boss_attk2)
          player_hp -= 80
        if 'uno reverse card' in player_items:
          boss_hp -= 100*0.2
          print('the boss was hit by there own attk abit')

      elif boss_fight_choice == 3:
        print("the boss used",boss_attk3)
        player_dmg_overtime = True
        player_hp -= 5
        print("you got hit by",boss_attk3)
        print("you will now take damage overtime")

    elif boss_move == 4:
      print("the boss defends")
      boss_defend = True

    elif boss_move == 5:
      boss_hp += 50
      if boss_hp > boss_max_health:
        boss_hp = boss_max_health
        print("boss is at max halth already")
      else:
        print("boss healed")

  elif boss_card == "The Rolling Of The Ricks":
    boss_fight_choice = random.randint(1,3)
    if boss_fight_choice == 1:
      print("the boss used",boss_attk1)
      if player_defend:
        print("the attack ignored your defence")
        print("you got hit by",boss_attk1)
        player_defend = False
        player_hp -= 100
      else:
        print("you got hit by",boss_attk1)
        player_hp -= 100
      if 'uno reverse card' in player_items:
        boss_hp -= 100*0.2
        print('the boss was hit by there own attk abit')
    elif boss_fight_choice == 2:
      print("the boss used",boss_attk2)
      if player_defend:
        print("the attack ignored your defence")
        print("you got hit by",boss_attk2)
        player_hp -= 90
        player_defend = False
      else:
        print("you got hit by",boss_attk2)
        player_hp -= 90
      if 'uno reverse card' in player_items:
        boss_hp -= 90*0.2
        print('the boss was hit by there own attk abit')
    elif boss_fight_choice == 3:
      print("the boss used",boss_attk3)
      player_dmg_overtime = True
      player_hp -= 5
      print("you are confused by",boss_attk3)
      print("you will now take damage overtime")
  elif boss_move == 4:
    print("the boss defends")
    boss_defend = True
  elif boss_move == 5:
    boss_hp += 50
    if boss_hp > enemy_max_health:
      boss_hp = boss_max_health
      print("boss is at max halth already")
    else:
      print("boss healed")

def boss_fight():
  global player_deck
  global player_ded_card
  global win
  global player_def
  global player_attk
  global boss_defend
  global boss_def
  global player_dmg_overtime
  global player_hp
  global boss_hp
  global boss_card
  global player_defend
  global gold
  global current_card
  fuishefhuysh = False
  win = False
  if player_dmg_overtime:
    print("you will now take damage over time")
  while not win:
    fuishefhuysh = False
    while player_hp <= 0:
      death_function()
    while not fuishefhuysh:
      try:  
        print("your current card is",current_card)
        print("1. attack")
        print("2. defend")
        print("3. heal")
        fight_choice = int(input("what do you want to do "))
      except:
        print("twry a gian")
      else:
        if fight_choice == 1:
          fuishefhuysh = True
          if 'battle slippers' in player_items:
            boss_defend = False
            print('enemy block no workin')
          if 'bonk bat' in player_items:
            player_attk += 10
            print('*Bonk*')
          if 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' in player_items:
            boss_defend = False
            player_attk *= 2.5
          if boss_defend:
            boss_def-= player_attk
            if boss_def <= 0:
              boss_hp -= 10
              boss_defend = False
            else:
              print(f"the {boss_card} blocked the attack")
              boss_defend = False
          else:
            boss_hp -= player_attk
            print("you did", player_attk,"damage")
          if 'dyson soul harvester' in player_items:
            player_hp += player_attk*0.2
            if player_hp > player_max_health:
              player_hp = player_max_health
            print('your held from leafs still')
          if 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' in player_items:
            player_attk /= 1.8
            player_attk = round(player_attk)
        elif fight_choice == 2:
          fuishefhuysh = True
          print("you defend")
          player_defend = True
        elif fight_choice == 3:
            fuishefhuysh = True
            if 'biblically accurate sandwich' in player_items:
              player_hp += 50
              print('your held more')
            elif 'big mac' in player_items:
              player_hp += 100
              print('*nom**nom**nom*')
            else:
              player_hp += 25
              print("you healed")
            if player_hp > player_max_health:
              player_hp = player_max_health
              print("you are already at max health")
        else:
          print("twry a gian")
        print()
        boss_turn()
        print()
        dmg_overmovetimething()
        print("you have",player_hp,"health")
        print(f"{boss_card}(boss) has {boss_hp} health")
        if boss_hp <= 0:
          print("you won the game")
          win = True
          gold += random.randint(25,50)
          if boss_card == "Ronald McDonk destroyer of worlds bringer of obesity":
            player_items.append('big mac')
          elif boss_card == "The Rolling Of The Ricks":
            player_items.append('https://www.youtube.com/watch?v=dQw4w9WgXcQ')
  if win:
    player_deck += player_ded_card
    player_ded_card = []
def alredywin():
  print()
  yeorno = input('have u played these games before: y = yes n = no ')
  print()
  if yeorno == 'y':
    whichboss = input('which boss Ronald McDonk or The Rolling no caps ')
    if whichboss == 'ronald mcdonk':
      player_items.append('big mac')
    elif whichboss == 'the rolling':
      player_items.append('https://www.youtube.com/watch?v=dQw4w9WgXcQ')
    print()
##############################################################


for i in range(5):
  if i == 0:
    card_setup()
    monster_setup()
    alredywin()
    fight_sequence()
    shop1 = int(random.randint(1,3))
    if shop1 == 1:
      shopleft = "(shop)"
    elif shop1 == 2:
      shopmid = "(shop)"
    elif shop1 == 3:
      shopright = "(shop)"
    player_choice_3Paths()
    if path_leftright0 == 1:
      path_leftright1 = 1
    elif path_leftright0 == 2:
      path_leftright1 = 2
    elif path_leftright0 == 3:
      path_leftright1 = 3
  elif i == 1:
    if path_leftright0 == shop1:
      shop()
    else:
      fight_sequence()
    if path_leftright1 == 1:
      player_choice_2Paths()
      if path_leftright0 == 1:
        path_leftright2 = 1
      elif path_leftright0 == 2:
        path_leftright2 = 2
    elif path_leftright1 == 2:
      player_choice_3Paths()
      print("hi")
      if path_leftright0 == 1:
        path_leftright2 = 2
      elif path_leftright0 == 2:
        path_leftright2 = 3
      elif path_leftright0 == 3:
        path_leftright2 = 4
    elif path_leftright1 == 3:
      player_choice_2Paths()
      if path_leftright0 == 1:
        path_leftright2 = 4
      elif path_leftright0 == 2:
        path_leftright2 = 5
  elif i == 2:
    chest()
    if path_leftright2 == 1:
      player_choice_1Path()
      path_leftright3 = 1
    elif path_leftright2 == 2:
      player_choice_2Paths()
      if path_leftright0 == 1:
        path_leftright3 = 1
      elif path_leftright0 == 2:
        path_leftright3 = 2
    elif path_leftright2 == 3:
      player_choice_1Path()
      path_leftright3 = 2
    elif path_leftright2 == 4:
      player_choice_2Paths()
      if path_leftright0 == 1:
        path_leftright3 = 2
      elif path_leftright0 == 2:
        path_leftright3 = 3
    elif path_leftright2 == 5:
      player_choice_1Path()
      path_leftright3 = 3
  elif i == 3:
    shop2 = int(random.randint(1,3))
    if path_leftright3 == shop2:
      shop()
    else:
      fight_sequence()
      player_choice_1Path()
  elif i == 4:
    boss_setup()
    print("you have encounter the boss:",boss_card)
    boss_fight()