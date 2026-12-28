# -*- coding: utf-8 -*-
"""Probabilités, partie C : la loi de la somme de deux dés, par le tableau à double entrée ; pourquoi 7 ; P(4 ≤ X ≤ 7) ; les sommes ne sont pas équiprobables."""
from tuto import *

T = Tuto("proba-somme-des", "La somme de deux dés : pourquoi 7 sort le plus souvent", lent=True)
TUTO = T

G = [["+"] + [str(j) for j in range(1, 7)]] + [[str(i)] + [str(i + j) for j in range(1, 7)] for i in range(1, 7)]

T.section("Le tableau des 36 couples", "Dé blanc en ligne, dé rouge en colonne, la somme dans chaque case.")
T.dit("Bonjour ! On lance deux dés équilibrés, un blanc et un rouge, et on note X la somme. Il y a trente-six couples, tous de même probabilité, et X va de deux à douze.",
      ecrire("t0", 40, 95, "Deux dés : 36 couples équiprobables.", couleur="rouge", taille=30, d=1.8),
      ecrire("t1", 40, 150, "$X$ = somme, $X(\\Omega)=[\\![2,12]\\!]$.", taille=30, d=1.6, a=0.5))
T.dit("Pour ne rien oublier, on fait un tableau. Le dé blanc en ligne, le dé rouge en colonne, et dans chaque case, la somme.",
      table("g", 820, 110, G, taille=28, entete_ligne=True, a=0.2))
T.dit("Regarde : une même somme se lit en diagonale. Le deux n'apparaît qu'une fois, dans le coin. Le sept occupe toute la grande diagonale : six cases.",
      cellule("g", 1, 1, fond="orange", a=0.2),
      *[cellule("g", i, 7 - i, fond="jaune", a=0.4 + 0.06 * i) for i in range(1, 7)])
T.dit("Pour avoir la probabilité d'une somme, on compte ses cases et on divise par trente-six. Par exemple, la somme quatre occupe trois cases : un trois, deux deux, trois un. Trois trente-sixièmes.",
      *[cellule("g", i, 4 - i, fond="vert", a=0.3 + 0.08 * i) for i in range(1, 4)],
      ecrire("t2", 40, 230, "$(X=4)=\\{(1,3),(2,2),(3,1)\\}$", taille=30, d=1.8),
      ecrire("t3", 40, 290, "$\\P(X=4)=\\dfrac3{36}$", couleur="vert", taille=32, a=0.7))

T.section("Pourquoi 7 est la somme la plus fréquente", "Pour faire 7, le premier dé peut donner n'importe quoi.")
T.dit("Pourquoi le sept a-t-il le plus de cases ? Pour faire sept, le dé blanc peut donner n'importe quoi : un, deux, jusqu'à six. Le rouge n'a qu'à donner sept moins ce nombre, et c'est toujours possible.",
      ecrire("w0", 40, 370, "Pour 7 : blanc quelconque, rouge $=7-$blanc.", taille=28, d=2.0))
T.dit("Pour faire deux, au contraire, il faut un et un : un seul couple. Plus on s'éloigne de sept, plus le dé blanc est coincé, et moins il y a de cases.",
      ecrire("w1", 40, 430, "Pour 2 : seulement $(1,1)$.", taille=28, d=1.4),
      ecrire("w2", 40, 490, "Loin de 7 : moins de cases.", couleur="rouge", taille=28, d=1.4, a=0.6))

T.section("La loi de X", "On compte les cases de chaque diagonale.")
T.fait(efface(), duree=0.6)
T.dit("En comptant chaque diagonale, on obtient la loi. En trente-sixièmes : un, deux, trois, quatre, cinq, six pour les sommes de deux à sept, puis cinq, quatre, trois, deux, un jusqu'à douze.",
      table("L", 40, 110, [["$i$", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"], ["$36\\,\\P(X=i)$", "1", "2", "3", "4", "5", "6", "5", "4", "3", "2", "1"]], taille=28, a=0.2))
T.dit("En bâtons, ça monte jusqu'à sept, puis ça redescend, comme un toit.",
      trait("ax", 120, 470, 760, 470, couleur="noir", epaisseur=2.5),
      *[trait(f"b{i}", 140 + 58 * (i - 2), 470, 140 + 58 * (i - 2), 470 - 30 * (6 - abs(i - 7)), couleur="bleu", epaisseur=9, a=0.1 + 0.05 * (i - 2)) for i in range(2, 13)],
      *[ecrire(f"n{i}", 130 + 58 * (i - 2) - (6 if i >= 10 else 0), 480, str(i), taille=22, a=0.1 + 0.05 * (i - 2)) for i in range(2, 13)])
T.dit("Contrôle : un plus deux plus trois, et cetera, jusqu'à un, ça fait trente-six. La somme des probabilités fait bien un.",
      ecrire("c0", 40, 540, "$1+2+3+4+5+6+5+4+3+2+1=36$ : total 1.", couleur="vert", taille=28, d=2.0))

T.section("Utiliser la loi", "P(4 ≤ X ≤ 7) ; et un piège à éviter.")
T.fait(efface(), duree=0.6)
T.dit("Quelle est la probabilité que la somme soit entre quatre et sept ? On additionne : trois, plus quatre, plus cinq, plus six, dix-huit trente-sixièmes, c'est un demi.",
      ecrire("u0", 40, 95, "$\\P(4\\leq X\\leq7)=\\dfrac{3+4+5+6}{36}=\\dfrac{18}{36}=\\dfrac12$", taille=32, d=2.4))
T.dit("Et un piège à éviter. Les trente-six couples sont équiprobables, mais les onze sommes ne le sont pas. Écrire que la probabilité de sept vaut un onzième est faux.",
      ecrire("u1", 40, 195, "$\\P(X=7)\\neq\\dfrac1{11}$ : les sommes ne sont pas équiprobables.", couleur="rouge", taille=28, d=2.4, cadre="rouge"))
T.dit("On ne fait favorables sur possibles qu'avec des issues équiprobables, ici les couples. La bonne réponse est six sur trente-six, un sixième.",
      ecrire("u2", 40, 285, "$\\P(X=7)=\\dfrac6{36}=\\dfrac16$", couleur="vert", taille=32, d=1.6))

T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Pour deux dés, on fait le tableau des trente-six couples.", ecrire("rz1", 60, 175, "1. Deux dés : le tableau des 36 couples.", taille=30, d=1.6))
T.dit("Chaque somme se lit sur une diagonale : on compte ses cases.", ecrire("rz2", 60, 255, "2. Une somme = une diagonale : on compte ses cases.", taille=30, d=1.6))
T.dit("Sept est la somme la plus probable, un sixième.", ecrire("rz3", 60, 335, "3. 7 est la plus probable : $\\dfrac16$.", taille=30, d=1.6))
T.dit("Les sommes ne sont pas équiprobables : on compte toujours les couples.", ecrire("rz4", 60, 415, "4. On compte les couples, pas les sommes.", taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
