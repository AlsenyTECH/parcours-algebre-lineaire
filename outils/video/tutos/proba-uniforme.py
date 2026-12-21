# -*- coding: utf-8 -*-
"""Probabilités, étape 5 : construire une probabilité sur un univers fini, la probabilité uniforme (V-5), C-94."""
from tuto import *

T = Tuto("proba-uniforme", "Construire une probabilité, la probabilité uniforme")
TUTO = T

# ─── Introduction ───────────────────────────────────────────────────────────
T.section("Une question pour commencer", "Une probabilité est fixée par les probabilités des issues.")
T.dit("Bonjour ! On lance un dé. Comment calculer la probabilité d'obtenir un nombre pair, si le dé n'est pas équilibré ?",
      ecrire("q", 40, 95, "On lance un dé : $\\Omega=[\\![1,6]\\!]$.", taille=36, d=1.6))
T.dit("Notons p un, p deux, jusqu'à p six, les probabilités de chaque face.",
      table("tp", 60, 160, [["$k$", "1", "2", "3", "4", "5", "6"], ["$\\P(\\{k\\})$", "$p_1$", "$p_2$", "$p_3$", "$p_4$", "$p_5$", "$p_6$"]],
            taille=28, entete_ligne=True))
T.dit("L'événement « obtenir un nombre pair », c'est l'ensemble 2, 4, 6. C'est la réunion de trois événements élémentaires, deux à deux incompatibles.",
      ecrire("e1", 40, 270, "$\\{2,4,6\\}=\\{2\\}\\cup\\{4\\}\\cup\\{6\\}$, incompatibles deux à deux.", d=2.4),
      cellule("tp", 1, 2, fond="jaune", a=0.4), cellule("tp", 1, 4, fond="jaune", a=0.5), cellule("tp", 1, 6, fond="jaune", a=0.6))
T.dit("Donc sa probabilité est la somme : p deux, plus p quatre, plus p six.",
      ecrire("e2", 40, 330, "Donc  $\\P(\\{2,4,6\\})=p_2+p_4+p_6$.", d=1.6))
T.dit("C'est vrai pour n'importe quel événement : il suffit de connaître la probabilité de chaque issue, et on additionne.",
      ecrire("e3", 40, 400, "Il suffit de connaître la probabilité de chaque issue.", couleur="vert", d=2.0))

# ─── Construire une probabilité ────────────────────────────────────────────
T.section("Construire une probabilité", "Des nombres positifs, de somme 1 : une seule probabilité.")
T.fait(efface(), duree=0.6)
T.dit("Mais ces nombres ne sont pas quelconques. Chacun est positif, par la première règle des probabilités.",
      ecrire("c0", 40, 95, "Des nombres $p_1,\\dots,p_n$ conviennent si et seulement si :", taille=34, d=2.0),
      ecrire("c1", 80, 160, "$p_i\\geq0$ pour tout $i$", d=1.0, a=0.6))
T.dit("Et leur somme vaut 1, car les événements élémentaires forment un système complet : à chaque lancer, une et une seule face sort.",
      ecrire("c2", 80, 215, "$p_1+p_2+\\dots+p_n=1$", d=1.2, a=0.2))
T.dit("Inversement, si on se donne des nombres positifs de somme 1, il existe une et une seule probabilité qui donne ces valeurs aux issues : pour un événement A, on additionne les p i des issues qui sont dans A.",
      ecrire("c3", 40, 290, "Alors il existe une unique probabilité telle que $\\P(\\{\\omega_i\\})=p_i$ :", d=2.2),
      formule("c4", 80, 345, r"\P(A)=\sum_{\omega_i\in A}p_i", taille=34, cadre="rouge", a=0.5))

# ─── C-94 ───────────────────────────────────────────────────────────────────
T.section("Un dé truqué : l'exercice C-94", "« Proportionnel à » : une constante λ, puis la somme égale à 1.")
T.fait(efface(), duree=0.6)
T.dit("Exemple : l'exercice C quatre-vingt-quatorze. Un dé est truqué de sorte que la probabilité d'une face soit proportionnelle à son numéro. Quelle est la probabilité d'obtenir 6 ?",
      ecrire("x0", 40, 95, "C-94 : $\\P(\\{k\\})$ proportionnelle à $k$. Que vaut $\\P(\\{6\\})$ ?", couleur="rouge", taille=34, d=2.2))
