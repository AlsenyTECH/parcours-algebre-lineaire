# -*- coding: utf-8 -*-
"""Probabilités, étape 2 : traduire une phrase en opérations sur les ensembles (exercice C-90, lois de De Morgan)."""
from tuto import *

T = Tuto("proba-traduire", "Traduire une phrase en ensembles", lent=True)
TUTO = T

VX, VY, VW, VH = 735, 105, 510, 390
VC = [dict(cx=930, cy=245, r=95, nom="A", lx=830, ly=170, couleur="bleu"),
      dict(cx=1050, cy=245, r=95, nom="B", lx=1130, ly=170, couleur="rouge"),
      dict(cx=990, cy=345, r=95, nom="C", lx=1100, ly=440, couleur="vert")]
V2 = [dict(cx=930, cy=290, r=110, nom="A", lx=830, ly=190, couleur="bleu"),
      dict(cx=1070, cy=290, r=110, nom="B", lx=1150, ly=190, couleur="rouge")]

# ─── Pourquoi des ensembles ────────────────────────────────────────────────
T.section("Pourquoi des ensembles ?", "Un événement = l'ensemble des issues qui rendent la phrase vraie.")
T.dit("Bonjour ! En probabilités, on passe sans arrêt d'une phrase en français à une écriture avec des ensembles. On va comprendre pourquoi ça marche, puis faire l'exercice C quatre-vingt-dix.",
      ecrire("t0", 40, 95, "Phrase  ⟷  ensemble", couleur="rouge", taille=38, d=1.2))
T.dit("Un événement, c'est une phrase sur le résultat de l'expérience. On la remplace par l'ensemble de toutes les issues qui la rendent vraie.",
      ecrire("t1", 40, 160, "Événement $A$ = ensemble des issues où la phrase est vraie.", taille=30, d=2.2))
T.dit("Sur le dessin, le rectangle, c'est oméga : toutes les issues. Le disque A, ce sont les issues où A est vrai. Le disque B, celles où B est vrai.",
      venn("v1", VX, VY, VW, VH, V2, a=0.1))
T.dit("A et B : il faut que les deux phrases soient vraies en même temps. L'issue doit être dans les deux disques : c'est l'intersection, la partie commune.",
      zone("z1", "v1", dedans=[0, 1], couleur="jaune", a=0.3),
      ecrire("t2", 40, 225, "« $A$ et $B$ »  :  $A\\cap B$  (dans les deux)", taille=30, d=1.8, a=0.4))
T.dit("A ou B : il suffit qu'une des deux soit vraie. L'issue est dans un disque, ou dans l'autre, ou dans les deux : c'est la réunion.",
      zone("z2", "v1", dedans=[0], couleur="bleu", a=0.2), zone("z3", "v1", dedans=[1], couleur="bleu", a=0.35),
      ecrire("t3", 40, 280, "« $A$ ou $B$ »  :  $A\\cup B$  (dans au moins un)", taille=30, d=1.8, a=0.4))
T.note("Le « ou » des maths est inclusif : les deux à la fois, c'est permis.")
T.dit("Attention, le ou des mathématiques est inclusif : si les deux sont vraies à la fois, A ou B est vrai aussi. La zone commune fait partie de la réunion.",
      entoure("o1", 965, 220, 70, 140, couleur="rouge", a=0.3))
T.dit("Et non A : la phrase est fausse. Ce sont toutes les issues hors du disque A : le complémentaire, qu'on note A barre.",
      efface(["z1", "z2", "z3", "o1"]),
      zone("z4", "v1", dehors=[0], couleur="orange", a=0.3),
      ecrire("t4", 40, 335, "« non $A$ »  :  $\\overline A$  (hors de $A$)", taille=30, d=1.6, a=0.4))
T.dit("Voilà le dictionnaire : et donne une intersection, ou donne une réunion, non donne le complémentaire.",
      ecrire("t5", 40, 410, "et → $\\cap$     ou → $\\cup$     non → $\\overline{A}$", cadre="rouge", taille=34, a=0.2))

# ─── C-90 ──────────────────────────────────────────────────────────────────
T.section("Exercice C-90", "On traduit mot à mot, puis on vérifie sur le dessin.")
T.fait(efface(), duree=0.6)
T.dit("Exercice C quatre-vingt-dix : trois événements A, B, C. On traduit chaque phrase.",
      ecrire("c0", 40, 95, "C-90 : trois événements $A$, $B$, $C$.", couleur="rouge", taille=34, d=1.4),
      venn("v2", VX, VY, VW, VH, VC, a=0.2))
T.dit("Un : l'un au moins des trois est réalisé. Au moins un, c'est un ou : A union B union C. Sur le dessin, c'est tout ce qui est coloré.",
      ecrire("c1", 40, 160, "1.  au moins un :  $A\\cup B\\cup C$", taille=30, d=1.6),
      zone("y1", "v2", dedans=[0], couleur="bleu", a=0.4), zone("y2", "v2", dedans=[1], couleur="bleu", a=0.45),
      zone("y3", "v2", dedans=[2], couleur="bleu", a=0.5))
T.dit("Deux : A et B se réalisent, mais pas C. A et B et non C : A inter B inter C barre. C'est la petite zone commune à A et B, en dehors de C.",
      efface(["y1", "y2", "y3"]),
      ecrire("c2", 40, 215, "2.  $A$ et $B$, pas $C$ :  $A\\cap B\\cap\\overline C$", taille=30, d=1.8),
      zone("y4", "v2", dedans=[0, 1], dehors=[2], couleur="jaune", a=0.5))
