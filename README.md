# Chess

Jeu d'échecs à deux joueurs en **Python**, avec une interface graphique réalisée avec **pygame**.

> **Projet de classe, incomplet.** Ce dépôt n'a été créé que pour archiver le projet dans mon portfolio. Il fonctionne pour des parties simples, mais plusieurs règles sont absentes ou partielles (détaillées plus bas).

---

## Contexte

Ce projet a été réalisé dans le cadre d'un cours de programmation en terminal. La consigne : **concevoir un jeu en n'utilisant que les bases de la programmation orientée objet** vues en cours, c'est-à-dire des classes, des attributs et des méthodes. L'**héritage** et le **polymorphisme** n'avaient pas encore été abordés : c'est pourquoi les pièces sont toutes représentées par une seule classe, et non par une classe par type de pièce.

## Fonctionnalités

- Échiquier 8×8 affiché dans une fenêtre de 800×800 pixels.
- Deux joueurs sur le même ordinateur, les blancs commencent, le trait alterne à chaque coup.
- Sélection d'une pièce à la souris : les **coups possibles s'affichent sous forme de points**.
- Déplacements des six types de pièces, captures, avance de deux cases du pion depuis sa position de départ.
- Une pièce ne peut pas être déplacée si ce coup expose son roi à un échec par une **dame, une tour ou un fou** adverse (clouages compris).
- Détection de fin de partie (**mat** ou **pat**), annoncée dans la console.

### Non implémenté
- Le **roque** et la **prise en passant**.
- La **promotion** du pion.
- Les autres règles de nulle (répétition, règle des 50 coups, matériel insuffisant).
- Un écran de fin de partie : la partie n'est pas bloquée après un mat, le résultat s'affiche seulement dans la console.
- Un menu, un mode contre l'ordinateur, l'annulation d'un coup.

## Lancer le jeu

Prérequis : Python 3 (développé avec Python 3.11) et pygame.

```bash
pip install pygame
python Main.py
```

> Lance la commande **depuis la racine du projet** : les images sont chargées avec des chemins relatifs (`Assets/IMG/...`).

**Contrôles**
- Clic sur une de tes pièces : affiche ses coups possibles.
- Clic sur une case marquée d'un point : joue le coup.
- Clic sur une autre de tes pièces : change la sélection.

## Structure du projet

```
Chess/
├── Main.py            # Fenêtre pygame, boucle principale, gestion des clics et application des coups
├── Class/
│   ├── Game.py        # État de la partie : plateau (liste de listes), trait, positions des rois, fin de partie
│   ├── Piece.py       # Une pièce (couleur + type) et toutes les règles de déplacement
│   └── Element.py     # Petit utilitaire d'affichage d'une image à l'écran
└── Assets/IMG/        # Image de l'échiquier, pièces, point d'indication des coups
```

### Comment sont calculés les coups

1. `Piece.getLegalMoves` calcule d'abord les coups « bruts » de la pièce selon son type (une méthode par type).
2. Pour chaque coup, elle **simule le coup sur une copie du plateau** (`copy.deepcopy`) et vérifie avec `isKingInCheck` que son propre roi n'est pas en échec ensuite.
3. Seuls les coups qui passent ce test sont conservés.

La dame est calculée en additionnant les coups d'une tour fictive et d'un fou fictif placés sur sa case.

## Ce que ce projet m'a permis de pratiquer

- **Modéliser un jeu avec des objets** : partie, pièce, élément d'affichage, plateau représenté par une matrice.
- **Algorithmique des déplacements** : déplacements en ligne, en diagonale, en « L », limites du plateau, obstacles, captures.
- **Valider un coup par simulation** sur une copie du plateau.
- **pygame** : boucle d'événements, affichage d'images, gestion de la souris.
- **Organiser le code en modules** (`Main`, `Game`, `Piece`, `Element`).

## Limites connues (et pistes d'amélioration)

Je n'ai pas relu ce code en détail : cette liste vient d'une analyse faite après coup, avec des tests sur des positions précises.

**Règles du jeu**
- **La détection d'échec est incomplète** : elle ne prend en compte que les dames, tours et fous. Elle ignore les **cavaliers**, les **pions** et le **roi adverse**. Conséquences : on peut ignorer un échec donné par un cavalier ou un pion, déplacer son roi sur une case attaquée par un cavalier ou un pion, rapprocher les deux rois l'un de l'autre, et un roi peut même être **capturé**.
- Cette détection ne regarde que les **6 premières cases** dans chaque direction : un échec à distance maximale (par exemple une tour d'un bout de la colonne et le roi à l'autre bout) n'est pas vu.
- **Pas de promotion** : un pion arrivé au bout de l'échiquier reste un pion. Pour un pion blanc, ses coups « repartent » de l'autre côté du plateau ; pour un pion noir, le programme **plante** (`IndexError`).
- Après un mat ou un pat, le jeu continue : le résultat n'est qu'un message dans la console.

**Conception orientée objet**
- Une seule classe `Piece` : le comportement dépend d'un **type stocké dans une chaîne** (`"Bishop"`, `"Rook"`…), avec une série de `if`. Avec l'héritage et le polymorphisme, chaque type aurait sa classe (`Pawn`, `Rook`…) redéfinissant ses propres déplacements.
- Les couleurs et types sous forme de **chaînes de caractères** sont sensibles aux fautes de frappe ; des constantes ou des énumérations seraient plus sûres.
- Le code des fous et des tours **répète quatre fois** la même boucle, une par direction : une seule méthode paramétrée par la direction suffirait.
- **Imports circulaires** entre `Game.py` et `Piece.py`, et usage d'imports `from ... import *` partout.
- La logique du jeu (application d'un coup, mise à jour de la position des rois) se trouve dans `Main.py` au lieu de `Game`, ce qui mélange règles et affichage.
- Restes de développement : un `print` de débogage affiché à chaque coup, un attribut inutilisé (`Turn_Num`), et une documentation de `isFinish` qui ne correspond pas à son comportement réel (elle annonce des valeurs de retour, mais la méthode ne retourne que `None`).

**Interface**
- Toutes les images sont **rechargées depuis le disque à chaque image affichée**, et la boucle est ralentie par un `time.sleep(0.2)` (environ 5 images par seconde) : charger les images une seule fois suffirait.

**Dépôt**
- Dossier `Assets` en double (`Assets/Assets/IMG`), fichiers `__pycache__` versionnés, images en doublon (`*_Piece.png` et `*_Pawn.png`), pas de `requirements.txt`, pas de tests.

**Pistes pour la suite** : une classe de base `Piece` avec une sous-classe par type, une fonction unique « cette case est-elle attaquée ? » pour la détection d'échec, une classe `Board` séparée de l'affichage, l'ajout du roque, de la prise en passant et de la promotion, un vrai écran de fin de partie, et des tests automatisés.
