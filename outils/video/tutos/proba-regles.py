# -*- coding: utf-8 -*-
"""Probabilités, étape 4 : les règles de calcul (proposition V-2) démontrées à partir des trois axiomes."""
from tuto import *

T = Tuto("proba-regles", "Les règles de calcul des probabilités")
TUTO = T

# Diagramme de Venn à droite
VX, VY, VW, VH = 735, 120, 510, 330
A2 = dict(cx=915, cy=290, r=110, nom="A", lx=830, ly=190, couleur="bleu")
B2 = dict(cx=1065, cy=290, r=110, nom="B", lx=1130, ly=190, couleur="rouge")

# ─── Introduction ───────────────────────────────────────────────────────────
T.section("Le point de départ", "Trois règles de départ : tout le reste s'en déduit.")
T.dit("Bonjour ! Dans cette vidéo, on démontre les règles de calcul des probabilités, en partant uniquement de la définition.",
      ecrire("def", 40, 95, "Définition V-1", couleur="rouge", taille=38, gras=True, souligne=True, d=0.8))
T.dit("Une probabilité, c'est une fonction P, qui à chaque événement associe un nombre réel, et qui vérifie trois règles.",
      formule("d0", 40, 150, r"\P : \mathcal P(\Omega)\longrightarrow\mathbb R", taille=32, d=1.2))
T.dit("Un : la probabilité d'un événement est toujours positive.",
      ecrire("d1", 60, 215, "(i)  $\\P(A)\\geq 0$ pour tout événement $A$", d=1.4))
T.dit("Deux : l'événement certain, oméga, a pour probabilité 1.",
      ecrire("d2", 60, 270, "(ii)  $\\P(\\Omega)=1$", d=1.0))
T.dit("Trois : si A et B sont incompatibles, c'est-à-dire s'ils ne peuvent pas se produire en même temps, alors la probabilité de A union B est la somme des deux probabilités.",
      ecrire("d3", 60, 325, "(iii)  si $A\\cap B=\\emptyset$, alors $\\P(A\\cup B)=\\P(A)+\\P(B)$", d=2.2))
T.dit("Sur un dessin, A et B incompatibles, ce sont deux patates qui ne se touchent pas : l'aire totale, c'est la somme des deux aires.",
      venn("v0", VX, VY, VW, VH, [dict(cx=880, cy=290, r=90, nom="A", lx=800, ly=200, couleur="bleu"),
                                  dict(cx=1100, cy=290, r=90, nom="B", lx=1170, ly=200, couleur="rouge")], a=0.1),
      zone("v0a", "v0", dedans=[0], couleur="bleu", a=0.55), zone("v0b", "v0", dedans=[1], couleur="rouge", a=0.7))
T.note("La méthode : découper en morceaux incompatibles, puis appliquer (iii).")
T.dit("Et voici la seule idée de toute la vidéo : pour calculer une probabilité, on découpe l'événement en morceaux incompatibles, et on applique la règle trois.",
      rect("r3", 45, 318, 640, 52, couleur="vert", a=0.5))

# ─── 1. L'événement contraire ──────────────────────────────────────────────
T.section("1. L'événement contraire", "A et son contraire : incompatibles, et leur réunion est Ω.")
T.fait(efface(), duree=0.6)
T.dit("Premier résultat : la probabilité de A barre est égale à 1 moins la probabilité de A.",
      ecrire("t1", 40, 95, "Montrons :  $\\P(\\overline A)=1-\\P(A)$", couleur="rouge", taille=36, d=1.6),
      venn("v1", VX, VY, VW, VH, [A2]))
T.dit("Pour une issue, il y a deux possibilités : soit elle est dans A, soit elle est hors de A, dans A barre.",
      zone("z1a", "v1", dedans=[0], couleur="bleu", a=0.2), zone("z1b", "v1", dehors=[0], couleur="orange", a=0.6),
      ecrire("l1", 830, 470, "$A$ en bleu, $\\overline A$ en orange", couleur="noir", taille=28, a=0.6))
T.dit("Donc A et A barre sont incompatibles, et leur réunion est oméga tout entier.",
      ecrire("e1", 40, 170, "$A$ et $\\overline A$ sont incompatibles et $A\\cup\\overline A=\\Omega$.", d=2.2))
