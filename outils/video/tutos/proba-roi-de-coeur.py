# -*- coding: utf-8 -*-
"""Probabilités, étape 8 : tirages successifs avec remise (exercice C-96, le piège du roi de cœur)."""
from tuto import *

T = Tuto("proba-roi-de-coeur", "Tirages avec remise : le piège du roi de cœur", lent=True)
TUTO = T

# ─── Le modèle ─────────────────────────────────────────────────────────────
T.section("Le modèle", "Avec remise : une issue est une 5-liste, $\\operatorname{card}(\\Omega)=32^5$.")
T.dit("Bonjour ! Aujourd'hui, l'exercice C quatre-vingt-seize. On tire au hasard, successivement et avec remise, cinq cartes d'un jeu de trente-deux.",
      ecrire("t0", 40, 95, "C-96 : 5 cartes tirées successivement, avec remise.", couleur="rouge", taille=36, d=2.0))
T.dit("Successivement : l'ordre compte. Une issue, c'est la liste des cinq cartes, dans l'ordre où elles sortent.",
      cartes("t1", 60, 160, ["A♠", "7♥", "A♠", "R♦", "10♣"], taille=62, ecart=12, d=1.2),
      ecrire("t2", 450, 180, "1re, 2e, 3e, 4e, 5e carte", taille=28, d=1.4, a=0.5))
T.dit("Avec remise : on remet la carte dans le jeu avant le tirage suivant. Une même carte peut donc sortir plusieurs fois, comme ici l'as de pique.",
      carte("t1", [0, 2], "vu", a=0.6))
T.dit("Pour chacun des cinq tirages, il y a trente-deux possibilités. Oméga est l'ensemble des cinq-listes du jeu : trente-deux puissance cinq, environ trente-trois millions et demi d'issues.",
      carte("t1", [0, 2], None, a=0.1),
      ecrire("t3", 60, 280, "$\\Omega$ = ensemble des 5-listes,  $\\operatorname{card}(\\Omega)=32^5=33\\,554\\,432$", taille=32, d=2.4, a=0.6))
T.dit("Le tirage se fait au hasard : on munit oméga de la probabilité uniforme. Tout le travail consiste donc à compter des listes.",
      ecrire("t4", 60, 350, "Au hasard : probabilité uniforme,  $\\P(E)=\\dfrac{\\operatorname{card}(E)}{32^5}$.", couleur="vert", taille=30, d=2.2))
T.note("Avec des listes : d'abord les places, ensuite le contenu.")
T.dit("Et voici l'idée qui va tout débloquer : avec des listes, on compte en deux temps. D'abord, on choisit les places. Ensuite, on remplit chaque place.",
      ecrire("t5", 40, 440, "Méthode : d'abord les places, ensuite le contenu.", cadre="rouge", taille=32, a=0.4))

# ─── Quatre as ─────────────────────────────────────────────────────────────
T.section("Quatre as", "On comprend « 4 as » comme « exactement 4 as ».")
T.fait(efface(), duree=0.6)
T.dit("Première question : la probabilité d'obtenir quatre as. On comprend : exactement quatre as, et une cinquième carte qui n'est pas un as.",
      ecrire("q0", 40, 95, "4 as  (exactement) : 4 as et une carte qui n'est pas un as.", couleur="rouge", taille=32, d=2.2))
T.dit("Voici les cinq places, vides pour l'instant.",
      cartes("q1", 60, 160, ["?", "?", "?", "?", "?"], taille=62, ecart=12, d=1.0))
T.dit("Les places d'abord. La carte qui n'est pas un as peut être à la première, à la deuxième, ou jusqu'à la cinquième place : cinq choix. C'est la même chose que choisir les quatre places des as, quatre parmi cinq.",
      carte("q1", 3, "mis", a=0.5),
      ecrire("q2", 450, 175, "① les places :  $\\binom54=5$", taille=30, d=1.6, a=1.0))
T.dit("Ensuite le contenu. Sur chacune des quatre places des as, on met un as, au choix parmi quatre. Avec remise, le même as peut revenir : quatre puissance quatre, deux cent cinquante-six.",
      efface(["q1"], a=0.0),
      cartes("q3", 60, 160, ["A♥", "A♠", "A♥", "?", "A♣"], taille=62, ecart=12, d=1.0),
      ecrire("q4", 60, 270, "② les 4 as, un par place :  $4^4=256$", taille=30, d=1.8, a=0.8))
T.dit("Et sur la place restante, une carte qui n'est pas un as : trente-deux moins quatre, vingt-huit choix.",
      efface(["q3"], a=0.0),
      cartes("q5", 60, 160, ["A♥", "A♠", "A♥", "9♦", "A♣"], taille=62, ecart=12, d=0.6),
      carte("q5", 3, "vu", a=0.4),
      ecrire("q6", 60, 325, "③ la carte restante, pas un as :  $28$", taille=30, d=1.6, a=0.4))