T.dit("Proportionnelle au numéro, ça veut dire : il existe un nombre lambda tel que la probabilité de la face k soit lambda fois k.",
      ecrire("x1", 40, 160, "Il existe $\\lambda$ tel que  $\\P(\\{k\\})=\\lambda k$  pour tout $k$.", d=2.0),
      table("tx", 820, 150, [["$k$", "1", "2", "3", "4", "5", "6"], ["$\\P(\\{k\\})$", "$\\lambda$", "$2\\lambda$", "$3\\lambda$", "$4\\lambda$", "$5\\lambda$", "$6\\lambda$"]],
            taille=26, entete_ligne=True, a=0.5))
T.dit("Pour trouver lambda, on écrit que la somme des six probabilités vaut 1.",
      ecrire("x2", 40, 225, "La somme vaut 1 :", d=0.8),
      formule("x3", 60, 275, r"\lambda(1+2+3+4+5+6)=1\iff 21\lambda=1\iff\lambda=\tfrac1{21}", taille=30, d=1.8, a=0.3))
T.dit("Lambda vaut un vingt-et-unième. Tous les nombres lambda k sont positifs : on a bien une probabilité.",
      ecrire("x4", 40, 335, "Les $\\lambda k$ sont positifs : c'est bien une probabilité.", couleur="vert", d=1.8))
T.dit("Donc la probabilité d'obtenir 6 est six vingt-et-unièmes, c'est-à-dire deux septièmes.",
      ecrire("x5", 40, 395, "$\\P(\\{6\\})=6\\lambda=\\dfrac{6}{21}=\\dfrac27$", cadre="rouge", taille=36, a=0.3),
      cellule("tx", 1, 6, fond="jaune", a=0.3))
T.dit("C'est plus qu'un sixième : normal, ce dé favorise les grands numéros. Et attention, l'erreur classique, c'est de répondre un sixième, en faisant « cas favorables sur cas possibles » avec un dé truqué.",
      ecrire("x6", 40, 480, "Erreur classique : répondre $\\frac16$ avec un dé truqué.", couleur="rouge", taille=30, d=2.0, a=0.45))
T.pause("Avec ce dé truqué, calcule la probabilité d'obtenir un nombre pair.", secondes=8)
T.dit("Correction : deux lambda, plus quatre lambda, plus six lambda, soit douze vingt-et-unièmes, c'est-à-dire quatre septièmes.",
      ecrire("x7", 760, 330, "$\\P(\\{2,4,6\\})=\\dfrac{2+4+6}{21}=\\dfrac47$", couleur="vert", d=2.0))

# ─── La probabilité uniforme ───────────────────────────────────────────────
T.section("La probabilité uniforme", "Uniforme : toutes les issues ont la même probabilité.")
T.fait(efface(), duree=0.6)
T.dit("Cas particulier très important : la probabilité uniforme. Elle donne la même probabilité à toutes les issues. On dit que les issues sont équiprobables.",
      ecrire("u0", 40, 95, "Probabilité uniforme : toutes les issues ont la même probabilité.", couleur="rouge", taille=34, d=2.4))
T.dit("Démontrons qu'il y en a une seule, et calculons-la. Soit oméga un univers à n issues, et P une probabilité uniforme.",
      ecrire("u1", 40, 160, "Soit $\\Omega=\\{\\omega_1,\\dots,\\omega_n\\}$ et $\\P$ uniforme : $\\P(\\{\\omega_i\\})=p$ pour tout $i$.", d=2.6))
T.dit("Les événements élémentaires forment un système complet, donc la somme des n probabilités vaut 1 : n fois p égale 1, donc p égale un sur n.",
      ecrire("u2", 40, 220, "Système complet : $\\displaystyle\\sum_{i=1}^n\\P(\\{\\omega_i\\})=1$, donc $np=1$ et $p=\\dfrac1n$.", d=2.6))
T.dit("La valeur de p est imposée : il y a donc au plus une probabilité uniforme. Et un sur n est positif, de somme 1 : elle existe.",
      ecrire("u3", 40, 290, "$p$ est imposé : unicité.  $\\frac1n\\geq0$ et de somme 1 : existence.", couleur="vert", d=2.4))
T.dit("Pour un événement A, on additionne un sur n autant de fois qu'il y a d'issues dans A : on obtient cardinal de A sur cardinal de oméga.",
      formule("u4", 60, 360, r"\P(A)=\displaystyle\sum_{\omega_i\in A}\frac1n=\frac{\operatorname{card}(A)}{\operatorname{card}(\Omega)}", taille=32, d=1.8))
T.dit("C'est la fameuse formule : nombre de cas favorables, sur nombre de cas possibles.",
      ecrire("u5", 40, 460, "« nombre de cas favorables sur nombre de cas possibles »", cadre="rouge", taille=32, a=0.2))

