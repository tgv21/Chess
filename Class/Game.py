from Class.Piece import *

class Game:
    """Permet de créer une partie d'échec et de contenir tout ses paramètres"""
    
    def __init__(self) -> None:
        """Constructeur permettant la création d'une partie"""
        
        self.Turn_Color = "White"
        self.Turn_Num = 1
        self.KingsPos = ((7,4),(0,4))
        
        #Création de la matrice d'échiquier
        self.Board = [
            [Piece("Black", "Rook"), Piece("Black", "Knight"), Piece("Black", "Bishop"), Piece("Black", "Queen"), Piece("Black", "King"), Piece("Black", "Bishop"), Piece("Black", "Knight"), Piece("Black", "Rook")],
            [Piece("Black", "Pawn"), Piece("Black", "Pawn"), Piece("Black", "Pawn"), Piece("Black", "Pawn"), Piece("Black", "Pawn"), Piece("Black", "Pawn"), Piece("Black", "Pawn"), Piece("Black", "Pawn")],
            [None] * 8,
            [None] * 8,
            [None] * 8,
            [None] * 8,
            [Piece("White", "Pawn"), Piece("White", "Pawn"), Piece("White", "Pawn"), Piece("White", "Pawn"), Piece("White", "Pawn"), Piece("White", "Pawn"), Piece("White", "Pawn"), Piece("White", "Pawn")],
            [Piece("White", "Rook"), Piece("White", "Knight"), Piece("White", "Bishop"), Piece("White", "Queen"), Piece("White", "King"), Piece("White", "Bishop"), Piece("White", "Knight"), Piece("White", "Rook")]
        ]

    def SwitchTurn(self) -> None:
        """Opérateur permettant de donner le trait à l'autre couleur (le trait aux échecs = le tour de jouer)"""
        
        if self.Turn_Color == "White":
            self.Turn_Color = "Black"
        else:
            self.Turn_Color = "White"
            
    def isFinish(self):
        """Accesseur retournant None si la partie n'est pas finie, ou 1 si la partie est un PAT, ou 2 si la partie est gagnée par la personne dont c'est le tour"""
        Check = False
        if self.Turn_Color == "White":
            _, KingPos = self.KingsPos
        else:
            KingPos, _ = self.KingsPos
        
        for i in range (0, len(self.Board)):
            row = self.Board[i]
            for j in range (0, len(row)):
                piece = row[j]
                if piece != None and piece.color != self.Turn_Color and len(piece.getLegalMoves(self,(i,j))) > 0:
                    print(piece)
                    return None
                if piece != None and KingPos in piece.getLegalMoves(self,(i,j)):
                    Check = True
        
        if Check == True:
            print(f"The {self.Turn_Color} player won !")
        else:
            print(f"It's a pat ! Tie !")