T.dit("On multiplie : cinq fois deux cent cinquante-six fois vingt-huit, trente-cinq mille huit cent quarante listes. On divise par trente-deux puissance cinq : trente-cinq sur trente-deux mille sept cent soixante-huit, environ un pour mille.",
      carte("q5", 3, None, a=0.05),
      formule("q7", 60, 395, r"\operatorname{card}=5\times4^4\times28=35\,840,\qquad\P=\frac{35\,840}{32^5}=\frac{35}{32\,768}\approx0{,}0011", taille=28, cadre="rouge", a=0.6))

# ─── Quatre as consécutifs ─────────────────────────────────────────────────
T.section("Quatre as consécutivement", "Consécutifs : seules les places changent, 2 choix au lieu de 5.")
T.dit("Deuxième question : quatre as consécutivement, c'est-à-dire sur quatre places qui se suivent.",
      ecrire("c0", 40, 480, "4 as consécutivement : seules les places changent.", couleur="rouge", taille=30, d=1.8))
T.dit("Le contenu ne change pas, seules les places changent. Les quatre as sont aux places un à quatre,",
      efface(["q5"], a=0.0),
      cartes("c1", 820, 160, ["A♠", "A♥", "A♠", "A♦", "7♣"], taille=56, ecart=8, d=0.6),
      carte("c1", [0, 1, 2, 3], "vu", a=0.3))
T.dit("ou aux places deux à cinq. C'est tout : deux choix de places, au lieu de cinq.",
      cartes("c2", 820, 250, ["9♦", "A♣", "A♥", "A♥", "A♠"], taille=56, ecart=8, d=0.6),
      carte("c2", [1, 2, 3, 4], "vu", a=0.3))
T.dit("Donc deux fois deux cent cinquante-six fois vingt-huit : quatorze mille trois cent trente-six. La probabilité vaut sept sur seize mille trois cent quatre-vingt-quatre.",
      formule("c3", 60, 545, r"\operatorname{card}=2\times4^4\times28=14\,336,\qquad\P=\frac{7}{16\,384}\approx0{,}0004", taille=28, cadre="rouge", a=0.6))
T.pause("Dernière question : 3 cœurs et 2 rois exactement. Avant de calculer, repère le piège dans cette question.", secondes=10)

# ─── Le piège ──────────────────────────────────────────────────────────────
T.section("3 cœurs et 2 rois : le piège", "Une carte dans deux catégories : on découpe en familles.")
T.fait(efface(), duree=0.6)
T.dit("Alors, ce piège ? C'est le roi de cœur. Il est à la fois un cœur et un roi. Si on compte les cœurs d'un côté et les rois de l'autre, sans réfléchir, le roi de cœur est mal compté.",
      ecrire("p0", 40, 95, "3 cœurs et 2 rois exactement :  où est le piège ?", couleur="rouge", taille=34, d=2.0),
      cartes("p1", 900, 150, ["R♥"], taille=90, ecart=8, d=0.6, a=0.6),
      carte("p1", 0, "mis", a=0.2))
T.dit("La solution : on range les trente-deux cartes en quatre familles, sans recouvrement. D'abord le roi de cœur tout seul : une carte.",
      carte("p1", 0, None, a=0.4),
      ecrire("p2", 60, 170, "le roi de cœur $R_\\heartsuit$ :", taille=30, d=1.2), ecrire("p2b", 520, 170, "1 carte", taille=30, d=0.6, a=0.1))
T.dit("Les autres cœurs, du sept à l'as sauf le roi : sept cartes.",
      ecrire("p3", 60, 225, "les autres cœurs :", taille=30, d=1.0), ecrire("p3b", 520, 225, "7 cartes", taille=30, d=0.6, a=0.1))
T.dit("Les autres rois, pique, carreau et trèfle : trois cartes.",
      ecrire("p4", 60, 280, "les autres rois :", taille=30, d=1.0), ecrire("p4b", 520, 280, "3 cartes", taille=30, d=0.6, a=0.1))
T.dit("Et toutes les autres, ni cœur ni roi : trente-deux moins sept moins trois moins un, vingt-et-une cartes.",
      ecrire("p5", 60, 335, "ni cœur ni roi :", taille=30, d=1.0), ecrire("p5b", 520, 335, "$32-7-3-1=21$", taille=30, d=1.0, a=0.3))
