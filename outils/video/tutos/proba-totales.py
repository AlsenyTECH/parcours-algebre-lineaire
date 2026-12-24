# -*- coding: utf-8 -*-
"""Probabilités, partie B : la formule des probabilités totales (concours 0,505), et C-98 (donneur universel)."""
from tuto import *

T = Tuto("proba-totales", "Probabilités totales : additionner les cas", lent=True)
TUTO = T

T.section("On ne connaît la réussite que cas par cas", "Un système complet découpe le problème en cas incompatibles.")
T.dit("Bonjour ! Un professeur connaît ses élèves. Un élève qui travaille régulièrement réussit le concours avec probabilité zéro virgule sept. Un élève qui travaille plus ou moins : zéro virgule quatre. Un élève qui ne travaille pas : zéro virgule un.",
      ecrire("c0", 40, 95, "Réussite : 0,7 si travail régulier ; 0,4 si moyen ; 0,1 sinon.", taille=28, d=2.6))
T.dit("Dans la classe, la moitié travaille régulièrement, trente-cinq pour cent plus ou moins, quinze pour cent pas du tout. Quelle est la probabilité qu'un élève pris au hasard réussisse ?",
      ecrire("c1", 40, 145, "Classe : 50 %, 35 %, 15 %.  $\\P(R)=\\ ?$", couleur="rouge", taille=28, d=2.0))
T.dit("On nomme les événements. T un, T deux, T trois : l'élève travaille régulièrement, moyennement, pas du tout. Et R : il réussit. Les trois cas T forment un système complet : chaque élève est dans un cas et un seul.",
      ecrire("c2", 40, 210, "$T_1,T_2,T_3$ : système complet ;  $R$ : « réussit ».", taille=28, d=2.0))
T.dit("Dessinons l'arbre. Au premier niveau, les trois cas, avec leurs probabilités. Au second niveau, sachant chaque cas, la probabilité de réussir.",
      trait("a1", 800, 360, 920, 230, couleur="noir", a=0.1), trait("a2", 800, 360, 920, 360, couleur="noir", a=0.15), trait("a3", 800, 360, 920, 490, couleur="noir", a=0.2),
      ecrire("t1", 930, 215, "$T_1$", taille=28, a=0.25), ecrire("t2", 930, 345, "$T_2$", taille=28, a=0.3), ecrire("t3", 930, 475, "$T_3$", taille=28, a=0.35),
      ecrire("p1", 815, 260, "$0{,}5$", couleur="vert", taille=24, a=0.3), ecrire("p2", 840, 330, "$0{,}35$", couleur="vert", taille=24, a=0.35), ecrire("p3", 815, 440, "$0{,}15$", couleur="vert", taille=24, a=0.4),
      trait("b1", 980, 230, 1100, 230, couleur="noir", a=0.6), trait("b2", 980, 360, 1100, 360, couleur="noir", a=0.65), trait("b3", 980, 490, 1100, 490, couleur="noir", a=0.7),
      ecrire("r1", 1110, 215, "$R$", taille=28, a=0.65), ecrire("r2", 1110, 345, "$R$", taille=28, a=0.7), ecrire("r3", 1110, 475, "$R$", taille=28, a=0.75),
      ecrire("q1", 1015, 195, "$0{,}7$", couleur="vert", taille=24, a=0.7), ecrire("q2", 1015, 325, "$0{,}4$", couleur="vert", taille=24, a=0.75), ecrire("q3", 1015, 455, "$0{,}1$", couleur="vert", taille=24, a=0.8))
T.dit("Chaque chemin qui mène à R est un cas : travailler régulièrement et réussir, par exemple. Sa probabilité s'obtient en multipliant le long du chemin : zéro virgule cinq fois zéro virgule sept, zéro virgule trente-cinq.",
      trait("h1", 800, 360, 920, 230, couleur="orange", a=0.1, epaisseur=5), trait("h2", 980, 230, 1100, 230, couleur="orange", a=0.2, epaisseur=5),
      ecrire("c3", 40, 280, "$\\P(T_1\\cap R)=0{,}5\\times0{,}7=0{,}35$", taille=28, d=1.8, a=0.4))
T.dit("De même, zéro virgule trente-cinq fois zéro virgule quatre, zéro virgule quatorze. Et zéro virgule quinze fois zéro virgule un, zéro virgule zéro quinze.",
      ecrire("c4", 40, 335, "$\\P(T_2\\cap R)=0{,}35\\times0{,}4=0{,}14$", taille=28, d=1.6),
      ecrire("c5", 40, 390, "$\\P(T_3\\cap R)=0{,}15\\times0{,}1=0{,}015$", taille=28, d=1.6, a=0.5))
T.dit("Ces trois cas ne peuvent pas arriver en même temps : un élève ne travaille pas à la fois régulièrement et pas du tout. Donc on additionne : zéro virgule cinq cent cinq.",
      formule("c6", 40, 460, r"\P(R)=0{,}35+0{,}14+0{,}015=0{,}505", taille=32, cadre="rouge", a=0.6))

T.section("La formule et sa preuve", "Découper E selon le système complet, puis conditionner chaque morceau.")
T.fait(efface(), duree=0.6)
T.note("V-8 : système complet d'événements de probabilités non nulles.")
T.dit("C'est la formule des probabilités totales. Si A un, jusqu'à A n, est un système complet d'événements de probabilités non nulles, alors pour tout événement E, P de E est la somme des P de A i fois P de E sachant A i.",
      formule("f0", 40, 110, r"\P(E)=\displaystyle\sum_{i=1}^{n}\P(A_i)\,\P_{A_i}(E)", taille=36, cadre="rouge", a=0.4))
