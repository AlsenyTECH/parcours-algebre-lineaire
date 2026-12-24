# -*- coding: utf-8 -*-
"""Probabilités, test d'entrée : d'où viennent les trois formules de dénombrement (listes, arrangements, combinaisons)."""
from tuto import *

T = Tuto("proba-denombrer", "Dénombrer : d'où viennent les formules", lent=True)
TUTO = T

# ─── Le principe ───────────────────────────────────────────────────────────
T.section("Le principe multiplicatif", "Une suite de choix : on multiplie les nombres de possibilités.")
T.dit("Bonjour ! Avant les probabilités, on va comprendre d'où viennent les trois formules de dénombrement. Pas les apprendre par cœur : les comprendre, pour savoir laquelle utiliser.",
      ecrire("t0", 40, 95, "Trois formules, une seule idée.", couleur="rouge", taille=38, d=1.4))
T.dit("Tout repose sur une idée : quand on fabrique un objet par une suite de choix, et que le nombre de possibilités à chaque étape ne dépend pas des choix précédents, on multiplie.",
      ecrire("t1", 40, 160, "Une suite de choix : on multiplie les nombres de possibilités.", cadre="rouge", taille=32, a=0.3))
T.dit("Un exemple. Pour un menu, on choisit une entrée parmi deux, puis un plat parmi trois.",
      ecrire("t2", 40, 235, "Menu : 2 entrées, puis 3 plats.", taille=30, d=1.4))
T.dit("Dessinons l'arbre. Deux branches pour l'entrée. Et au bout de chacune, trois branches pour le plat.",
      ecrire("e1", 860, 200, "$E_1$", taille=30), ecrire("e2", 860, 430, "$E_2$", taille=30),
      trait("a1", 760, 330, 850, 220, couleur="bleu"), trait("a2", 760, 330, 850, 450, couleur="bleu"),
      trait("b1", 905, 220, 1010, 150, couleur="vert", a=0.5), trait("b2", 905, 220, 1010, 220, couleur="vert", a=0.55),
      trait("b3", 905, 220, 1010, 290, couleur="vert", a=0.6), trait("b4", 905, 450, 1010, 380, couleur="vert", a=0.7),
      trait("b5", 905, 450, 1010, 450, couleur="vert", a=0.75), trait("b6", 905, 450, 1010, 520, couleur="vert", a=0.8))
T.dit("Chaque chemin de l'arbre, c'est un menu. Il y a trois chemins par entrée, et deux entrées : deux fois trois, six menus.",
      *[ecrire("p%d" % i, 1025, y, "P%d" % (i % 3 + 1), couleur="vert", taille=26, a=0.1 + 0.07 * i)
        for i, y in enumerate([130, 200, 270, 360, 430, 500])],
      ecrire("t3", 40, 290, "$2\\times3=6$ menus : un menu = un chemin de l'arbre.", taille=30, d=1.8, a=0.55))
T.note("On multiplie parce que chaque branche se redivise de la même façon.")
T.dit("Voilà pourquoi on multiplie, et pas on additionne : chaque possibilité du premier choix se redivise en autant de possibilités pour le second.",
      ecrire("t4", 40, 345, "Pourquoi multiplier ? Chaque branche se redivise de la même façon.", couleur="vert", taille=28, d=2.0))

# ─── Les listes ────────────────────────────────────────────────────────────
T.section("Les p-listes : n puissance p", "Ordre, répétitions permises : n choix à chaque place.")
T.fait(efface(), duree=0.6)
T.dit("Première situation : on lance trois fois un dé, et on note la liste des résultats. Par exemple : quatre, quatre, un.",
      ecrire("l0", 40, 95, "Trois lancers de dé : une liste comme (4, 4, 1).", couleur="rouge", taille=34, d=1.8))
T.dit("On a trois cases à remplir. Pour la première, six possibilités. Pour la deuxième, encore six, car le dé ne se souvient de rien : on a le droit de répéter. Pour la troisième, six.",
      rect("c1", 830, 170, 100, 100, couleur="bleu", a=0.05), rect("c2", 960, 170, 100, 100, couleur="bleu", a=0.1),
      rect("c3", 1090, 170, 100, 100, couleur="bleu", a=0.15),
      ecrire("n1", 862, 290, "6", taille=40, a=0.25), ecrire("n2", 992, 290, "6", taille=40, a=0.5), ecrire("n3", 1122, 290, "6", taille=40, a=0.8))
T.dit("Donc six fois six fois six : deux cent seize listes.",
      ecrire("l1", 40, 170, "$6\\times6\\times6=6^3=216$ listes.", taille=32, d=1.4))
T.dit("En général, avec n valeurs possibles pour chacune des p places, on obtient n puissance p. C'est le nombre de p-listes.",
      ecrire("l2", 40, 240, "$p$ places, $n$ choix à chacune :  $n^p$  ($p$-listes).", cadre="rouge", taille=32, a=0.2))
