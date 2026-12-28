# -*- coding: utf-8 -*-
"""Probabilités, partie C : la loi du maximum de deux dés par P(Y ≤ k) = k²/36, puis P(Y = k) = P(Y ≤ k) − P(Y ≤ k − 1)."""
from tuto import *

T = Tuto("proba-maximum", "Le maximum de deux dés : un carré, puis on retire le carré d'avant", lent=True)
TUTO = T

G = [["max"] + [str(j) for j in range(1, 7)]] + [[str(i)] + [str(max(i, j)) for j in range(1, 7)] for i in range(1, 7)]

T.section("Compter directement, c'est piégeux", "Y = le plus grand des deux résultats.")
T.dit("Bonjour ! On lance deux dés équilibrés, et on note Y le plus grand des deux résultats. Si les deux dés donnent le même nombre, c'est ce nombre. Y va de un à six.",
      ecrire("t0", 40, 95, "$Y$ = le plus grand des deux dés.", couleur="rouge", taille=30, d=1.6),
      ecrire("t1", 40, 150, "$Y(\\Omega)=[\\![1,6]\\!]$", taille=30, d=1.2, a=0.6),
      table("g", 820, 110, G, taille=28, entete_ligne=True, a=0.3))
T.dit("Combien de couples ont un maximum égal à quatre ? Il faut un quatre, et rien au-dessus. Le blanc vaut quatre, ou le rouge vaut quatre, ou les deux : il y a des cas, et le couple quatre quatre risque d'être compté deux fois.",
      ecrire("t2", 40, 220, "$Y=4$ : le blanc vaut 4, ou le rouge, ou les deux...", taille=28, d=2.2),
      ecrire("t3", 40, 275, "Risque : compter $(4,4)$ deux fois.", couleur="rouge", taille=28, d=1.6, a=0.6))
T.dit("Il y a une méthode plus sûre : compter d'abord les couples dont le maximum est inférieur ou égal à k.",
      ecrire("t4", 40, 345, "Plus sûr : compter d'abord $(Y\\leq k)$.", couleur="vert", taille=30, d=1.6, cadre="vert"))

T.section("P(Y ≤ k) : un carré", "Le plus grand est ≤ k quand les deux dés sont ≤ k.")
T.fait(efface(garder=["g"]), duree=0.6)
T.dit("Le plus grand des deux est inférieur ou égal à k exactement quand les deux dés sont inférieurs ou égaux à k. Si l'un dépassait k, le plus grand aussi.",
      ecrire("c0", 40, 95, "$Y\\leq k\\iff$ les deux dés sont $\\leq k$.", taille=30, d=1.8))
T.dit("Plus de cas à distinguer : k choix pour le blanc, k choix pour le rouge. Cela fait k fois k, k au carré couples. Dans le tableau, c'est un carré de côté k, en haut à gauche.",
      ecrire("c1", 40, 160, "$\\operatorname{card}(Y\\leq k)=k\\times k=k^2$", taille=30, d=1.8),
      *[cellule("g", i, j, fond="bleu", a=0.4 + 0.03 * (3 * (i - 1) + j)) for i in range(1, 4) for j in range(1, 4)])
T.dit("Par exemple, Y inférieur ou égal à trois : un carré de trois sur trois, neuf couples. La probabilité vaut neuf trente-sixièmes.",
      ecrire("c2", 40, 225, "$\\P(Y\\leq3)=\\dfrac9{36}$", couleur="bleu", taille=32, d=1.4),
      ecrire("c3", 40, 300, "$\\P(Y\\leq k)=\\dfrac{k^2}{36}$", couleur="vert", taille=32, cadre="vert", a=0.6))

T.section("P(Y = k) : on retire le carré d'avant", "P(Y = k) = P(Y ≤ k) − P(Y ≤ k − 1).")
T.dit("Maintenant, Y égale quatre. Prenons le carré de côté quatre, et retirons le carré de côté trois. Il reste une bande en forme de L : ce sont exactement les couples dont le maximum vaut quatre.",
      *[cellule("g", 4, j, fond="orange", a=0.3 + 0.05 * j) for j in range(1, 5)],
      *[cellule("g", i, 4, fond="orange", a=0.55 + 0.05 * i) for i in range(1, 4)])
T.dit("En probabilités : la probabilité que Y égale k, c'est la probabilité que Y soit inférieur ou égal à k, moins celle que Y soit inférieur ou égal à k moins un.",
      formule("p0", 40, 390, r"\P(Y=k)=\P(Y\leq k)-\P(Y\leq k-1)", taille=30, cadre="rouge", a=0.3))
T.dit("Pourquoi a-t-on le droit ? Parce que Y inférieur ou égal à k, c'est Y inférieur ou égal à k moins un, ou bien Y égale k. Deux paquets qui ne se chevauchent pas : leurs probabilités s'additionnent.",
      ecrire("p1", 40, 465, "$(Y\\leq k)=(Y\\leq k-1)\\cup(Y=k)$, sans chevauchement.", taille=26, d=2.2))
T.dit("Pour quatre : seize moins neuf, sept couples. La probabilité vaut sept trente-sixièmes. Compte les cases orange : il y en a bien sept.",
      ecrire("p2", 40, 530, "$\\P(Y=4)=\\dfrac{16-9}{36}=\\dfrac7{36}$", couleur="orange", taille=32, d=1.8))

T.section("La loi du maximum", "P(Y = k) = (2k − 1)/36.")
T.fait(efface(), duree=0.6)
T.dit("En général : k au carré moins k moins un au carré, ça fait deux k moins un. Donc la probabilité que Y égale k vaut deux k moins un sur trente-six.",
      ecrire("l0", 40, 95, "$k^2-(k-1)^2=2k-1$", taille=32, d=1.6),
      ecrire("l1", 40, 165, "$\\P(Y=k)=\\dfrac{2k-1}{36}$", couleur="vert", taille=34, cadre="vert", a=0.6))
T.dit("En trente-sixièmes : un, trois, cinq, sept, neuf, onze. Et le contrôle : la somme des six premiers nombres impairs fait trente-six. Total un.",
      table("L", 40, 260, [["$k$", "1", "2", "3", "4", "5", "6"], ["$36\\,\\P(Y=k)$", "1", "3", "5", "7", "9", "11"]], taille=30, a=0.2),
      ecrire("l2", 40, 400, "$1+3+5+7+9+11=36$ : total 1.", couleur="vert", taille=28, d=1.8, a=0.6))
T.dit("Retiens la méthode : pour un maximum, on calcule d'abord la probabilité d'être inférieur ou égal à k, puis on retire. Pour un minimum, on fait pareil avec supérieur ou égal à k.",
      ecrire("l3", 40, 470, "Maximum : $\\P(Y\\leq k)$ d'abord. Minimum : $\\P(Y\\geq k)$ d'abord.", couleur="rouge", taille=26, d=2.4))

T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Le maximum est inférieur ou égal à k quand les deux dés le sont : k au carré couples.", ecrire("rz1", 60, 175, "1. $Y\\leq k$ : les deux dés $\\leq k$, donc $k^2$ couples.", taille=30, d=1.6))
T.dit("Pour Y égale k, on retire le carré d'avant.", ecrire("rz2", 60, 255, "2. $\\P(Y=k)=\\P(Y\\leq k)-\\P(Y\\leq k-1)$.", taille=30, d=1.6))
T.dit("Pour deux dés : deux k moins un sur trente-six.", ecrire("rz3", 60, 335, "3. Deux dés : $\\P(Y=k)=\\dfrac{2k-1}{36}$.", taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