T.note("Avec remise, le roi de cœur peut sortir 0, 1 ou 2 fois.")
T.dit("Appelons k le nombre de fois où sort le roi de cœur. Il compte comme un cœur et comme un roi. Il faut donc encore trois moins k autres cœurs, et deux moins k autres rois.",
      ecrire("p6", 40, 410, "$k$ = nombre de $R_\\heartsuit$ :  il faut $3-k$ autres cœurs et $2-k$ autres rois.", couleur="vert", taille=30, d=2.6))
T.dit("Et comme le tirage est avec remise, le roi de cœur peut sortir zéro fois, une fois, ou même deux fois ! Trois cas, incompatibles.",
      ecrire("p7", 40, 470, "Avec remise :  $k=0$,  $k=1$  ou  $k=2$.", cadre="rouge", taille=32, a=0.6))

# ─── Cas k = 0 ─────────────────────────────────────────────────────────────
T.section("Cas k = 0", "Toujours : les places, puis le contenu.")
T.fait(efface(), duree=0.6)
T.dit("Premier cas : k égal zéro. Pas de roi de cœur : trois autres cœurs et deux autres rois. Par exemple sept, neuf et dame de cœur, roi de pique et roi de trèfle.",
      ecrire("k0", 40, 95, "Cas $k=0$ : 3 autres cœurs, 2 autres rois.", couleur="rouge", taille=32, d=1.8),
      cartes("k1", 820, 90, ["7♥", "R♠", "9♥", "D♥", "R♣"], taille=62, ecart=8, a=0.8))
T.dit("Les places : on choisit les trois places des cœurs, trois parmi cinq, dix. Les rois prennent les deux places restantes.",
      carte("k1", [0, 2, 3], "vu", a=0.2),
      ecrire("k2", 60, 170, "places des 3 cœurs :  $\\binom53=10$", taille=30, d=1.6, a=0.4))
T.dit("Le contenu : sept choix pour chaque cœur, trois choix pour chaque roi. Sept au cube fois trois au carré.",
      carte("k1", [0, 2, 3], None, a=0.1),
      ecrire("k3", 60, 225, "contenu :  $7^3\\times3^2$", taille=30, d=1.2, a=0.4))
T.dit("Total : dix fois trois cent quarante-trois fois neuf, trente mille huit cent soixante-dix.",
      formule("k4", 60, 290, r"10\times343\times9=30\,870", taille=30, cadre="bleu", a=0.3))

# ─── Cas k = 1 ─────────────────────────────────────────────────────────────
T.section("Cas k = 1", "Toujours : les places, puis le contenu.")
T.dit("Deuxième cas : k égal un. Le roi de cœur sort une fois. Il joue déjà un cœur et un roi : il faut encore deux autres cœurs, un autre roi, et une carte ni cœur ni roi.",
      ecrire("u0", 40, 360, "Cas $k=1$ : $R_\\heartsuit$, 2 autres cœurs, 1 autre roi, 1 autre carte.", couleur="rouge", taille=30, d=2.4),
      efface(["k1"], a=0.0),
      cartes("u1", 820, 90, ["8♥", "R♥", "9♣", "A♥", "R♦"], taille=62, ecart=8, a=1.0))
T.dit("Les places : cinq pour le roi de cœur, puis deux parmi les quatre restantes pour les cœurs, six, puis deux choix pour le roi. La dernière place revient à l'autre carte. Cinq fois six fois deux : soixante.",
      carte("u1", 1, "mis", a=0.1),
      ecrire("u2", 60, 425, "places :  $5\\times\\binom42\\times2=60$", taille=30, d=1.6, a=0.5))
T.dit("Le contenu : sept au carré pour les deux cœurs, trois pour le roi, vingt-et-un pour l'autre carte.",
      carte("u1", 1, None, a=0.1),
      ecrire("u3", 60, 480, "contenu :  $1\\times7^2\\times3\\times21$", taille=30, d=1.4, a=0.3))
T.dit("Total : soixante fois quarante-neuf fois trois fois vingt-et-un, cent quatre-vingt-cinq mille deux cent vingt.",
      formule("u4", 60, 540, r"60\times49\times3\times21=185\,220", taille=30, cadre="bleu", a=0.3))

# ─── Cas k = 2 ─────────────────────────────────────────────────────────────
T.section("Cas k = 2", "Le cas qu'on oublie : le roi de cœur sort deux fois.")
T.fait(efface(), duree=0.6)
T.dit("Troisième cas, celui que presque tout le monde oublie : k égal deux. Le roi de cœur sort deux fois. Il joue alors deux cœurs et les deux rois : il faut encore un autre cœur, aucun autre roi, et deux cartes ni cœur ni roi.",
      ecrire("w0", 40, 95, "Cas $k=2$ : $R_\\heartsuit$ deux fois, 1 autre cœur, 2 autres cartes.", couleur="rouge", taille=30, d=2.4),
      cartes("w1", 820, 150, ["R♥", "7♠", "V♥", "R♥", "10♦"], taille=62, ecart=8, a=1.4),
      carte("w1", [0, 3], "mis", a=0.4))