T.dit("Ça explique au passage le nombre de parties d'un ensemble à n éléments. Pour fabriquer une partie, on passe en revue chaque élément, et on répond oui ou non : est-il dedans ?",
      ecrire("l3", 40, 330, "Parties d'un ensemble à $n$ éléments :", taille=30, d=1.4),
      ecrire("l4", 60, 380, "chaque élément : dedans ou pas ?  2 choix.", taille=30, d=1.6, a=0.5))
T.dit("Deux choix, n fois : deux puissance n parties. C'est une n-liste de oui et de non.",
      ecrire("l5", 60, 435, "$2\\times2\\times\\dots\\times2=2^n$ parties.", couleur="vert", taille=32, d=1.4))

# ─── Les arrangements ──────────────────────────────────────────────────────
T.section("Les arrangements", "Ordre, sans répétition : une possibilité de moins à chaque place.")
T.fait(efface(), duree=0.6)
T.dit("Deuxième situation : dix coureurs, et on veut le podium : une médaille d'or, une d'argent, une de bronze.",
      ecrire("r0", 40, 95, "10 coureurs : podium (or, argent, bronze).", couleur="rouge", taille=34, d=1.6))
T.dit("L'ordre compte : être premier, ce n'est pas être troisième. Mais un même coureur ne peut pas avoir deux médailles : pas de répétition.",
      ecrire("r1", 40, 155, "L'ordre compte, pas de répétition.", taille=30, d=1.4))
T.dit("Pour l'or, dix choix. Pour l'argent, il ne reste que neuf coureurs. Pour le bronze, huit.",
      rect("o1", 830, 170, 100, 100, couleur="orange", a=0.05), rect("o2", 960, 170, 100, 100, couleur="bleu", a=0.1),
      rect("o3", 1090, 170, 100, 100, couleur="rouge", a=0.15),
      ecrire("m1", 850, 290, "10", taille=40, a=0.2), ecrire("m2", 992, 290, "9", taille=40, a=0.5), ecrire("m3", 1122, 290, "8", taille=40, a=0.8))
T.dit("Dix fois neuf fois huit : sept cent vingt podiums.",
      ecrire("r2", 40, 215, "$10\\times9\\times8=720$ podiums.", taille=32, d=1.4))
T.dit("En général, pour p places choisies parmi n objets sans répétition, on part de n et on enlève un à chaque place : n, n moins un, et ainsi de suite, jusqu'à n moins p plus un.",
      ecrire("r3", 40, 285, "$n(n-1)\\cdots(n-p+1)$", taille=34, d=1.6))
T.dit("On l'écrit aussi n factorielle sur n moins p factorielle : on part du produit de tous les entiers jusqu'à n, et on enlève la fin qui ne sert pas.",
      ecrire("r4", 40, 345, "$=\\dfrac{n!}{(n-p)!}$   (arrangements)", cadre="rouge", taille=34, a=0.2))
T.dit("Vérification avec le podium : dix factorielle sur sept factorielle. Tout se simplifie, sauf dix, neuf, huit.",
      formule("r5", 40, 450, r"\dfrac{10!}{7!}=\dfrac{10\times9\times8\times\cancel{7\times\cdots\times1}}{\cancel{7\times\cdots\times1}}=720", taille=28, d=1.8))

# ─── Les combinaisons ──────────────────────────────────────────────────────
T.section("Les combinaisons", "Sans ordre : on divise par p!, le nombre de façons d'ordonner p objets.")
T.fait(efface(), duree=0.6)
T.dit("Troisième situation : on choisit trois délégués parmi dix personnes. Cette fois, il n'y a pas de rang : les trois délégués sont égaux.",
      ecrire("d0", 40, 95, "10 personnes : on choisit 3 délégués (sans rang).", couleur="rouge", taille=34, d=1.8))
T.dit("Est-ce encore sept cent vingt ? Non. Regarde : le podium Ali, Binta, Chérif, et le podium Chérif, Ali, Binta, sont différents. Mais ils donnent le même groupe de délégués.",
      ecrire("g1", 820, 150, "(A, B, C)", taille=30, a=0.25), ecrire("g2", 820, 195, "(A, C, B)", taille=30, a=0.35),
      ecrire("g3", 820, 240, "(B, A, C)", taille=30, a=0.45), ecrire("g4", 820, 285, "(B, C, A)", taille=30, a=0.55),
      ecrire("g5", 820, 330, "(C, A, B)", taille=30, a=0.65), ecrire("g6", 820, 375, "(C, B, A)", taille=30, a=0.75))