T.dit("On applique la règle trois, puis la règle deux : P de A, plus P de A barre, égale P de oméga, égale 1.",
      ecrire("e2", 40, 230, "Par (iii) puis (ii) :  $\\P(A)+\\P(\\overline A)=\\P(\\Omega)=1$.", d=2.2))
T.dit("Il reste à passer P de A de l'autre côté.",
      ecrire("e3", 40, 300, "Donc  $\\P(\\overline A)=1-\\P(A)$.", cadre="rouge", taille=36, a=0.3))
T.dit("En prenant A égal à oméga, on obtient au passage que la probabilité de l'ensemble vide est nulle : 1 moins 1.",
      ecrire("e4", 40, 380, "Avec $A=\\Omega$ :  $\\P(\\emptyset)=1-\\P(\\Omega)=0$.", couleur="vert", d=2.0))
T.note("Le réflexe « au moins un » : on passe par le contraire.")
T.dit("C'est cette formule qu'on utilise pour tous les « au moins un » : on calcule la probabilité de « aucun », et on la retire à 1.")

# ─── 2. Croissance ─────────────────────────────────────────────────────────
T.section("2. Si A est inclus dans B", "Découper B : A, et ce qui est dans B mais pas dans A.")
T.fait(efface(), duree=0.6)
T.dit("Deuxième résultat : si A est inclus dans B, alors la probabilité de A est inférieure ou égale à celle de B.",
      ecrire("t2", 40, 95, "Si $A\\subset B$, alors  $\\P(A)\\leq\\P(B)$", couleur="rouge", taille=36, d=1.8),
      venn("v2", VX, VY, VW, VH, [dict(cx=1000, cy=290, r=140, nom="B", lx=1140, ly=170, couleur="rouge"),
                                  dict(cx=965, cy=300, r=70, nom="A", lx=950, ly=245, couleur="bleu")]))
T.dit("C'est intuitif : si chaque fois que A se produit, B se produit aussi, B ne peut pas être moins probable que A. Mais démontrons-le.")
T.dit("On découpe B en deux morceaux : d'abord A, en bleu ; puis ce qui est dans B mais pas dans A, en orange. On le note B privé de A, ou B inter A barre.",
      zone("z2a", "v2", dedans=[1], couleur="bleu", a=0.15), zone("z2b", "v2", dedans=[0], dehors=[1], couleur="orange", a=0.5),
      ecrire("e1", 40, 170, "$B=A\\cup(B\\cap\\overline A)$, morceaux incompatibles.", d=2.4, a=0.3))
T.dit("Ces deux morceaux sont incompatibles, donc par la règle trois, P de B égale P de A plus P de B inter A barre.",
      formule("e2", 60, 235, r"\P(B)=\P(A)+\underbrace{\P(B\cap\overline A)}_{\geq\,0\ \text{par (i)}}", taille=32, d=1.6))
T.dit("Or le second terme est positif, par la règle un. Donc P de B est supérieur ou égal à P de A.",
      ecrire("e3", 40, 345, "Donc  $\\P(B)\\geq\\P(A)$.", cadre="rouge", taille=36, a=0.5))
T.dit("Conséquence : tout événement est inclus dans oméga, donc sa probabilité est inférieure ou égale à 1. Une probabilité est toujours entre 0 et 1.",
      ecrire("e4", 40, 425, "$A\\subset\\Omega$, donc $0\\leq\\P(A)\\leq\\P(\\Omega)=1$.", couleur="vert", d=2.0))
T.note("Contrôle : une probabilité est toujours entre 0 et 1.")
T.dit("Garde ce réflexe : si tu trouves une probabilité négative ou plus grande que 1, il y a une erreur quelque part.")

# ─── 3. A privé de B ───────────────────────────────────────────────────────
T.section("3. A privé de B", "Découper A selon que B est réalisé ou non.")
T.fait(efface(), duree=0.6)
T.dit("Troisième résultat : P de A inter B barre, égale P de A moins P de A inter B.",
      ecrire("t3", 40, 95, "Montrons :  $\\P(A\\cap\\overline B)=\\P(A)-\\P(A\\cap B)$", couleur="rouge", taille=36, d=2.0),
      venn("v3", VX, VY, VW, VH, [A2, B2]))
