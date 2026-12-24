# -*- coding: utf-8 -*-
"""Probabilités, étape 7 : tirages simultanés, les mains de cartes (exercice C-95)."""
from tuto import *

T = Tuto("proba-cartes", "Tirages simultanés : les mains de cartes", lent=True)
TUTO = T

HAUT = ["7", "8", "9", "10", "V", "D", "R", "A"]

# ─── Le jeu et le modèle ───────────────────────────────────────────────────
T.section("Le jeu de 32 cartes", "Tirage simultané : une main est une partie à 5 éléments.")
T.dit("Bonjour ! Aujourd'hui, l'exercice C quatre-vingt-quinze : on tire cinq cartes d'un jeu de trente-deux, et on calcule la probabilité d'obtenir un full, un brelan, deux paires, des as.",
      ecrire("t0", 40, 95, "C-95 : on tire 5 cartes d'un jeu de 32 cartes.", couleur="rouge", taille=36, d=1.8))
T.dit("D'abord, le jeu. Il y a huit hauteurs : sept, huit, neuf, dix, valet, dame, roi, as.",
      cartes("h1", 60, 160, [h + "♠" for h in HAUT], taille=62, ecart=10, d=1.6))
T.dit("Et quatre couleurs : pique, cœur, carreau, trèfle. Huit fois quatre : trente-deux cartes. Les figures, ce sont les valets, les dames et les rois : douze cartes.",
      cartes("h2", 680, 160, ["R♠", "R♥", "R♦", "R♣"], taille=62, ecart=10, d=1.0),
      ecrire("h3", 60, 270, "8 hauteurs × 4 couleurs = 32 cartes.  Figures : V, D, R, soit 12 cartes.", taille=30, d=2.2, a=0.45))
T.dit("On tire les cinq cartes en même temps : l'ordre n'a pas de sens. Une main, c'est donc une partie à cinq éléments du jeu.",
      cartes("m0", 60, 335, ["D♦", "7♣", "A♥", "10♠", "8♥"], taille=62, ecart=10, d=1.0),
      ecrire("h4", 450, 350, "Une main = une partie à 5 éléments.", taille=30, d=1.6, a=0.4))
T.dit("L'univers oméga est l'ensemble de ces parties : il y en a 5 parmi 32, soit deux cent un mille trois cent soixante-seize.",
      ecrire("h5", 60, 450, "$\\operatorname{card}(\\Omega)=\\dbinom{32}{5}=201\\,376$", taille=34, d=1.6))
T.note("Justifier : « au hasard », donc toutes les mains sont équiprobables.")
T.dit("Le tirage se fait au hasard : toutes les mains ont la même probabilité. On munit oméga de la probabilité uniforme, et chaque calcul revient à compter des mains.",
      ecrire("h6", 60, 515, "Au hasard : probabilité uniforme,  $\\P(E)=\\dfrac{\\operatorname{card}(E)}{201\\,376}$.", couleur="vert", taille=30, d=2.2))

# ─── La méthode ────────────────────────────────────────────────────────────
T.section("La méthode", "Fabriquer la main par une suite de choix, puis multiplier.")
T.fait(efface(), duree=0.6)
T.dit("La méthode : pour compter les mains d'un certain type, on décrit comment en fabriquer une, par une suite de choix, et on multiplie les nombres de possibilités.",
      ecrire("m1", 40, 95, "Compter = fabriquer la main par une suite de choix, et multiplier.", couleur="rouge", taille=34, d=2.4))
T.dit("Une seule règle, mais elle est capitale : chaque main doit être fabriquée exactement une fois. Ni zéro fois, ni deux fois.",
      ecrire("m2", 40, 160, "Règle d'or : chaque main est fabriquée exactement une fois.", cadre="rouge", taille=32, a=0.3))

# ─── Full ──────────────────────────────────────────────────────────────────
T.section("Le full", "Full : 3 cartes d'une hauteur, 2 d'une autre.")
T.fait(efface(), duree=0.6)
T.dit("Commençons par le full : trois cartes d'une même hauteur, et deux cartes d'une autre hauteur. Par exemple, trois rois et deux sept.",
      ecrire("f0", 40, 95, "Full : 3 cartes d'une hauteur + 2 d'une autre.", couleur="rouge", taille=34, d=1.8),
      cartes("f1", 820, 90, ["R♥", "R♣", "R♠", "7♦", "7♣"], taille=62, ecart=8, a=0.5))
T.dit("Premier choix : la hauteur du brelan. Huit possibilités.",
      ecrire("f2", 60, 175, "① la hauteur des trois cartes :", taille=30, d=1.4), ecrire("f2b", 560, 175, "$8$", taille=32, a=0.6),
      carte("f1", [0, 1, 2], "vu", a=0.3))
