from cardplayer import *
from cardenemy import *


class Deck:
    def __init__(self):
        pass

    def player_deck_init(self):
        deck = []
        #images for the player's card
        image_smoldoge = pygame.image.load('cardsplayer/smol_doge.png')
        image_buffdoge = pygame.image.load('cardsplayer/buff_doge.png')
        image_emotionaldamage = pygame.image.load('cardsplayer/emotional_damage.png')
        image_gigachad = pygame.image.load('cardsplayer/Giga_Chad.png')
        image_galaxy = pygame.image.load('cardsplayer/Galaxy_Brain.png')
        
        #buffdoge
        for _ in range(2):
            deck.append(Player(image_buffdoge, 90, 60, 60, "buff doge"))
        
        #emotinal damage
        for _ in range(2):
            deck.append(Player(image_emotionaldamage, 100, 70, 90, "emotional damage"))
        
        #gigachad
        for _ in range(2):
            deck.append(Player(image_gigachad, 175, 75, 100, "gigachad"))
        
        #galaxy
        for _ in range(1):
            deck.append(Player(image_galaxy, 125, 80, 125, "Galaxy_Brain"))
        
        #smoldoge
        for _ in range(3):
            deck.append(Player(image_smoldoge, 50, 15, 15, "smol doge"))
        
        return deck


    def enemy_deck_init(self):
        #images for the enemy's card
        image_stonks = pygame.image.load('cardsenemy/Not_Stonks.png')
        image_kentucky = pygame.image.load('cardsenemy/KFC.png')
        image_amongus = pygame.image.load('cardsenemy/Among_us.png')
        image_johncena = pygame.image.load('cardsenemy/JohnCena.png')
        image_nootnoot = pygame.image.load('cardsenemy/NootNoot.png')
        image_mrbeast = pygame.image.load('cardsenemy/MrBeast_.png')
        image_popcat = pygame.image.load('cardsenemy/POPcat.png')
        image_pepe = pygame.image.load('cardsenemy/pepe.png')
        image_rushe = pygame.image.load('cardsenemy/rush.png')
        image_kirbo = pygame.image.load('cardsenemy/Kirbo.png')

        #enemy cards
        stonks = Enemy(image_stonks, 50, 40, 55, "stonks")
        kentucky = Enemy(image_kentucky, 75, 50, 45, "kentucy fried cat")
        amongus = Enemy(image_amongus, 80, 55, 55, "among us")
        nootnoot = Enemy(image_nootnoot, 55, 85, 30, "Noot Noot")
        mrbeast = Enemy(image_mrbeast, 120, 70, 45, "MRBeast_")
        popcat = Enemy(image_popcat, 65, 65, 85, "pop cat")
        pepe = Enemy(image_pepe, 75, 75, 45, "pepe the frog")
        rushe = Enemy(image_rushe, 70, 95, 60, "Rush E")
        johncena = Enemy(image_johncena, 130, 90, 110, "john cena")
        kirbo = Enemy(image_kirbo, 140, 100, 125, "Kirbo")

        return [stonks, kentucky, amongus, nootnoot, mrbeast, popcat, pepe, rushe, johncena, kirbo]