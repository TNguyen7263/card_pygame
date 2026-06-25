import pygame

class Button(pygame.sprite.Sprite):

    def __init__(self, normal, hoveredb, pressedb, x, y):
        pygame.sprite.Sprite.__init__(self)
        width, height = normal.get_size()
        scale = 0.75
        self.normal = pygame.transform.scale(normal, (int(width * scale), int(height * scale)))

        w, h = hoveredb.get_size()
        self.hoveredb = pygame.transform.scale(hoveredb, (int(w * scale), int(h * scale)))
        self.pressedb = pygame.transform.scale(pressedb, (int(w * scale), int(h * scale)))

        self.image = self.normal
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.center = (x, y)
        
        self.hover = False
        self.click = False
        self.appear = True

    def draw(self, screen):    
        screen.blit(self.image, self.rect)

    def selected(self, mouse_pos):
        #checks if mouse is ontop of button
        self.hover = self.rect.collidepoint(mouse_pos)
        
        if self.hover:
            self.image = self.hoveredb
        else:
            #else, make it normal
            self.image = self.normal

        #adjust image
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)
    
    def clicked(self, detected_click):
        #HOMEWORK here
        self.click = self.hover and detected_click

        if self.click:
            self.image = self.pressedb
        
        #adjust image
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)
    
    def action(self, valid_click):
        #determines whether to do the action
        return self.hover and valid_click
    
    def on_screen(self):
        self.appear = True

    def off_screen(self):
        self.appear = False
        
       
        

