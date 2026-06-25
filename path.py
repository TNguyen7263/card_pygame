import random
import pygame

SCREEN_WIDTH = 1510
SCREEN_HEIGHT = 915
class Path:
    def __init__(self) -> None:
        
        #change this to move everything over by how much
        self.x_offset = SCREEN_WIDTH * 0.25
        self.y_offset = 0

        #this means 0 branches to 1, 2, 3.  1 branches to 4, 5.
        self.path_connection = [[1,2,3],[4, 5],[5,6,7],[7,8],[9],[9,10],[10],[10,11],[11],[12],[12],[12],[]] #the same for all maps
        self.meaning = {0:'battle', 
                      1:'battle', 
                      2:'battle', 
                      3:'battle', 
                      4:'chest', 
                      5:'chest', 
                      6:'chest', 
                      7:'chest',
                        8:'chest', 
                        9:'battle', 
                        10:'battle', 
                        11:'battle', 
                        12:'boss'}
        self.coordinates = {0:(self.x_offset + 350, self.y_offset + 40), 
                      1:(self.x_offset + 175, self.y_offset + 150), 
                      2:(self.x_offset + 345, self.y_offset + 175), 
                      3:(self.x_offset + 475, self.y_offset + 143), 
                      4:(self.x_offset + 125, self.y_offset + 255), 
                      5:(self.x_offset + 250, self.y_offset + 233), 
                      6:(self.x_offset + 330, self.y_offset + 290), 
                      7:(self.x_offset + 450, self.y_offset + 220),
                        8:(self.x_offset + 585, self.y_offset + 240), 
                        9:(self.x_offset + 190, self.y_offset + 365), 
                        10:(self.x_offset + 323, self.y_offset + 375), 
                        11:(self.x_offset + 510, self.y_offset + 340), 
                        12:(self.x_offset + 333, self.y_offset + 510)}
        self.position = 0
        self.boss = ''
        
        #picking a random boss
        whichboss = random.randint(1,2)
        if whichboss == 1:
            self.boss = 'mcmap' 
        if whichboss == 2:
            self.boss = 'rickmap'

        #deciding random shop position and changing it in map
        shoploc1 = random.randint(1,3)
        self.meaning[shoploc1] = "shop"
        shoploc2 = random.randint(1,3)
        self.meaning[8+shoploc2] = "shop"

    
        #can't use self.boss yet cuz mcmap need to be reloaded
        #upload correct map image
        self.map = pygame.image.load(f'maps/rickmaps/map{shoploc1}{shoploc2}.png')
        self.marker = pygame.image.load('Player.png')
        self.marker = pygame.transform.scale(self.marker, (35, 38))
        self.rect = self.marker.get_rect()

    def draw(self, screen):
        #drawing map
        screen.blit(self.map, (self.x_offset, self.y_offset))

        #drawing map marker]
        self.rect.center = self.coordinates[self.position]
        screen.blit(self.marker, self.rect )
        #pygame.draw.circle(screen, "red", self.coordinates[self.position], 10, width = 2)

    def update(self, action):
        #return true is update is successful

        if action == "left":
            #self.map[self.position] returns a list of branches.
            #ex: self.map[0] gives [1, 2, 3], where index 0 is the left branch
            self.position = self.path_connection[self.position][0]
            return True
        elif action == "right":
            self.position = self.path_connection[self.position][-1]
            return True
        elif action == "forward":
            #forward exists when there's 3 choices and when there's 1 choice
            if len(self.path_connection[self.position]) == 1:
                self.position = self.path_connection[self.position][0]
            else:
                 self.position = self.path_connection[self.position][1]

        return False    

    def get_scene (self):
        return self.meaning[self.position]   

    def get_num_choices(self):
        return len(self.path_connection[self.position])
        