#importation des class

from Class.Element import *
from Class.Game import *
from Class.Piece import *

#importation des utilitaires

import pygame
import time

#création d'une instance de partie
game = Game()

#déclaration de quelques variables utiles
selectedPiece = None

#création du pygame :

pygame.font.init()
pygame.init()

screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Chess")

running = True

#boucle
while running:

    pygame.display.flip()
    screen.fill((255,255,255))
    
    #création et affichage de l'échiquier
    Board = Element("IMG",(0,0),(800,800), pygame.image.load("Assets/IMG/échiquier.png"))
    Board.Blit(screen)
    
    #création et affichage des pièces d'échiquier
    for i in range (0,len(game.Board)):
        row = game.Board[i]
        for j in range (0,len(row)):
            piece = game.Board[i][j]
            if piece != None:
                Element("IMG",(j*100, i*100), (100,100),pygame.image.load(f"Assets/IMG/Pieces/{piece.color}_{piece.type}.png")).Blit(screen)
               
    #affichage des cases possibles pour la pièce sélectionnée
    if selectedPiece != None:
        piece, pos = selectedPiece
        for case in piece.getLegalMoves(game, pos):
            x, y = case
            Element("IMG",(y*100 + 40,x*100 + 40),(20,20),pygame.image.load("Assets/IMG/Point.png")).Blit(screen)
    
    #parcour des événements                          
    for event in pygame.event.get():
        
        #événement de fermeture de la page pygame
        if event.type == pygame.QUIT:
            
            running = False
            pygame.quit()
        
        #événement de click de souris
        if event.type == pygame.MOUSEBUTTONDOWN:
            
            #action lors d'un click sur l'échiquier
            if Board.rect.collidepoint(event.pos):
                x, y = event.pos
                x, y = x//100, y//100
                
                if selectedPiece == None:
                    if game.Board[y][x] != None and game.Board[y][x].color == game.Turn_Color:
                        selectedPiece = (game.Board[y][x],(y,x))
                else:
                    piece, piecePos = selectedPiece
                    
                    if game.Board[y][x] == None or game.Board[y][x].color != game.Turn_Color:
                        if (y,x) in piece.getLegalMoves(game, piecePos):
                            pieceY, pieceX = piecePos
                            game.Board[pieceY][pieceX] = None
                            game.Board[y][x] = piece
                            game.isFinish()
                            
                            if piece.type == "King":
                                if piece.color == "White":
                                    _, b = game.KingsPos
                                    game.KingsPos = ((y,x),b)
                                else:
                                    w, _ = game.KingsPos
                                    game.KingsPos = (w,(y,x))
                                    
                            game.SwitchTurn()
                            selectedPiece = None
                            
                    else:
                        selectedPiece = (game.Board[y][x],(y,x))
             
    #fps
    time.sleep(0.2)