T.dit("Deuxième choix : les trois cartes de cette hauteur, parmi les quatre couleurs. Trois parmi quatre : quatre possibilités.",
      ecrire("f3", 60, 225, "② ses 3 cartes parmi les 4 :", taille=30, d=1.3), ecrire("f3b", 560, 225, "$\\binom43=4$", taille=32, a=0.6))
T.dit("Troisième choix : la hauteur de la paire. Elle doit être différente : sept possibilités.",
      ecrire("f4", 60, 275, "③ la hauteur de la paire (une autre) :", taille=30, d=1.5), ecrire("f4b", 560, 275, "$7$", taille=32, a=0.6),
      carte("f1", [0, 1, 2], None, a=0.1), carte("f1", [3, 4], "vu", a=0.3))
T.dit("Quatrième choix : les deux cartes de la paire, deux parmi quatre : six possibilités.",
      ecrire("f5", 60, 325, "④ ses 2 cartes parmi les 4 :", taille=30, d=1.3), ecrire("f5b", 560, 325, "$\\binom42=6$", taille=32, a=0.6))
T.dit("On multiplie : huit fois quatre fois sept fois six, mille trois cent quarante-quatre fulls.",
      carte("f1", [3, 4], None, a=0.05),
      formule("f6", 60, 395, r"\operatorname{card}(\text{Full})=8\times4\times7\times6=1\,344", taille=32, d=1.6))
T.dit("Et la probabilité : mille trois cent quarante-quatre sur deux cent un mille trois cent soixante-seize, c'est-à-dire six huit-cent-quatre-vingt-dix-neuvièmes. Moins de un pour cent.",
      formule("f7", 60, 460, r"\P(\text{Full})=\frac{1\,344}{201\,376}=\frac{6}{899}\approx0{,}0067", taille=32, cadre="rouge", a=0.2))

# ─── Brelan ────────────────────────────────────────────────────────────────
T.section("Le brelan : le piège de l'ordre", "Deux cartes isolées jouent le même rôle : on choisit leurs hauteurs ensemble.")
T.fait(efface(), duree=0.6)
T.dit("Le brelan, maintenant : trois cartes d'une même hauteur, et deux cartes isolées, de deux autres hauteurs, différentes entre elles. Par exemple trois neuf, un valet et un as.",
      ecrire("b0", 40, 95, "Brelan : 3 cartes d'une hauteur, 2 cartes de deux autres hauteurs.", couleur="rouge", taille=32, d=2.2),
      cartes("b1", 820, 150, ["9♠", "9♥", "9♦", "V♣", "A♥"], taille=62, ecart=8, a=0.5))
T.dit("Les deux premiers choix sont ceux du full : huit hauteurs, puis quatre façons de prendre trois cartes.",
      ecrire("b2", 60, 160, "① et ② : comme pour le full,  $8\\times4$", taille=30, d=1.8))
T.dit("Ensuite, la tentation, c'est de dire : sept choix pour la hauteur de la quatrième carte, puis six choix pour la cinquième. Attention, c'est faux !",
      ecrire("b3", 60, 215, "③ « 7 choix, puis 6 choix » ?", couleur="rouge", taille=30, d=1.4, a=0.3))
T.dit("Regarde : choisir le valet puis l'as, ou l'as puis le valet, ça donne exactement la même main. Chaque brelan serait fabriqué deux fois.",
      carte("b1", [3, 4], "mis", a=0.1),
      ecrire("b4", 60, 270, "valet puis as  =  as puis valet : même main, comptée deux fois !", couleur="rouge", taille=30, d=2.2, a=0.3),
      fleche("fb", 1100, 270, 1180, 270, couleur="rouge", courbe=40, a=0.6), fleche("fb2", 1180, 275, 1100, 275, couleur="rouge", courbe=-40, a=0.75))
T.dit("Les deux cartes isolées jouent le même rôle : on choisit leurs deux hauteurs en même temps, deux parmi sept, soit vingt-et-un.",
      efface(["fb", "fb2"], a=0.0),
      ecrire("b5", 60, 330, "③ les deux hauteurs isolées, ensemble :  $\\binom72=21$", taille=30, d=2.2))
T.dit("Puis une couleur pour chacune de ces deux cartes : quatre fois quatre, seize.",
      carte("b1", [3, 4], "vu", a=0.1),
      ecrire("b6", 60, 385, "④ une carte de chacune de ces hauteurs :  $4\\times4=16$", taille=30, d=2.0))
T.dit("Total : huit fois quatre fois vingt-et-un fois seize, dix mille sept cent cinquante-deux brelans. La probabilité vaut quarante-huit huit-cent-quatre-vingt-dix-neuvièmes, environ cinq pour cent.",
      carte("b1", [3, 4], None, a=0.05),
      formule("b7", 60, 450, r"8\times4\times21\times16=10\,752,\qquad\P(\text{Brelan})=\frac{48}{899}\approx0{,}053", taille=30, cadre="rouge", a=0.2))