T.dit("Pourquoi c'est vrai ? Deux idées déjà connues. Première idée : le système complet découpe E en morceaux, E inter A un, jusqu'à E inter A n. Ils sont incompatibles deux à deux, et leur réunion, c'est E tout entier.",
      rect("o", 820, 130, 400, 300, couleur="gris", a=0.0), trait("s1", 953, 130, 953, 430, couleur="gris", a=0.1), trait("s2", 1086, 130, 1086, 430, couleur="gris", a=0.15),
      ecrire("la1", 870, 395, "$A_1$", couleur="gris", taille=26, a=0.2), ecrire("la2", 1000, 395, "$A_2$", couleur="gris", taille=26, a=0.2), ecrire("la3", 1135, 395, "$A_3$", couleur="gris", taille=26, a=0.2),
      entoure("E", 860, 170, 320, 170, couleur="bleu", a=0.35), ecrire("lE", 1150, 160, "$E$", couleur="bleu", taille=28, a=0.4),
      ecrire("f1", 40, 270, "1. $E=(E\\cap A_1)\\cup\\dots\\cup(E\\cap A_n)$, incompatibles :", taille=28, d=2.2, a=0.5),
      formule("f2", 60, 325, r"\P(E)=\P(E\cap A_1)+\dots+\P(E\cap A_n)", taille=28, d=1.6, a=0.85))
T.dit("Deuxième idée : chaque morceau se calcule par la formule de conditionnement. P de E inter A i égale P de A i fois P de E sachant A i. C'est pour ça qu'il faut des probabilités non nulles : pour pouvoir conditionner par chaque A i.",
      formule("f3", 40, 395, r"\text{2. }\ \P(E\cap A_i)=\P(A_i)\,\P_{A_i}(E)\qquad(\P(A_i)\neq0)", taille=28, d=2.0))
T.dit("Sur un arbre, la règle devient : on additionne les chemins qui mènent à E. On a le droit d'additionner, car deux chemins différents passent par des cas différents, donc incompatibles.",
      ecrire("f4", 40, 480, "Arbre : on additionne les chemins qui mènent à $E$.", couleur="vert", taille=28, d=1.8))
T.dit("Et sur la copie, écris toujours la phrase : A un, jusqu'à A n, est un système complet d'événements de probabilités non nulles, donc par la formule des probabilités totales. Ce sont les hypothèses : le correcteur les attend.",
      ecrire("f5", 40, 545, "Sur la copie : « $(A_1,\\dots,A_n)$ est un système complet", couleur="rouge", taille=26, d=1.6),
      ecrire("f6", 60, 590, "d'événements de probabilités non nulles, donc… »", couleur="rouge", taille=26, d=1.6, a=0.3))

T.section("Exercice C-98 : le donneur universel", "Groupe O et Rhésus négatif.")
T.fait(efface(), duree=0.6)
TB = [["", "A", "B", "AB", "O"], ["groupe", "45 %", "9 %", "3 %", "43 %"], ["Rh− parmi", "13 %", "22 %", "34 %", "14 %"]]
T.dit("Dans la population française, voici la proportion de chaque groupe sanguin, et la proportion de Rhésus négatif dans chaque groupe. Un donneur universel est du groupe O, Rhésus négatif.",
      table("tb", 40, 90, TB, taille=34, entete_ligne=True, a=0.1))
T.dit("Probabilité d'être donneur universel : c'est O et Rhésus négatif. Formule de conditionnement : zéro virgule quarante-trois fois zéro virgule quatorze, zéro virgule zéro six zéro deux.",
      cellule("tb", 1, 4, fond="jaune", a=0.2), cellule("tb", 2, 4, fond="jaune", a=0.3),
      formule("d0", 40, 260, r"\P(O\cap R^-)=\P(O)\,\P_O(R^-)=0{,}43\times0{,}14=0{,}0602", taille=28, d=2.0, a=0.4))
T.dit("Probabilité d'être Rhésus négatif : on ne la connaît que groupe par groupe. Les quatre groupes forment un système complet : probabilités totales. On trouve zéro virgule un quatre huit sept.",
      formule("d1", 40, 340, r"\P(R^-)=0{,}45\times0{,}13+0{,}09\times0{,}22+0{,}03\times0{,}34+0{,}43\times0{,}14", taille=24, d=2.4),
      formule("d2", 100, 400, r"=0{,}0585+0{,}0198+0{,}0102+0{,}0602=0{,}1487", taille=26, d=1.8, a=0.6))
T.dit("Dernière question : parmi les Rhésus négatifs, quelle proportion est du groupe O ? C'est une probabilité sachant Rhésus négatif : le quotient. Environ quarante pour cent. C'est la formule de Bayes, l'objet de la prochaine vidéo. À bientôt !",
      formule("d3", 40, 480, r"\P_{R^-}(O)=\dfrac{\P(O\cap R^-)}{\P(R^-)}=\dfrac{0{,}0602}{0{,}1487}\approx0{,}405", taille=30, cadre="rouge", a=0.5))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit('Couper en cas qui couvrent tout, sans se chevaucher.', ecrire("rz1", 60, 175, '1. Couper en cas qui couvrent tout, sans se chevaucher.', taille=30, d=1.6))
T.dit('Dans chaque cas : la part du cas, fois la probabilité dans ce cas.', ecrire("rz2", 60, 255, '2. Dans chaque cas : la part du cas, fois la probabilité dans ce cas.', taille=30, d=1.6))
T.dit('Puis on additionne tous les cas.', ecrire("rz3", 60, 335, '3. Puis on additionne tous les cas.', taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
