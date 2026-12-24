# -*- coding: utf-8 -*-
"""Probabilités, partie B : probabilités composées et arbres. Urne 3B3N sans remise (3/20), urne qui se remplit (1/(n+1))."""
from tuto import *

T = Tuto("proba-arbres", "Probabilités composées : multiplier le long d'un chemin", lent=True)
TUTO = T

T.section("Retourner la définition", "P(A ∩ B) = P(A) × P_A(B) : la formule de conditionnement.")
T.dit("Bonjour ! Dans les énoncés, on connaît souvent une proportion, puis une proportion parmi celle-là. Par exemple : vingt-cinq pour cent des sportifs prennent un médicament, et parmi eux, quatre-vingt-quinze pour cent sont contrôlés négatifs.",
      ecrire("s0", 40, 95, "25 % des sportifs prennent un médicament ($M$) ;", taille=30, d=1.8),
      ecrire("s1", 40, 145, "parmi eux, 95 % sont contrôlés négatifs ($N$).", taille=30, d=1.8, a=0.5))
T.dit("Ces données se traduisent ainsi : P de M vaut zéro virgule vingt-cinq, et P de N sachant M vaut zéro virgule quatre-vingt-quinze. Le mot parmi annonce toujours une probabilité conditionnelle.",
      ecrire("s2", 40, 215, "$\\P(M)=0{,}25\\qquad \\P_M(N)=0{,}95$", couleur="vert", taille=32, d=1.6))
T.dit("Quelle proportion des sportifs prend le médicament et passe le contrôle ? On multiplie la définition par P de M : P de M inter N égale P de M fois P de N sachant M. Vingt-cinq pour cent de quatre-vingt-quinze pour cent : zéro virgule deux trois sept cinq.",
      formule("s3", 40, 290, r"\P(M\cap N)=\P(M)\,\P_M(N)=0{,}25\times0{,}95=0{,}2375", taille=30, d=2.0),
      ecrire("s4", 40, 370, "C'est « 95 % de 25 % ».", couleur="gris", taille=28, a=0.7))

T.section("Trois tirages sans remise", "Chaque facteur est une probabilité dans la situation du moment.")
T.fait(efface(), duree=0.6)
T.dit("Enchaînons. Une urne contient trois boules blanches et trois noires. On tire trois boules, l'une après l'autre, sans remise. Quelle est la probabilité d'obtenir une blanche, puis deux noires ?",
      ecrire("u0", 40, 95, "Urne : 3 blanches, 3 noires. Trois tirages sans remise.", couleur="rouge", taille=30, d=2.0),
      ecrire("u1", 40, 145, "$\\P(B_1\\cap N_2\\cap N_3)=\\ ?$", couleur="rouge", taille=30, a=0.6))
T.dit("On suit l'histoire. Premier tirage : trois blanches sur six boules, probabilité trois sixièmes.",
      ecrire("a0", 820, 330, "6 boules", couleur="gris", taille=26, a=0.0),
      trait("b1", 900, 340, 1000, 250, couleur="noir", a=0.2), ecrire("n1", 1010, 230, "$B_1$", taille=28, a=0.3),
      ecrire("l1", 890, 255, "$\\dfrac36$", couleur="vert", taille=26, a=0.4),
      ecrire("u2", 40, 215, "$\\P(B_1)=\\dfrac36$ : 3 blanches sur 6.", taille=30, d=1.4))
T.dit("Sachant qu'on a retiré une blanche, il reste cinq boules, dont trois noires. La probabilité de tirer une noire est maintenant trois cinquièmes.",
      trait("b2", 1050, 250, 1130, 330, couleur="noir", a=0.1), ecrire("n2", 1130, 335, "$N_2$", taille=28, a=0.2),
      ecrire("l2", 1105, 255, "$\\dfrac35$", couleur="vert", taille=26, a=0.3),
      ecrire("u3", 40, 285, "$\\P_{B_1}(N_2)=\\dfrac35$ : il reste 3 noires sur 5.", taille=30, d=1.6))
T.dit("Sachant qu'on a retiré une blanche et une noire, il reste quatre boules, dont deux noires : deux quarts.",
      trait("b3", 1160, 360, 1180, 450, couleur="noir", a=0.1), ecrire("n3", 1160, 460, "$N_3$", taille=28, a=0.2),
      ecrire("l3", 1195, 380, "$\\dfrac24$", couleur="vert", taille=26, a=0.3),
      ecrire("u4", 40, 355, "$\\P_{B_1\\cap N_2}(N_3)=\\dfrac24$ : 2 noires sur 4.", taille=30, d=1.6))
T.dit("Pour que les trois choses arrivent, il faut la première, puis la deuxième sachant la première, puis la troisième sachant les deux premières. On multiplie : trois vingtièmes.",
      formule("u5", 40, 440, r"\P(B_1\cap N_2\cap N_3)=\dfrac36\times\dfrac35\times\dfrac24=\dfrac3{20}", taille=32, cadre="rouge", a=0.5))
