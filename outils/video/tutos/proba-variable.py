# -*- coding: utf-8 -*-
"""Probabilités, partie C : une variable aléatoire est une fonction ; les événements (X = a) regroupent les issues ; ils forment un système complet."""
from tuto import *

T = Tuto("proba-variable", "Une variable aléatoire : un nombre attaché à chaque issue", lent=True)
TUTO = T

G = [["issue", "X"], ["PP", "2"], ["PF", "1"], ["FP", "1"], ["FF", "0"]]

T.section("Un nombre attaché à chaque issue", "Deux lancers de pièce, X = nombre de Pile.")
T.dit("Bonjour ! Souvent, dans une expérience, ce qui nous intéresse n'est pas l'issue elle-même, mais un nombre qu'on en tire. Avec deux dés, c'est la somme. À un jeu, c'est le gain.",
      ecrire("t0", 40, 95, "Ce qui compte : un nombre tiré de l'issue.", couleur="rouge", taille=32, d=1.8))
T.dit("Prenons un exemple très simple. On lance deux fois une pièce. Il y a quatre issues : pile pile, pile face, face pile, face face.",
      ecrire("t1", 40, 160, "Deux lancers : $\\Omega=\\{PP,PF,FP,FF\\}$.", taille=30, d=1.8),
      table("g", 900, 120, G, taille=34, entete_ligne=True, a=0.4))
T.dit("À chaque issue, on associe le nombre de Pile. Pile pile donne deux. Pile face et face pile donnent un. Face face donne zéro. On appelle X ce nombre.",
      ecrire("t2", 40, 225, "$X$ = nombre de Pile.", taille=30, d=1.2),
      cellule("g", 1, 1, texte="2", fond="jaune", a=0.35), cellule("g", 2, 1, texte="1", fond="jaune", a=0.5),
      cellule("g", 3, 1, texte="1", fond="jaune", a=0.6), cellule("g", 4, 1, texte="0", fond="jaune", a=0.75))
T.dit("X, c'est donc une règle : on lui donne une issue, elle rend un nombre. En mathématiques, une telle règle s'appelle une fonction, de oméga dans R. C'est ça, une variable aléatoire.",
      ecrire("t3", 40, 300, "Variable aléatoire : une fonction $X:\\Omega\\to\\mathbb R$.", couleur="vert", taille=30, cadre="vert", d=2.0))
T.dit("Pourquoi aléatoire ? Parce que, avant de lancer, on ne sait pas quelle issue va sortir, donc pas quel nombre on aura. Mais la règle, elle, est fixe. Le hasard est dans l'issue, pas dans la règle.",
      ecrire("t4", 40, 375, "Le hasard est dans l'issue, pas dans la règle.", couleur="rouge", taille=28, d=2.0))
T.dit("Les valeurs prises par X sont zéro, un et deux. On note cet ensemble X de oméga.",
      ecrire("t5", 40, 445, "$X(\\Omega)=\\{0,1,2\\}$", taille=32, d=1.4))

T.section("Les événements (X = a)", "On range les issues en paquets, selon la valeur de X.")
T.dit("On veut des probabilités. Or une probabilité se calcule pour un événement, c'est-à-dire un ensemble d'issues. L'idée : on range les issues en paquets, selon la valeur de X.",
      efface(garder=["g"]),
      ecrire("e0", 40, 95, "On range les issues selon la valeur de $X$.", couleur="rouge", taille=30, d=1.8, a=0.4))
T.dit("Le paquet des issues qui donnent un, c'est pile face et face pile. On le note : X égale un. C'est un ensemble d'issues, pas un nombre.",
      cellule("g", 1, 1, fond="transparent", a=0.0), cellule("g", 4, 1, fond="transparent", a=0.0),
      cellule("g", 2, 0, fond="vert", a=0.3), cellule("g", 3, 0, fond="vert", a=0.4),
      ecrire("e1", 40, 160, "$(X=1)=\\{PF,FP\\}$", couleur="vert", taille=32, d=1.4, a=0.5))
T.dit("De même, X égale zéro, c'est face face, et X égale deux, c'est pile pile. Et X supérieur ou égal à un, c'est tout sauf face face.",
      ecrire("e2", 40, 225, "$(X=0)=\\{FF\\}$,  $(X=2)=\\{PP\\}$", taille=30, d=1.6),
      ecrire("e3", 40, 290, "$(X\\geq1)=\\{PP,PF,FP\\}$", taille=30, d=1.4, a=0.6))