T.pause("Avec la même méthode, compte les mains « deux paires » : deux cartes d'une hauteur, deux d'une autre, une cinquième d'une troisième hauteur.", secondes=10)

# ─── Deux paires ───────────────────────────────────────────────────────────
T.section("Deux paires", "Les deux paires jouent le même rôle : $\\binom82$, pas $8\\times7$.")
T.fait(efface(), duree=0.6)
T.dit("Correction. Pour deux paires, par exemple deux dames, deux huit et un as : les deux paires jouent le même rôle. Leurs hauteurs se choisissent ensemble : deux parmi huit, vingt-huit.",
      ecrire("d0", 40, 95, "Deux paires", couleur="rouge", taille=34, d=0.8),
      cartes("d1", 820, 90, ["D♠", "D♥", "8♣", "8♦", "A♠"], taille=62, ecart=8, a=0.2),
      ecrire("d2", 60, 160, "① les deux hauteurs des paires :  $\\binom82=28$", taille=30, d=2.0, a=0.5),
      carte("d1", [0, 1, 2, 3], "vu", a=0.6))
T.dit("Puis deux cartes pour chaque paire : deux parmi quatre, deux fois. Six fois six, trente-six.",
      ecrire("d3", 60, 215, "② deux cartes pour chaque paire :  $\\binom42\\times\\binom42=36$", taille=30, d=2.2))
T.dit("Enfin la cinquième carte : une hauteur parmi les six qui restent, et une couleur parmi quatre.",
      carte("d1", [0, 1, 2, 3], None, a=0.05), carte("d1", 4, "vu", a=0.1),
      ecrire("d4", 60, 270, "③ la cinquième carte :  $6\\times4=24$", taille=30, d=1.8))
T.dit("Total : vingt-huit fois trente-six fois vingt-quatre, vingt-quatre mille cent quatre-vingt-douze mains. Probabilité : cent huit huit-cent-quatre-vingt-dix-neuvièmes, environ douze pour cent.",
      carte("d1", 4, None, a=0.05),
      formule("d5", 60, 340, r"28\times36\times24=24\,192,\qquad\P(\text{2 paires})=\frac{108}{899}\approx0{,}12", taille=30, cadre="rouge", a=0.2))

# ─── Au moins deux as ──────────────────────────────────────────────────────
T.section("Au moins deux as", "« Au moins » : on passe par le contraire.")
T.fait(efface(), duree=0.6)
T.dit("Passons aux as. Exactement deux as : on choisit deux as parmi les quatre, puis trois cartes parmi les vingt-huit qui ne sont pas des as.",
      ecrire("a0", 40, 95, "Exactement deux as :  $\\dbinom42\\dbinom{28}{3}=6\\times3\\,276=19\\,656$", taille=32, d=2.4))
T.dit("Et maintenant, au moins deux as. Beaucoup d'élèves écrivent : je choisis deux as, puis trois cartes quelconques parmi les trente qui restent. C'est faux, voyons pourquoi.",
      ecrire("a1", 40, 165, "Au moins deux as :  « $\\binom42\\times\\binom{30}{3}$ » ?", couleur="rouge", taille=32, d=1.8, a=0.3))
T.dit("Prenons une main avec trois as : as de pique, as de cœur, as de carreau.",
      cartes("a2", 60, 230, ["A♠", "A♥", "A♦", "7♣", "9♦"], taille=62, ecart=10))
T.dit("Cette main est fabriquée une première fois si on choisit d'abord l'as de pique et l'as de cœur,",
      carte("a2", [0, 1], "vu", a=0.3))
T.dit("une deuxième fois avec pique et carreau,",
      carte("a2", [0, 1], None, a=0.1), carte("a2", [0, 2], "vu", a=0.2))
T.dit("et une troisième fois avec cœur et carreau. Elle est comptée trois fois : la règle d'or n'est pas respectée.",
      carte("a2", [0, 2], None, a=0.05), carte("a2", [1, 2], "vu", a=0.1),
      ecrire("a3", 460, 260, "comptée 3 fois !", couleur="rouge", taille=34, a=0.5))
T.dit("La bonne méthode, c'est le contraire. Le contraire de « au moins deux as », c'est « au plus un as » : aucun as, ou exactement un as. Deux cas incompatibles, faciles à compter.",
      efface(["a2", "a3"], a=0.0),
      ecrire("a4", 40, 240, "Contraire : « au plus un as » = « aucun as » ou « exactement un as ».", couleur="vert", taille=30, d=2.4))