# ─── Quand l'utiliser ──────────────────────────────────────────────────────
G = [["", "1", "2", "3", "4", "5", "6"]] + [[str(i)] + [str(i + j) for j in range(1, 7)] for i in range(1, 7)]
T.section("Quand a-t-on le droit ?", "Seulement si les issues sont équiprobables : il faut le justifier.")
T.fait(efface(), duree=0.6)
T.dit("Attention : cette formule n'est valable que si les issues sont équiprobables, et il faut le justifier par l'énoncé : dé équilibré, tirage au hasard, boules indiscernables au toucher.",
      ecrire("w0", 40, 95, "Justifier : « dé équilibré », « au hasard », « indiscernables ».", couleur="rouge", taille=32, d=2.4))
T.dit("Exemple : on lance deux dés équilibrés et on fait la somme. Les sommes possibles vont de 2 à 12 : onze valeurs. Est-ce que la somme 2 a une chance sur onze ?",
      ecrire("w1", 40, 150, "Deux dés : la somme vaut 2, 3, …, 12.", d=1.6),
      ecrire("w1b", 40, 195, "A-t-on $\\P(\\text{somme}=2)=\\frac1{11}$ ?", d=1.4, a=0.5))
T.dit("Non ! Les onze sommes ne sont pas équiprobables. Le bon univers, ce sont les trente-six couples : premier dé, second dé. Eux sont équiprobables.",
      table("g", 760, 140, G, taille=24, entete_ligne=True, a=0.3),
      ecrire("w2", 40, 250, "Les 36 couples sont équiprobables.", couleur="vert", d=2.2, a=0.4))
T.dit("La somme 2 n'est obtenue que par un seul couple : un, un. Sa probabilité est un trente-sixième.",
      cellule("g", 1, 1, fond="orange", a=0.2),
      ecrire("w3", 40, 310, "$\\P(\\text{somme}=2)=\\dfrac1{36}$", taille=32, d=1.4, a=0.3))
T.dit("La somme 7 est obtenue par six couples, toute la diagonale. Sa probabilité est six trente-sixièmes, soit un sixième : six fois plus que la somme 2.",
      *[cellule("g", i, 7 - i, fond="jaune", a=0.15 + 0.08 * i) for i in range(1, 7)],
      ecrire("w4", 40, 370, "$\\P(\\text{somme}=7)=\\dfrac6{36}=\\dfrac16$", taille=32, d=1.6, a=0.6))
T.note("Même si les dés se ressemblent, on les numérote : premier dé, second dé.")
T.dit("Même si les deux dés ont la même couleur, on les numérote dans sa tête, et on travaille avec des couples : c'est là que les issues sont équiprobables.")
T.pause("Avec deux dés équilibrés, calcule la probabilité que la somme fasse 4.", secondes=8)
T.dit("Correction : trois couples donnent 4 : un trois, deux deux, trois un. La probabilité est trois trente-sixièmes, soit un douzième.",
      cellule("g", 1, 3, fond="vert", a=0.2), cellule("g", 2, 2, fond="vert", a=0.3), cellule("g", 3, 1, fond="vert", a=0.4),
      ecrire("w5", 40, 440, "$\\P(\\text{somme}=4)=\\dfrac3{36}=\\dfrac1{12}$", couleur="vert", taille=32, d=1.6, a=0.5))

# ─── Bilan ─────────────────────────────────────────────────────────────────
T.section("Bilan", "Positifs, de somme 1 ; uniforme : favorables sur possibles, si c'est justifié.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons.", ecrire("b0", 40, 95, "À retenir", couleur="rouge", taille=38, gras=True, souligne=True))
T.dit("Sur un univers fini, une probabilité est fixée par les probabilités des issues : des nombres positifs, de somme 1.",
      ecrire("b1", 60, 160, "Les $p_i=\\P(\\{\\omega_i\\})$ : positifs, de somme 1. Puis $\\P(A)=\\sum_{\\omega_i\\in A}p_i$.", d=2.4))
T.dit("Avec un dé truqué, on écrit la forme des probabilités, puis on utilise la somme égale à 1.",
      ecrire("b2", 60, 220, "Dé truqué : la forme donnée ($\\lambda k$), puis somme égale à 1.", d=2.0))
T.dit("La probabilité uniforme : cardinal de A sur cardinal de oméga, uniquement si on a justifié que les issues sont équiprobables.",
      ecrire("b3", 60, 285, "Uniforme : $\\P(A)=\\dfrac{\\operatorname{card}(A)}{\\operatorname{card}(\\Omega)}$, si l'équiprobabilité est justifiée.", cadre="rouge", taille=32))
T.dit("Dans la prochaine étape, on va beaucoup compter : c'est là que le dénombrement devient indispensable. À bientôt !",
      ecrire("b4", 40, 380, "Prochaine étape : compter les cas favorables.", couleur="vert", d=1.8))
