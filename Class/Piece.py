from Class.Game import *

import copy

class Piece:
    """Permet de créer une pièce d'une certaine couleur, d'un certain type et à une position x, y donnée"""
    
    def __init__(self, color : str, type : str) -> None:
        """Constructeur permettant la création de la pièce, prenant en paramètre la couleur (White/Black), le type, et la position sous forme d'un tuple (x,y)"""
        
        self.color = color
        
        self.type = type
        
    def __str__(self) -> str:
        """Accesseur permettant de retourner toutes les informations permettant à l'identification d'une pièce par l'utilisateur"""
        
        return f"Ceci est un(e) {self.type} de couleur {self.color}"
        
    def getLegalMoves(self, game, pos : tuple) -> list:
        """Accesseur retournant les coups légaux d'une pièce d'échiquier"""
        
        Board = game.Board
        y, x = pos
        LegalMoves = []
        
        
        #récupération de la position du roi
        if self.color == "White":
            KingPos, _ = game.KingsPos
        else:
            _, KingPos = game.KingsPos
        
        #Appel de la méthode correspondante à la pièce
        if self.type == "Bishop":
            LegalMoves = self.getBishopLegalMoves(pos, Board)
                            
        if self.type == "Rook":
            LegalMoves = self.getRookLegalMoves(pos, Board)
            
        if self.type == "Queen":
            LegalMoves = self.getQueenLegalMoves(game, pos)

        if self.type == "King":
            LegalMoves = self.getKingLegalMoves(pos, Board)
            
        if self.type == "Knight":
            LegalMoves = self.getKnightLegalMoves(pos, Board)
            
        if self.type == "Pawn":
            LegalMoves = self.getPawnLegalMoves(pos, Board)
        
        LegalMovesToKeep = []
        
        for move in LegalMoves:
            if self.color == "White":
                KingPos, _ = game.KingsPos
            else:
                _, KingPos = game.KingsPos
                
            if self.type == "King":
                KingPos = move
            
            movey, movex = move
            NewBoard = copy.deepcopy(Board)
            NewBoard[y][x] = None
            NewBoard[movey][movex] = self
            
            if not self.isKingInCheck(game, NewBoard, move, KingPos):
                LegalMovesToKeep.append(move)

        return LegalMovesToKeep
    
    def getBishopLegalMoves(self, pos : tuple, Board : list) -> list:
        """Accesseur retournant la liste des coups légaux d'un fou"""

        y,x = pos
        LegalMoves = []
        
        for i in range (1,8):
                
            if x + i < 0 or x + i > 7 or y + i < 0 or y + i > 7:
                break
                
            if Board[y + i][x + i] == None or Board[y + i][x + i].color != self.color:
                LegalMoves.append((y+i,x+i))
                        
            if Board[y + i][x + i] != None:
                break
            
        for i in range (1,8):
            if x - i < 0 or x - i > 7 or y + i < 0 or y + i > 7:
                break
            
            if Board[y + i][x - i] == None or Board[y + i][x - i].color != self.color:
                LegalMoves.append((y+i,x-i))
                
            if Board[y + i][x - i] != None:
                break

        for i in range (1,8):
            if x + i < 0 or x + i > 7 or y - i < 0 or y - i > 7:
                break
            
            if Board[y - i][x + i] == None or Board[y - i][x + i].color != self.color:
                LegalMoves.append((y-i,x+i))
                
            if Board[y - i][x + i] != None:
                break

        for i in range (1,8):
            if x - i < 0 or x - i > 7 or y - i < 0 or y - i > 7:
                break
            
            if Board[y - i][x - i] == None or Board[y - i][x - i].color != self.color:
                LegalMoves.append((y-i,x-i))
                
            if Board[y - i][x - i] != None:
                break
        
        return LegalMoves
    
    def getRookLegalMoves(self, pos : tuple, Board : list) -> list:
        """Accesseur retournant la liste des coups légaux d'une tour"""

        y,x = pos
        LegalMoves = []
        
        for i in range(1,8):
            if y + i > 7:
                break
            
            if Board[y + i][x] == None or Board[y + i][x].color != self.color:
                LegalMoves.append((y+i,x))
                
            if Board[y + i][x] != None:
                break
        
        for i in range(1,8):
            if x + i > 7:
                break
            
            if Board[y][x + i] == None or Board[y][x + i].color != self.color:
                    LegalMoves.append((y,x+i))
                    
            if Board[y][x + i] != None:
                break
        
        for i in range(1,8):
            if y - i < 0:
                break
            
            if Board[y - i][x] == None or Board[y - i][x].color != self.color:
                LegalMoves.append((y-i,x))
                
            if Board[y - i][x] != None:
                break
        
        for i in range(1,8):
            if x - i < 0:
                break
            
            if Board[y][x - i] == None or Board[y][x - i].color != self.color:
                LegalMoves.append((y,x-i))
                
            if Board[y][x - i] != None:
                break
        
        return LegalMoves
    
    def getQueenLegalMoves(self, game, pos : tuple) -> list:
        """Accesseur retournant la liste des coups légaux d'une dame"""

        LegalMoves = []
        
        #Addition des LegalMoves d'un faux fou et d'une fausse tour à l'emplacement de la dame
        RookLM = Piece(self.color,"Rook").getLegalMoves(game, pos)
        BishopLM = Piece(self.color,"Bishop").getLegalMoves(game, pos)
        LegalMoves = RookLM + BishopLM
        
        return LegalMoves
    
    def getKingLegalMoves(self, pos : tuple, Board : list) -> list:
        """Accesseur retournant la liste des coups légaux d'un roi"""
        
        y,x = pos
        LegalMoves = []
        
        move = [(0,1),(0,-1),(1,0),(1,1),(1,-1),(-1,0),(-1,1),(-1,-1)]

        for i in move:
            movey,movex = i
            if not (x + movex < 0 or x + movex > 7 or y + movey < 0 or y + movey > 7):
                if Board[y + movey][x + movex] == None or Board[y + movey][x + movex].color != self.color:
                    LegalMoves.append((y + movey, x + movex))
        
        return LegalMoves
    
    def getKnightLegalMoves(self, pos : tuple, Board : list) -> list:
        """Accesseur retournant la liste des coups légaux d'un cavalier"""
        
        y, x = pos
        LegalMoves = []
        
        move = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]

        for i in move:
            movey,movex = i
            targetY, targetX = y + movey, x + movex
            if targetY >= 0 and targetX >= 0 and targetY <= 7 and targetX <= 7:
                if Board[targetY][targetX] == None or Board[targetY][targetX].color != self.color:
                    LegalMoves.append((targetY, targetX))
                
        return LegalMoves
    
    def getPawnLegalMoves(self, pos : tuple, Board : list) -> list:
        """Accesseur retournant la liste des coups légaux d'un pion"""
        
        y, x = pos
        LegalMoves = []
        
        if self.color == "Black":
            moveDirection = 1
        elif self.color == "White":
            moveDirection = -1

        if Board[y + moveDirection][x] == None:
            LegalMoves.append((y + moveDirection, x))
            if ((self.color == "White" and y == 6) or (self.color == "Black" and y == 1)) and Board[y + moveDirection*2][x] == None:
                LegalMoves.append((y + moveDirection*2, x))

        if x < 7 and Board[y + moveDirection][x + 1] !=  None and Board[y + moveDirection][x + 1].color != self.color:
            LegalMoves.append((y + moveDirection, x + 1))
        if x > 0 and Board[y + moveDirection][x - 1] != None and Board[y + moveDirection][x - 1].color != self.color:
            LegalMoves.append((y + moveDirection, x - 1))
        
        return LegalMoves
    
    def isKingInCheck(self, game, Board, move, KingPos) -> bool:
        """Accesseur retournant un booléen indiquant si le roi est en échec si le coup move est joué"""
        
        y, x = KingPos
        moves = [(1,1),(1,-1),(-1,1),(-1,-1)]
        
        for i, j in moves:
            for k in range (1,7):
                
                targetY, targetX = y + k*i, x + k*j
                
                if targetY < 0 or targetX < 0 or targetY > 7 or targetX > 7:
                    break
                
                if Board[targetY][targetX] != None:
                    if Board[targetY][targetX].color != self.color and (Board[targetY][targetX].type == "Bishop" or Board[targetY][targetX].type == "Queen"):
                        return True
                    break
                
        moves = [(1,0),(-1,0),(0,1),(0,-1)]
        
        for i, j in moves:
            for k in range (1,7):
                
                targetY, targetX = y + k*i, x + k*j
                
                if targetY < 0 or targetX < 0 or targetY > 7 or targetX > 7:
                    break
                
                if Board[targetY][targetX] != None:
                    if Board[targetY][targetX].color != self.color and (Board[targetY][targetX].type == "Rook" or Board[targetY][targetX].type == "Queen"):
                        return True
                    break
            
        return False