T.dit("Combien de podiums donnent le même groupe ? Autant que de façons d'ordonner trois personnes : trois, puis deux, puis un. Trois factorielle, six.",
      entoure("ge", 790, 135, 225, 295, couleur="vert", a=0.1),
      fleche("gf", 1005, 280, 1080, 280, couleur="vert", a=0.4),
      ecrire("g7", 1090, 260, "{A, B, C}", couleur="vert", taille=32, a=0.5),
      ecrire("d1", 40, 165, "Un groupe ↔ $3!=6$ podiums.", taille=30, d=1.4, a=0.6))
T.dit("Donc les sept cent vingt podiums se rangent par paquets de six, un paquet par groupe. Le nombre de groupes est sept cent vingt divisé par six : cent vingt.",
      ecrire("d2", 40, 225, "$\\dfrac{720}{6}=120$ groupes.", taille=32, d=1.4))
T.dit("En général : le nombre de parties à p éléments, c'est le nombre d'arrangements divisé par p factorielle. C'est le coefficient binomial, p parmi n.",
      formule("d3", 40, 300, r"\binom np=\frac{n!}{(n-p)!}\times\frac1{p!}=\frac{n!}{p!\,(n-p)!}", taille=32, cadre="rouge", d=1.6, a=0.2))
T.note("Diviser par p! : chaque groupe a été compté p! fois.")
T.dit("Retiens bien pourquoi on divise : quand on compte avec l'ordre, chaque groupe est compté p factorielle fois. On divise pour le compter une seule fois.",
      ecrire("d4", 40, 405, "On divise par $p!$ car chaque groupe a été compté $p!$ fois.", couleur="vert", taille=30, d=2.0))
T.pause("Combien de mains de 5 cartes sans aucun as dans un jeu de 32 cartes (4 as) ? Quelle formule, et pourquoi ?", secondes=10)
T.dit("Correction : une main, c'est un groupe de cinq cartes, sans ordre. Sans as, on choisit les cinq cartes parmi les vingt-huit autres : cinq parmi vingt-huit, quatre-vingt-dix-huit mille deux cent soixante-dix mains.",
      ecrire("d5", 40, 480, "Sans ordre, parmi les 28 non-as :  $\\dbinom{28}5=98\\,280$.", couleur="vert", taille=30, d=2.2))

# ─── Bilan ─────────────────────────────────────────────────────────────────
T.section("Bilan : deux questions à se poser", "L'ordre compte-t-il ? Peut-on répéter ?")
T.fait(efface(), duree=0.6)
T.dit("Pour choisir la bonne formule, pose-toi toujours deux questions.",
      ecrire("f0", 40, 95, "Deux questions à se poser :", couleur="rouge", taille=36, d=1.2))
T.dit("Un : est-ce que l'ordre compte ? Deux : a-t-on le droit de répéter ?",
      ecrire("f1", 60, 160, "① L'ordre compte-t-il ?   ② Peut-on répéter ?", taille=32, d=1.8))
T.dit("Ordre et répétitions : n puissance p. Ordre sans répétition : les arrangements. Ni ordre, ni répétition : le coefficient binomial.",
      table("ft", 60, 230, [["", "Ordre", "Répétition", "Nombre"],
                            ["$p$-listes", "oui", "oui", "$n^p$"],
                            ["arrangements", "oui", "non", "$\\frac{n!}{(n-p)!}$"],
                            ["combinaisons", "non", "non", "$\\binom np$"]], taille=28, a=0.1, d=0.9),
      cellule("ft", 1, 3, fond="jaune", a=0.3), cellule("ft", 2, 3, fond="jaune", a=0.55), cellule("ft", 3, 3, fond="jaune", a=0.8))
T.dit("Et derrière les trois, la même idée : une suite de choix, on multiplie ; et si on a compté chaque objet plusieurs fois, on divise. À bientôt !",
      ecrire("f2", 40, 500, "Suite de choix : on multiplie. Compté plusieurs fois : on divise.", cadre="vert", taille=30, a=0.2))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit('Une suite de choix : on multiplie.', ecrire("rz1", 60, 175, '1. Une suite de choix : on multiplie.', taille=32, d=1.6))
T.dit("Si l'ordre compte et qu'on peut répéter : n fois n fois n, autant de fois qu'il y a de places.", ecrire("rz2", 60, 255, "2. L'ordre compte et on peut répéter : $n\\times n\\times\\dots$ ($n^p$).", taille=32, d=1.6))
T.dit("Si l'ordre compte, sans répéter : n, puis n moins un, puis n moins deux, et ainsi de suite.", ecrire("rz3", 60, 335, "3. L'ordre compte, sans répéter : $n\\times(n-1)\\times\\dots$", taille=32, d=1.6))
T.dit("L'ordre ne compte pas : on divise par le nombre de rangements.", ecrire("rz4", 60, 415, "4. L'ordre ne compte pas : on divise par le nombre de rangements.", taille=32, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