T.dit("On découpe A selon que B est réalisé ou non. Le morceau commun, A inter B, en vert ; et le reste de A, A inter B barre, en bleu.",
      zone("z3a", "v3", dedans=[0, 1], couleur="vert", a=0.25), zone("z3b", "v3", dedans=[0], dehors=[1], couleur="bleu", a=0.6),
      ecrire("e1", 40, 170, "$A=(A\\cap B)\\cup(A\\cap\\overline B)$, morceaux incompatibles.", d=2.4, a=0.3))
T.dit("Ces deux morceaux sont incompatibles. La règle trois donne : P de A égale P de A inter B, plus P de A inter B barre.",
      ecrire("e2", 40, 235, "Par (iii) :  $\\P(A)=\\P(A\\cap B)+\\P(A\\cap\\overline B)$.", d=2.2))
T.dit("On isole P de A inter B barre, et c'est fini.",
      ecrire("e3", 40, 305, "Donc  $\\P(A\\cap\\overline B)=\\P(A)-\\P(A\\cap B)$.", cadre="rouge", taille=34, a=0.2))

# ─── 4. La réunion ─────────────────────────────────────────────────────────
T.section("4. La réunion de deux événements", "Dans P(A) + P(B), la partie commune est comptée deux fois.")
T.fait(efface(), duree=0.6)
T.dit("Et maintenant, la formule la plus utilisée : P de A union B.",
      ecrire("t4", 40, 95, "Montrons :  $\\P(A\\cup B)=\\P(A)+\\P(B)-\\P(A\\cap B)$", couleur="rouge", taille=36, d=2.2),
      venn("v4", VX, VY, VW, VH, [A2, B2]))
T.dit("D'abord, l'intuition. Si on colorie A, puis B, la partie commune reçoit deux couches de couleur : elle est comptée deux fois. Il faut donc la retirer une fois.",
      zone("z4a", "v4", dedans=[0], couleur="bleu", a=0.15), zone("z4b", "v4", dedans=[1], couleur="bleu", a=0.35),
      entoure("o4", 960, 210, 60, 160, couleur="rouge", a=0.55))
T.fait(efface(["z4a", "z4b", "o4"]), duree=0.5)
T.dit("Maintenant, la preuve. On découpe A union B en deux morceaux incompatibles : B tout entier, en rouge, et ce qui est dans A mais pas dans B, en bleu.",
      zone("z4c", "v4", dedans=[1], couleur="rouge", a=0.3), zone("z4d", "v4", dedans=[0], dehors=[1], couleur="bleu", a=0.6),
      ecrire("e1", 40, 170, "$A\\cup B=B\\cup(A\\cap\\overline B)$, morceaux incompatibles.", d=2.4, a=0.35))
T.dit("Par la règle trois : P de A union B égale P de B, plus P de A inter B barre.",
      ecrire("e2", 40, 235, "Par (iii) :  $\\P(A\\cup B)=\\P(B)+\\P(A\\cap\\overline B)$", d=2.2))
T.dit("Et on vient de démontrer que P de A inter B barre, c'est P de A moins P de A inter B. On remplace.",
      ecrire("e3", 120, 295, "$=\\P(B)+\\P(A)-\\P(A\\cap B)$.", d=1.8, a=0.4))
T.dit("Voilà la formule. Si A et B sont incompatibles, l'intersection est vide, sa probabilité est nulle, et on retrouve la règle trois.",
      ecrire("e4", 40, 370, "$\\P(A\\cup B)=\\P(A)+\\P(B)-\\P(A\\cap B)$", cadre="rouge", taille=36, a=0.1))
T.note("Contrôle : les morceaux d'un système complet ont des probabilités de somme 1.")
T.pause("On donne $\\P(A)=0{,}5$, $\\P(B)=0{,}4$ et $\\P(A\\cup B)=0{,}7$. Calcule $\\P(A\\cap B)$.", secondes=8)
T.dit("Correction : P de A inter B égale P de A plus P de B moins P de A union B, soit 0,5 plus 0,4 moins 0,7 : 0,2.",
      ecrire("c1", 40, 460, "$\\P(A\\cap B)=0{,}5+0{,}4-0{,}7=0{,}2$", couleur="vert", d=2.2))

# ─── 5. Trois événements ───────────────────────────────────────────────────
VC = [dict(cx=930, cy=245, r=95, nom="A", lx=830, ly=170, couleur="bleu"),
      dict(cx=1050, cy=245, r=95, nom="B", lx=1130, ly=170, couleur="rouge"),
      dict(cx=990, cy=345, r=95, nom="C", lx=1100, ly=440, couleur="vert")]