T.dit("Trois : un seul des trois est réalisé. C'est le plus délicat. Un seul, ça veut dire : soit A seul, soit B seul, soit C seul.",
      efface(["y4"]),
      ecrire("c3", 40, 270, "3.  un seul : $A$ seul, ou $B$ seul, ou $C$ seul.", taille=30, d=1.8))
T.dit("A seul, c'est A vrai, et B faux, et C faux : A inter B barre inter C barre. Sur le dessin, c'est la partie de A qui ne touche ni B ni C.",
      zone("y5", "v2", dedans=[0], dehors=[1, 2], couleur="bleu", a=0.3),
      ecrire("c3b", 60, 320, "$A$ seul :  $A\\cap\\overline B\\cap\\overline C$", taille=30, d=1.6, a=0.2))
T.dit("De même pour B seul et C seul. Et comme c'est l'un ou l'autre, on fait la réunion des trois morceaux.",
      zone("y6", "v2", dedans=[1], dehors=[0, 2], couleur="rouge", a=0.15), zone("y7", "v2", dedans=[2], dehors=[0, 1], couleur="vert", a=0.3),
      formule("c3c", 40, 375, r"(A\cap\overline B\cap\overline C)\cup(\overline A\cap B\cap\overline C)\cup(\overline A\cap\overline B\cap C)", taille=24, d=2.2, a=0.4))
T.note("« Un seul » n'est pas « au moins un » : on exclut les zones communes.")
T.dit("Remarque bien la différence avec la question un : ici, les zones où deux événements se chevauchent sont exclues.")
T.pause("Question 4 : traduis « au moins l'un des trois n'est pas réalisé ».", secondes=8)
T.dit("Quatre : au moins l'un n'est pas réalisé. Au moins un des contraires est vrai : A barre union B barre union C barre.",
      efface(["y5", "y6", "y7"]),
      ecrire("c4", 40, 440, "4.  $\\overline A\\cup\\overline B\\cup\\overline C$", taille=30, d=1.4))
T.dit("Mais on peut le dire autrement : c'est le contraire de les trois sont réalisés. Donc c'est aussi le complémentaire de A inter B inter C. Sur le dessin : tout, sauf le centre.",
      zone("y8", "v2", dehors=[0], couleur="orange", a=0.4), zone("y9", "v2", dehors=[1], couleur="orange", a=0.45),
      zone("y10", "v2", dehors=[2], couleur="orange", a=0.5),
      ecrire("c4b", 215, 440, "$=\\overline{A\\cap B\\cap C}$", couleur="vert", taille=30, d=1.2, a=0.3))

# ─── De Morgan ─────────────────────────────────────────────────────────────
T.section("Les lois de De Morgan", "Le contraire échange « et » et « ou ».")
T.fait(efface(), duree=0.6)
T.dit("Ce qu'on vient de voir porte un nom : les lois de De Morgan. Comprenons-les avec deux événements.",
      ecrire("m0", 40, 95, "Lois de De Morgan", couleur="rouge", taille=38, gras=True, d=1.0),
      venn("v3", VX, VY, VW, VH, V2, a=0.2))
T.dit("Quel est le contraire de A ou B ? A ou B est faux quand ni A ni B ne sont vrais : A est faux, et B est faux. Le ou est devenu un et.",
      ecrire("m1", 40, 165, "non ($A$ ou $B$)  =  (non $A$) et (non $B$)", taille=30, d=2.0),
      zone("x1", "v3", dehors=[0, 1], couleur="orange", a=0.5),
      formule("m1b", 60, 215, r"\overline{A\cup B}=\overline A\cap\overline B", taille=32, cadre="rouge", a=0.7))
T.dit("Et le contraire de A et B ? A et B est faux dès qu'une des deux est fausse : non A, ou non B. Le et est devenu un ou.",
      efface(["x1"]),
      ecrire("m2", 40, 300, "non ($A$ et $B$)  =  (non $A$) ou (non $B$)", taille=30, d=2.0),
      zone("x2", "v3", dehors=[0], couleur="orange", a=0.5), zone("x3", "v3", dehors=[1], couleur="orange", a=0.55),
      formule("m2b", 60, 350, r"\overline{A\cap B}=\overline A\cup\overline B", taille=32, cadre="rouge", a=0.7))
T.note("Au moins un ↔ aucun : c'est De Morgan qui fait le lien.")
T.dit("Pourquoi c'est si important ? Parce que le contraire de au moins un, c'est aucun. Et aucun, c'est une intersection de contraires, beaucoup plus facile à compter. On s'en servira tout le temps.",
      formule("m3", 40, 440, r"\overline{A_1\cup\dots\cup A_n}=\overline{A_1}\cap\dots\cap\overline{A_n}", taille=30, d=1.6),
      ecrire("m4", 40, 500, "« au moins un » : son contraire est « aucun ».", couleur="vert", taille=30, d=1.8, a=0.4))
T.dit("À retenir : on traduit mot à mot, et, ou, non, et on vérifie toujours sur un dessin. À bientôt !",
      ecrire("m5", 40, 560, "Traduire mot à mot, vérifier sur le dessin.", cadre="vert", taille=30, a=0.2))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Et : c'est l'intersection, être dans les deux.", ecrire("rz1", 60, 175, '1. « et » : intersection $\\cap$ (dans les deux).', taille=32, d=1.6))
T.dit("Ou : c'est la réunion, être dans au moins un des deux.", ecrire("rz2", 60, 255, '2. « ou » : réunion $\\cup$ (dans au moins un).', taille=32, d=1.6))
T.dit("Non : c'est le contraire, être en dehors.", ecrire("rz3", 60, 335, "3. « non » : le contraire (hors de l'ensemble).", taille=32, d=1.6))
T.dit('Toujours vérifier sur un dessin.', ecrire("rz4", 60, 415, '4. Toujours vérifier sur un dessin.', taille=32, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