T.dit("Les places : deux parmi cinq pour les deux rois de cœur, dix, puis trois choix pour le cœur. Dix fois trois, trente.",
      ecrire("w2", 60, 170, "places :  $\\binom52\\times3=30$", taille=30, d=1.4, a=0.4))
T.dit("Le contenu : un seul choix pour le roi de cœur, sept pour le cœur, vingt-et-un au carré pour les deux autres cartes.",
      carte("w1", [0, 3], None, a=0.1),
      ecrire("w3", 60, 225, "contenu :  $1\\times7\\times21^2$", taille=30, d=1.4, a=0.3))
T.dit("Total : trente fois sept fois quatre cent quarante-et-un, quatre-vingt-douze mille six cent dix.",
      formule("w4", 60, 290, r"30\times7\times441=92\,610", taille=30, cadre="bleu", a=0.3))

# ─── Conclusion ────────────────────────────────────────────────────────────
T.section("On additionne", "Trois cas incompatibles : on additionne.")
T.dit("Les trois cas sont incompatibles, on additionne : trente mille huit cent soixante-dix, plus cent quatre-vingt-cinq mille deux cent vingt, plus quatre-vingt-douze mille six cent dix. Trois cent huit mille sept cents listes.",
      efface(["w1"], a=0.0),
      formule("s0", 60, 370, r"\operatorname{card}=30\,870+185\,220+92\,610=308\,700", taille=30, d=2.0))
T.dit("Et la probabilité : soixante-dix-sept mille cent soixante-quinze sur huit millions trois cent quatre-vingt-huit mille six cent huit. Un peu moins de un pour cent.",
      formule("s1", 60, 445, r"\P(\text{3 cœurs et 2 rois})=\frac{308\,700}{32^5}=\frac{77\,175}{8\,388\,608}\approx0{,}0092", taille=30, cadre="rouge", a=0.4))
T.dit("Regarde bien : le cas k égal zéro, le seul auquel on pense spontanément, ne fait que dix pour cent du total. Oublier le roi de cœur, c'est trouver un résultat dix fois trop petit.",
      entoure("s2", 168, 362, 112, 52, couleur="rouge", a=0.8),
      ecrire("s3", 60, 525, "Seulement $k=0$ :  $30\\,870$, dix fois trop peu !", couleur="rouge", taille=30, d=1.8, a=0.6))

# ─── Bilan ─────────────────────────────────────────────────────────────────
T.section("Bilan", "Une carte dans deux catégories : cas selon son nombre d'apparitions.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons.", ecrire("z0", 40, 95, "À retenir", couleur="rouge", taille=38, gras=True, souligne=True))
T.dit("Tirage successif avec remise : une issue est une cinq-liste, et oméga a trente-deux puissance cinq éléments.",
      ecrire("z1", 60, 160, "Avec remise : $p$-listes,  $\\operatorname{card}(\\Omega)=n^p$.", d=1.8))
T.dit("On compte en deux temps : d'abord les places, ensuite le contenu de chaque place.",
      ecrire("z2", 60, 215, "D'abord les places, ensuite le contenu.", d=1.6))
T.dit("Quand une carte appartient à deux catégories, comme le roi de cœur, on découpe en familles disjointes, et on fait des cas selon le nombre de fois où elle sort.",
      ecrire("z3", 60, 270, "Carte dans deux catégories : familles disjointes, cas $k=0,1,2$.", d=2.2))
T.dit("Et avec remise, n'oublie pas qu'une même carte peut sortir plusieurs fois : sans remise, le cas k égal deux n'existerait pas.",
      ecrire("z4", 60, 325, "Avec remise, une carte peut sortir deux fois !", d=1.8))
T.dit("Le contrôle : on peut faire compter un ordinateur sur les trente-trois millions de listes, on retrouve bien trois cent huit mille sept cents. À bientôt !",
      ecrire("z5", 40, 400, "Contrôle par ordinateur :  $308\\,700$  listes.", cadre="rouge", taille=32))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit('Avec remise : une liste, et une carte peut revenir.', ecrire("rz1", 60, 175, '1. Avec remise : une liste, et une carte peut revenir.', taille=32, d=1.6))
T.dit("D'abord les places, puis les cartes.", ecrire("rz2", 60, 255, "2. D'abord les places, puis les cartes.", taille=32, d=1.6))
T.dit('Une carte dans deux familles (roi de cœur) : faire des cas.', ecrire("rz3", 60, 335, '3. Une carte dans deux familles (roi de cœur) : faire des cas.', taille=32, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
