# -*- coding: utf-8 -*-
"""Probabilités, partie C : la loi d'une variable aléatoire (gain à pile ou face), tableau, bâtons, somme égale à 1, P(X ∈ A)."""
from tuto import *

T = Tuto("proba-loi", "La loi d'une variable aléatoire", lent=True)
TUTO = T

T.section("Un jeu de pile ou face", "Pile : on gagne 1 €. Face : on perd 2 €. Deux lancers.")
T.dit("Bonjour ! Un joueur lance deux fois une pièce équilibrée. À chaque lancer, s'il obtient Pile, il gagne un euro. S'il obtient Face, il perd deux euros. On note X son gain total.",
      ecrire("t0", 40, 95, "Pile : $+1$ €.  Face : $-2$ €.  $X$ = gain total.", couleur="rouge", taille=30, d=2.0))
T.dit("Première étape : les valeurs possibles. Pile pile : un plus un, deux euros. Pile face ou face pile : un moins deux, moins un euro. Face face : moins quatre euros.",
      ecrire("t1", 40, 160, "$PP\\to2$", taille=30, d=0.8),
      ecrire("t2", 40, 215, "$PF,\\ FP\\to-1$", taille=30, d=1.0, a=0.4),
      ecrire("t3", 40, 270, "$FF\\to-4$", taille=30, d=0.8, a=0.75))
T.dit("Donc X de oméga égale moins quatre, moins un, deux.",
      ecrire("t4", 40, 340, "$X(\\Omega)=\\{-4,-1,2\\}$", couleur="vert", taille=32, d=1.4))
T.dit("Deuxième étape : la probabilité de chaque valeur. Les quatre issues sont équiprobables, chacune un quart. Moins quatre vient d'une seule issue : un quart. Moins un vient de deux issues : un demi. Deux vient d'une issue : un quart.",
      ecrire("t5", 40, 410, "$\\P(X=-4)=\\dfrac14$,  $\\P(X=-1)=\\dfrac24=\\dfrac12$,  $\\P(X=2)=\\dfrac14$", taille=28, d=3.0))

T.section("Le tableau et les bâtons", "Donner la loi : les valeurs et leurs probabilités.")
T.fait(efface(), duree=0.6)
T.dit("On range tout dans un tableau à deux lignes : en haut les valeurs, en bas leurs probabilités. Ce tableau, c'est la loi de X.",
      table("L", 60, 110, [["$x$", "$-4$", "$-1$", "$2$"], ["$\\P(X=x)$", "$\\dfrac14$", "$\\dfrac12$", "$\\dfrac14$"]], taille=34, a=0.3),
      ecrire("t6", 40, 280, "La loi de $X$ : chaque valeur avec sa probabilité.", couleur="vert", taille=28, d=1.8, a=0.6))
T.dit("On peut aussi la dessiner. Au-dessus de chaque valeur, un bâton dont la hauteur est la probabilité. Le bâton du milieu est deux fois plus haut : moins un est deux fois plus probable.",
      trait("ax", 820, 450, 1240, 450, couleur="noir", epaisseur=2.5),
      ecrire("v1", 860, 465, "$-4$", taille=26, a=0.1), ecrire("v2", 1005, 465, "$-1$", taille=26, a=0.15), ecrire("v3", 1170, 465, "$2$", taille=26, a=0.2),
      trait("b1", 880, 450, 880, 330, couleur="bleu", epaisseur=10, a=0.3),
      trait("b2", 1025, 450, 1025, 210, couleur="bleu", epaisseur=10, a=0.45),
      trait("b3", 1180, 450, 1180, 330, couleur="bleu", epaisseur=10, a=0.6),
      ecrire("h1", 900, 285, "$\\dfrac14$", taille=30, a=0.65), ecrire("h2", 1045, 165, "$\\dfrac12$", taille=30, a=0.7), ecrire("h3", 1200, 285, "$\\dfrac14$", taille=30, a=0.75))
T.dit("Une fois la loi connue, on peut oublier les issues : tout ce qu'on veut savoir sur le gain est dans ce tableau.",
      ecrire("t7", 40, 350, "Avec la loi, on n'a plus besoin des issues.", taille=28, d=1.8))

T.section("Pourquoi la somme fait 1", "Les paquets (X = x) forment un système complet.")
T.fait(efface(), duree=0.6)
T.dit("Additionnons la ligne du bas : un quart, plus un demi, plus un quart, ça fait un. Ce n'est pas un hasard.",
      ecrire("s0", 40, 95, "$\\dfrac14+\\dfrac12+\\dfrac14=1$", taille=34, d=1.6))
T.dit("Chaque issue a été rangée dans un paquet, et dans un seul : face face dans moins quatre, pile face et face pile dans moins un, pile pile dans deux. En additionnant les paquets, on retrouve toutes les issues, sans en oublier et sans en compter deux fois.",
      ecrire("s1", 40, 175, "Chaque issue dans un paquet, et un seul.", taille=30, d=1.8),
      ecrire("s2", 40, 235, "Paquets réunis = $\\Omega$, donc total $=\\P(\\Omega)=1$.", couleur="vert", taille=30, d=2.2, a=0.5))
T.dit("C'est ton meilleur contrôle. Si la ligne du bas ne fait pas un, c'est qu'il manque une valeur, ou qu'une issue a été comptée deux fois.",
      ecrire("s3", 40, 315, "Total $\\neq1$ : une valeur oubliée ou une issue comptée deux fois.", couleur="rouge", taille=28, d=2.4, cadre="rouge"))

T.section("Calculer P(X ∈ A)", "On additionne les probabilités des valeurs qui conviennent.")
T.fait(efface(), duree=0.6)
T.dit("Avec la loi, on répond à toutes les questions. Quelle est la probabilité que le joueur gagne de l'argent ? Il faut X strictement positif : seule la valeur deux convient. Un quart.",
      ecrire("p0", 40, 95, "$\\P(X\\gt 0)=\\P(X=2)=\\dfrac14$", taille=32, d=1.8))
T.dit("Et la probabilité de perdre au moins un euro ? X inférieur ou égal à moins un : les valeurs moins quatre et moins un. On additionne : un quart plus un demi, trois quarts.",
      ecrire("p1", 40, 175, "$\\P(X\\leq-1)=\\P(X=-4)+\\P(X=-1)=\\dfrac14+\\dfrac12=\\dfrac34$", taille=30, d=2.6))
T.dit("Pourquoi additionner ? Parce que X inférieur ou égal à moins un, c'est le paquet moins quatre réuni avec le paquet moins un, et ces paquets ne se chevauchent pas.",
      ecrire("p2", 40, 255, "$(X\\leq-1)=(X=-4)\\cup(X=-1)$, sans chevauchement.", couleur="vert", taille=28, d=2.2))

T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("La loi de X : les valeurs possibles, et la probabilité de chacune.", ecrire("rz1", 60, 175, "1. La loi : les valeurs, et la probabilité de chacune.", taille=30, d=1.6))
T.dit("On la présente dans un tableau, ou avec des bâtons.", ecrire("rz2", 60, 255, "2. Un tableau à deux lignes, ou des bâtons.", taille=30, d=1.6))
T.dit("La somme des probabilités fait toujours un : c'est le contrôle.", ecrire("rz3", 60, 335, "3. La somme fait toujours 1 : c'est le contrôle.", taille=30, d=1.6))
T.dit("Pour X dans A, on additionne les probabilités des valeurs de A.", ecrire("rz4", 60, 415, "4. Pour $\\P(X\\in A)$ : on additionne.", taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