T.section("5. Trois événements : la formule du crible", "On ajoute, on retire les intersections deux à deux, on rajoute le centre.")
T.fait(efface(), duree=0.6)
T.dit("Pour finir, l'exercice C quatre-vingt-treize : la probabilité de A union B union C.",
      ecrire("t5", 40, 95, "C-93 :  $\\P(A\\cup B\\cup C)=\\ ?$", couleur="rouge", taille=36, d=1.4),
      venn("v5", VX, VY - 15, VW, VH + 30, VC))
T.dit("Si on ajoute simplement les trois probabilités, les zones communes à deux événements sont comptées deux fois, et la zone centrale, trois fois.",
      formule("p1", 60, 165, r"\P(A)+\P(B)+\P(C)", taille=30, d=1.0),
      zone("z5a", "v5", dedans=[0], couleur="bleu", a=0.3), zone("z5b", "v5", dedans=[1], couleur="bleu", a=0.4),
      zone("z5c", "v5", dedans=[2], couleur="bleu", a=0.5))
T.dit("On retire donc les trois intersections deux à deux. Mais alors, la zone centrale, comptée trois fois, a été retirée trois fois : elle n'est plus comptée du tout.",
      formule("p2", 60, 215, r"-\P(A\cap B)-\P(A\cap C)-\P(B\cap C)", taille=30, d=1.4),
      entoure("o5", 965, 255, 50, 50, couleur="rouge", a=0.7))
T.dit("Il faut la rajouter une fois. Voici la formule du crible.",
      formule("p3", 60, 265, r"+\P(A\cap B\cap C)", taille=30, d=1.0))
T.dit("Pour la démontrer, on pose D égal A union B, et on applique deux fois la formule pour deux événements, avec la distributivité : D inter C égale A inter C, union B inter C.",
      ecrire("e1", 40, 330, "On pose $D=A\\cup B$ et on applique deux fois", taille=30, d=2.0),
      ecrire("e2", 40, 372, "la formule de la réunion de deux événements,", taille=30, d=2.0),
      ecrire("e3", 40, 414, "avec  $D\\cap C=(A\\cap C)\\cup(B\\cap C)$.", taille=30, d=1.8, a=0.5))
T.dit("La rédaction complète est dans la correction de C quatre-vingt-treize, à l'étape 4 du parcours.",
      ecrire("e4", 40, 475, "Rédaction complète : correction de C-93.", couleur="vert", taille=30))

# ─── Bilan ─────────────────────────────────────────────────────────────────
T.section("Bilan", "Découper en morceaux incompatibles : c'est toute la méthode.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Toutes ces règles viennent de la même idée : découper en morceaux incompatibles, puis appliquer la règle trois.",
      ecrire("b0", 40, 95, "À retenir", couleur="rouge", taille=38, gras=True, souligne=True))
T.dit("Le contraire : P de A barre égale 1 moins P de A.",
      ecrire("b1", 60, 160, "$\\P(\\overline A)=1-\\P(A)$   et   $\\P(\\emptyset)=0$", d=1.6))
T.dit("Si A est inclus dans B, P de A est inférieur ou égal à P de B, et une probabilité est toujours entre 0 et 1.",
      ecrire("b2", 60, 215, "$A\\subset B\\Rightarrow\\P(A)\\leq\\P(B)$   et   $\\P(A)\\in[0,1]$", d=1.8))
T.dit("P de A inter B barre égale P de A moins P de A inter B.",
      ecrire("b3", 60, 270, "$\\P(A\\cap\\overline B)=\\P(A)-\\P(A\\cap B)$", d=1.4))
T.dit("Et la réunion : P de A, plus P de B, moins P de A inter B.",
      ecrire("b4", 60, 325, "$\\P(A\\cup B)=\\P(A)+\\P(B)-\\P(A\\cap B)$", cadre="rouge", taille=34))
T.dit("Entraîne-toi à refaire ces démonstrations de mémoire : elles tombent en évaluation de cours. À bientôt !",
      ecrire("b5", 40, 410, "Refais chaque démonstration de mémoire, sur une feuille.", couleur="vert", d=2.0))