T.note("Probabilités composées (V-7) : le long d'un chemin, on multiplie.")
T.dit("C'est la formule des probabilités composées. Sur un arbre, elle dit : le long d'un chemin, on multiplie les probabilités écrites sur les branches. Et chaque branche porte une probabilité conditionnelle, sachant tout ce qui précède sur le chemin.",
      ecrire("u6", 40, 545, "Le long d'un chemin : on multiplie.", couleur="vert", taille=30, d=1.4),
      ecrire("u7", 40, 600, "Chaque branche : probabilité sachant tout ce qui précède.", taille=28, d=2.0, a=0.4))

T.section("Pourquoi la formule est vraie", "Le produit est télescopique.")
T.fait(efface(), duree=0.6)
T.dit("La démonstration tient en une ligne. On remplace chaque probabilité conditionnelle par sa définition : un quotient.",
      formule("d0", 40, 110, r"\P(A_1)\times\dfrac{\P(A_1\cap A_2)}{\P(A_1)}\times\dfrac{\P(A_1\cap A_2\cap A_3)}{\P(A_1\cap A_2)}", taille=30, d=2.0))
T.dit("Chaque numérateur se simplifie avec le dénominateur suivant : P de A un s'en va, puis P de A un inter A deux. Il ne reste que le dernier numérateur : P de A un inter A deux inter A trois. C'est un produit télescopique.",
      trait("x1", 45, 165, 125, 135, couleur="rouge", a=0.1, epaisseur=2.5), trait("x2", 225, 190, 315, 160, couleur="rouge", a=0.15, epaisseur=2.5),
      trait("x3", 185, 140, 355, 112, couleur="rouge", a=0.4, epaisseur=2.5), trait("x4", 455, 190, 615, 160, couleur="rouge", a=0.45, epaisseur=2.5),
      formule("d1", 40, 220, r"=\P(A_1\cap A_2\cap A_3)", couleur="vert", taille=32, a=0.8))
T.dit("Et l'hypothèse ? Il faut que P de A un inter A deux soit non nulle. Alors P de A un, plus grand, est non nul aussi : tous les quotients existent.",
      ecrire("d2", 40, 300, "Hypothèse : $\\P(A_1\\cap A_2)\\neq0$, donc $\\P(A_1)\\neq0$ aussi.", taille=28, d=2.0))

T.section("L'urne qui se remplit", "Sachant k−1 rouges tirées, l'urne contient k rouges et 1 blanche.")
T.fait(efface(), duree=0.6)
T.dit("Un exemple où l'urne change à chaque étape. Au départ : une rouge, une blanche. Si on tire la blanche, on la remet. Si on tire une rouge, on la remet avec une rouge de plus. Probabilité de ne tirer que des rouges en n tirages ?",
      ecrire("r0", 40, 95, "Départ : 1 rouge, 1 blanche. Rouge tirée : on ajoute une rouge.", couleur="rouge", taille=28, d=2.4),
      ecrire("r1", 40, 145, "$\\P(R_1\\cap\\dots\\cap R_n)=\\ ?$", couleur="rouge", taille=30, a=0.7))
T.dit("Premier tirage : une rouge sur deux. Sachant une rouge, on en a ajouté une : deux rouges sur trois. Puis trois sur quatre. Et sachant k moins un rouges, on a ajouté k moins un boules : l'urne contient k rouges et une blanche.",
      ecrire("r2", 40, 215, "$\\dfrac12,\\quad\\dfrac23,\\quad\\dfrac34,\\quad\\dots,\\quad\\dfrac{k}{k+1}$", taille=32, d=2.4),
      ecrire("r3", 40, 300, "Sachant $R_1\\cap\\dots\\cap R_{k-1}$ : $k$ rouges et 1 blanche.", taille=28, d=1.8, a=0.6))
T.dit("On multiplie le long du chemin. Encore un produit télescopique : chaque numérateur s'en va avec le dénominateur précédent. Il reste un sur n plus un.",
      formule("r4", 40, 380, r"\dfrac12\times\dfrac23\times\dfrac34\times\cdots\times\dfrac{n}{n+1}=\dfrac1{n+1}", taille=32, cadre="rouge", a=0.5))
T.dit("Dernier conseil : un arbre aide à voir, mais sur la copie, nomme les événements et écris la formule des probabilités composées. Et justifie chaque facteur par la composition de l'urne à ce moment-là. À bientôt !",
      ecrire("r5", 40, 490, "Sur la copie : événements nommés, formule écrite,", couleur="vert", taille=28, d=1.8),
      ecrire("r6", 40, 540, "chaque facteur justifié par l'état de l'urne.", couleur="vert", taille=28, d=1.6, a=0.3))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Sur un arbre, chaque branche porte une probabilité sachant le chemin d'avant.", ecrire("rz1", 60, 175, "1. Sur un arbre, chaque branche porte une probabilité sachant le chemin d'avant.", taille=30, d=1.6))
T.dit('Pour un chemin : on multiplie le long des branches.', ecrire("rz2", 60, 255, '2. Pour un chemin : on multiplie le long des branches.', taille=30, d=1.6))
T.dit('Pour un événement : on additionne les chemins qui y mènent.', ecrire("rz3", 60, 335, '3. Pour un événement : on additionne les chemins qui y mènent.', taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
