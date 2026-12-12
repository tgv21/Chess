import pygame

class Element:
    """"""

    def __init__(self, type : str, pos : tuple, scale : tuple, image : pygame.image.load = None):
        """"""

        self.type = type
        self.posx, self.posy = pos
        
        if image != None:
            self.image = pygame.transform.scale(image, scale)
            self.rect = image.get_rect()
            self.rect.x = self.posx
            self.rect.y = self.posy

    def Blit(self, screen): #affichage
        """"""
        
        if self.type == "IMG":
            screen.blit(self.image, self.rect)