T.dit("Et si on demande X égale trois ? Aucune issue ne donne trois : c'est l'ensemble vide, un événement impossible.",
      ecrire("e4", 40, 355, "$(X=3)=\\emptyset$ : impossible.", couleur="gris", taille=30, d=1.4))
T.note("(X = a) = {ω ∈ Ω ; X(ω) = a}.")
T.dit("En général, X égale a désigne l'ensemble des issues oméga telles que X de oméga égale a. Quand tu vois cette écriture, pense : le paquet des issues qui donnent a.",
      formule("e5", 40, 430, r"(X=a)=\{\omega\in\Omega\;;\;X(\omega)=a\}", taille=32, cadre="rouge", a=0.3))

T.section("Les paquets forment un système complet", "Chaque issue est dans un paquet, et un seul.")
T.fait(efface(), duree=0.6)
T.dit("Regardons les trois paquets : X égale zéro, X égale un, X égale deux. Chaque issue est dans un paquet : aucune n'est oubliée.",
      ecrire("s0", 40, 95, "$(X=0)$, $(X=1)$, $(X=2)$", taille=32, d=1.6),
      rect("r0", 830, 150, 120, 80, couleur="bleu", a=0.3), ecrire("l0", 855, 175, "$FF$", taille=30, a=0.35), ecrire("n0", 850, 245, "$X=0$", taille=26, a=0.4),
      rect("r1", 980, 150, 150, 80, couleur="vert", a=0.45), ecrire("l1", 995, 175, "$PF$, $FP$", couleur="vert", taille=30, a=0.5), ecrire("n1", 1015, 245, "$X=1$", couleur="vert", taille=26, a=0.55),
      rect("r2", 1160, 150, 100, 80, couleur="orange", a=0.6), ecrire("l2", 1180, 175, "$PP$", couleur="orange", taille=30, a=0.65), ecrire("n2", 1175, 245, "$X=2$", couleur="orange", taille=26, a=0.7))
T.dit("Et aucune issue n'est dans deux paquets à la fois, parce qu'une fonction ne donne qu'un seul résultat : une issue ne peut pas donner à la fois un et deux.",
      ecrire("s1", 40, 165, "Une issue $\\to$ une seule valeur $\\to$ un seul paquet.", taille=28, d=2.0))
T.dit("Aucune oubliée, aucune comptée deux fois : les paquets X égale x k forment un système complet d'événements.",
      ecrire("s2", 40, 240, "$\\big((X=x_1),\\dots,(X=x_n)\\big)$ : système complet.", couleur="vert", taille=30, cadre="vert", d=2.0))
T.dit("Conséquence : leurs probabilités font un au total. Ici, un quart, plus un demi, plus un quart. Ce sera le meilleur contrôle de tes calculs.",
      ecrire("s3", 40, 320, "$\\P(X=0)+\\P(X=1)+\\P(X=2)=\\dfrac14+\\dfrac12+\\dfrac14=1$", taille=30, d=2.4))

T.section("Avec deux dés", "X = somme : (X = 7) contient six couples.")
T.fait(efface(), duree=0.6)
T.dit("Un dernier exemple. On lance deux dés et X est la somme. Il y a trente-six couples, et X prend les valeurs de deux à douze.",
      ecrire("d0", 40, 95, "Deux dés : 36 couples, $X(\\Omega)=[\\![2,12]\\!]$.", taille=30, d=2.0))
T.dit("Le paquet X égale sept contient six couples : un six, deux cinq, trois quatre, quatre trois, cinq deux et six un. Sa probabilité vaut six sur trente-six, un sixième.",
      ecrire("d1", 40, 160, "$(X=7)=\\{(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)\\}$", taille=28, d=2.4),
      ecrire("d2", 40, 225, "$\\P(X=7)=\\dfrac6{36}=\\dfrac16$", couleur="vert", taille=32, a=0.7))
T.dit("Derrière l'écriture X égale sept, il y a toujours une liste d'issues. Si tu bloques, écris-la.",
      ecrire("d3", 40, 310, "Derrière $(X=7)$ : une liste d'issues.", couleur="rouge", taille=30, d=1.6))

T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Une variable aléatoire est une fonction : à chaque issue, un nombre.", ecrire("rz1", 60, 175, "1. Variable aléatoire : à chaque issue, un nombre.", taille=30, d=1.6))
T.dit("X égale a, c'est le paquet des issues qui donnent a.", ecrire("rz2", 60, 255, "2. $(X=a)$ : le paquet des issues qui donnent $a$.", taille=30, d=1.6))
T.dit("Ces paquets forment un système complet : leurs probabilités font un.", ecrire("rz3", 60, 335, "3. Les paquets forment un système complet : total 1.", taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