T.dit("Aucun as : cinq cartes parmi vingt-huit, quatre-vingt-dix-huit mille deux cent quatre-vingts. Exactement un as : quatre fois quatre parmi vingt-huit, quatre-vingt-un mille neuf cents.",
      ecrire("a5", 60, 300, "aucun as :  $\\binom{28}5=98\\,280$", taille=30, d=1.4),
      ecrire("a6", 60, 350, "un as :  $\\binom41\\binom{28}4=4\\times20\\,475=81\\,900$", taille=30, d=1.8, a=0.5))
T.dit("On retire ces deux nombres au total : vingt-et-un mille cent quatre-vingt-seize mains. La probabilité est d'environ dix virgule cinq pour cent.",
      formule("a7", 60, 420, r"201\,376-98\,280-81\,900=21\,196,\qquad\P\approx0{,}105", taille=30, cadre="rouge", a=0.2))
T.dit("Pour vérifier, on peut compter directement : deux, trois ou quatre as. Dix-neuf mille six cent cinquante-six, plus mille cinq cent douze, plus vingt-huit : on retrouve vingt-et-un mille cent quatre-vingt-seize.",
      formule("a8", 60, 495, r"\tbinom42\tbinom{28}3+\tbinom43\tbinom{28}2+\tbinom44\tbinom{28}1=19\,656+1\,512+28=21\,196", taille=26, couleur="vert", d=2.0))

# ─── Au moins une figure ───────────────────────────────────────────────────
T.section("Au moins une figure", "« Au moins une » : 1 moins « aucune ».")
T.fait(efface(), duree=0.6)
T.pause("Dernière question : calcule la probabilité d'obtenir au moins une figure.", secondes=10)
T.dit("Correction. Le contraire est « aucune figure » : les cinq cartes sont prises parmi les vingt cartes qui ne sont pas des figures, cinq parmi vingt.",
      ecrire("g0", 40, 95, "Contraire : aucune figure, 5 cartes parmi les $32-12=20$ autres.", taille=32, d=2.4))
T.dit("Donc la probabilité d'au moins une figure vaut 1 moins quinze mille cinq cent quatre sur deux cent un mille trois cent soixante-seize : environ quatre-vingt-douze pour cent.",
      formule("g1", 60, 170, r"\P(\text{au moins une figure})=1-\frac{\binom{20}5}{\binom{32}5}=1-\frac{15\,504}{201\,376}\approx0{,}92", taille=32, cadre="rouge", a=0.2))

# ─── Bilan ─────────────────────────────────────────────────────────────────
T.section("Bilan", "Chaque main fabriquée exactement une fois.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons.", ecrire("z0", 40, 95, "À retenir", couleur="rouge", taille=38, gras=True, souligne=True))
T.dit("Tirage simultané : une main est une partie, oméga a 5 parmi 32 éléments, et on justifie la probabilité uniforme.",
      ecrire("z1", 60, 160, "Tirage simultané : parties, $\\binom{32}5$, probabilité uniforme justifiée.", d=2.2))
T.dit("On compte en fabriquant la main par une suite de choix, et on multiplie.",
      ecrire("z2", 60, 215, "On fabrique la main par une suite de choix, on multiplie.", d=2.0))
T.dit("Quand plusieurs éléments jouent le même rôle, comme les deux cartes isolées du brelan ou les deux paires, on les choisit ensemble, avec un coefficient binomial.",
      ecrire("z3", 60, 270, "Même rôle : on choisit ensemble ($\\binom72$, $\\binom82$), pas $7\\times6$.", d=2.2))
T.dit("Et pour les « au moins », on passe par le contraire.",
      ecrire("z4", 60, 325, "« Au moins » : par le contraire.", d=1.4))
T.dit("Le meilleur contrôle : compter de deux façons différentes, et vérifier qu'on trouve le même nombre. À bientôt !",
      ecrire("z5", 40, 400, "Contrôle : compter de deux façons et comparer.", cadre="rouge", taille=32))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Une main, c'est un groupe de cinq cartes, sans ordre.", ecrire("rz1", 60, 175, '1. Une main = un groupe de 5 cartes, sans ordre.', taille=32, d=1.6))
T.dit('Pour compter : fabriquer la main choix par choix, et multiplier.', ecrire("rz2", 60, 255, '2. Pour compter : fabriquer la main choix par choix, et multiplier.', taille=32, d=1.6))
T.dit('Deux cartes qui jouent le même rôle : on choisit sans ordre.', ecrire("rz3", 60, 335, '3. Deux cartes qui jouent le même rôle : on choisit sans ordre.', taille=32, d=1.6))
T.dit('Pour au moins : passer par le contraire.', ecrire("rz4", 60, 415, '4. « Au moins » : passer par le contraire.', taille=32, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
