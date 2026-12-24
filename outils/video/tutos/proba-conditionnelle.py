# -*- coding: utf-8 -*-
"""Probabilités, partie B : la probabilité conditionnelle. Pourquoi on se restreint à B, pourquoi on divise par P(B)."""
from tuto import *

T = Tuto("proba-conditionnelle", "Probabilité de A sachant B : pourquoi ce quotient ?", lent=True)
TUTO = T

G = [["", "1", "2", "3"], ["1", "·", "·", "·"], ["2", "·", "·", "·"], ["3", "·", "·", "·"]]

T.section("Une information change les probabilités", "Deux tirages avec remise dans une urne de trois boules : 9 couples équiprobables.")
T.dit("Bonjour ! Une urne contient trois boules numérotées un, deux, trois. On tire une boule, on la remet, puis on en tire une seconde. Une issue, c'est un couple : le premier numéro, puis le second. Il y a trois fois trois, neuf couples, tous équiprobables.",
      ecrire("t0", 40, 95, "Urne : 1, 2, 3. Deux tirages avec remise.", couleur="rouge", taille=32, d=1.8),
      table("g", 860, 140, G, taille=34, entete_ligne=True, a=0.35),
      ecrire("t1", 40, 150, "$\\operatorname{card}(\\Omega)=3\\times3=9$, équiprobables.", taille=30, d=1.6, a=0.6))
T.dit("Question : quelle est la probabilité que l'écart entre les deux numéros soit égal à deux ? Il faut un et trois : les couples un, trois et trois, un. Deux couples sur neuf.",
      ecrire("t2", 40, 215, "$A$ : « l'écart vaut 2 »", taille=30, d=1.2),
      cellule("g", 1, 3, texte="A", fond="jaune", a=0.45), cellule("g", 3, 1, texte="A", fond="jaune", a=0.5),
      ecrire("t3", 40, 270, "$\\P(A)=\\dfrac29$", taille=32, a=0.75))
T.dit("Maintenant, la personne qui a tiré les boules nous donne une information : la somme fait quatre. Qu'est-ce que ça change ?",
      ecrire("t4", 40, 360, "Information : $B$ : « la somme vaut 4 »", couleur="rouge", taille=30, d=1.6))
T.dit("Cette information élimine des issues. Les seuls couples de somme quatre sont un, trois ; deux, deux ; et trois, un. Les six autres couples sont désormais impossibles : on les barre.",
      cellule("g", 2, 2, fond="vert", a=0.3),
      *[cellule("g", i, j, texte="✗", couleur="gris", a=0.6 + 0.04 * k) for k, (i, j) in enumerate([(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (3, 3)])])
T.dit("Il reste trois issues, et elles restent équiprobables entre elles : rien ne favorise l'une plutôt que l'autre. Parmi ces trois, deux ont un écart de deux. La probabilité devient deux tiers.",
      ecrire("t5", 40, 420, "Il reste 3 issues, dont 2 dans $A$.", taille=30, d=1.4),
      ecrire("t6", 40, 480, "$\\P_B(A)=\\dfrac23$", couleur="vert", taille=34, a=0.7, cadre="vert"))
T.dit("L'information a fait passer la probabilité de deux neuvièmes à deux tiers. C'est ça, une probabilité conditionnelle : la probabilité de A, quand on sait que B est réalisé.",
      ecrire("t7", 40, 575, "$\\dfrac29$ devient $\\dfrac23$ quand on sait $B$.", taille=30, d=1.8))

T.section("D'où vient le quotient", "On remplace Ω par B, puis on regarde la part de B occupée par A.")
T.fait(efface(garder=("g",)), duree=0.6)
T.dit("Qu'a-t-on fait exactement ? Deux choses. Un : on a remplacé l'univers oméga par B, puisque l'issue est forcément dans B. Deux : dans B, on a regardé quelle part est aussi dans A. C'est A inter B, divisé par B.",
      ecrire("q1", 40, 95, "1. Le nouvel univers, c'est $B$.", taille=30, d=1.4),
      ecrire("q2", 40, 150, "2. On garde de $A$ seulement $A\\cap B$.", taille=30, d=1.6, a=0.5),
      formule("q3", 40, 215, r"\P_B(A)=\dfrac{\operatorname{card}(A\cap B)}{\operatorname{card}(B)}=\dfrac23", taille=32, a=0.8))
T.dit("En probabilités, au lieu de compter, on divise les probabilités : A inter B a probabilité deux neuvièmes, B a probabilité trois neuvièmes. Le quotient vaut bien deux tiers.",
      formule("q4", 40, 315, r"\P_B(A)=\dfrac{\P(A\cap B)}{\P(B)}=\dfrac{2/9}{3/9}=\dfrac23", taille=32, d=1.6))
T.note("Définition V-6 : il faut P(B) non nul.")
T.dit("C'est la définition du cours. Si B est un événement de probabilité non nulle, la probabilité de A sachant B est le quotient de P de A inter B par P de B. On ne peut pas conditionner par un événement impossible : on diviserait par zéro.",
      formule("q5", 40, 420, r"\P(B)\neq0:\qquad \P_B(A)=\dfrac{\P(A\cap B)}{\P(B)}", taille=34, cadre="rouge", a=0.3))
T.dit("Et pourquoi diviser par P de B, et pas simplement garder P de A inter B ? Parce que, sachant B, l'événement B est devenu certain : sa probabilité doit valoir un. Or P de B sur P de B, ça fait un. Sans la division, le total des probabilités sachant B ne ferait que trois neuvièmes.",
      ecrire("q6", 40, 560, "Pourquoi diviser ? Pour que $\\P_B(B)=\\dfrac{\\P(B)}{\\P(B)}=1$.", couleur="vert", taille=30, d=2.2))

T.section("P_B est une probabilité", "Positivité, P_B(Ω) = 1, additivité : les trois axiomes.")
T.fait(efface(), duree=0.6)
T.dit("Le cours affirme plus : P indice B est une vraie probabilité. Toutes les règles de calcul s'appliquent donc aussi sachant B. Vérifions les trois axiomes.",
      ecrire("p0", 40, 95, "$\\P_B$ est une probabilité : trois axiomes.", couleur="rouge", taille=32, d=1.8))
T.dit("Un, la positivité : P de A inter B est positif, et P de B est strictement positif. Le quotient est positif.",
      ecrire("p1", 40, 150, "1. $\\P_B(A)=\\dfrac{\\P(A\\cap B)}{\\P(B)}\\geq0$ : positif sur positif.", taille=30, d=1.8))
T.dit("Deux, l'événement certain : oméga inter B, c'est B. Donc P indice B de oméga vaut P de B sur P de B, c'est-à-dire un.",
      ecrire("p2", 40, 225, "2. $\\Omega\\cap B=B$, donc $\\P_B(\\Omega)=\\dfrac{\\P(B)}{\\P(B)}=1$.", taille=30, d=1.8))
T.dit("Trois, l'additivité. Si A et A prime sont incompatibles, alors A inter B et A prime inter B le sont aussi, puisqu'ils sont contenus dans A et dans A prime. Et leur réunion est A union A prime, inter B. On peut donc additionner leurs probabilités, puis diviser par P de B.",
      venn("v", 800, 140, 450, 280, [dict(cx=920, cy=280, r=80, nom="A", lx=840, ly=185, couleur="bleu"), dict(cx=1120, cy=280, r=80, nom="A'", lx=1190, ly=185, couleur="orange")], a=0.1),
      rect("rb", 850, 255, 340, 70, couleur="vert", a=0.3), ecrire("lb", 1005, 335, "$B$", couleur="vert", taille=28, a=0.35),
      ecrire("p3", 40, 300, "3. $A\\cap A'=\\emptyset$ : $A\\cap B$ et $A'\\cap B$ incompatibles,", taille=28, d=2.0),
      formule("p4", 40, 350, r"\P_B(A\cup A')=\dfrac{\P(A\cap B)+\P(A'\cap B)}{\P(B)}", taille=28, d=1.6, a=0.6),
      formule("p4b", 200, 440, r"=\P_B(A)+\P_B(A')", taille=28, d=1.0, a=0.85))
T.dit("Conséquence pratique : sachant B, on a le droit de passer au contraire. Par exemple, P indice B du contraire de A vaut un moins P indice B de A. On s'en servira tout le temps.",
      ecrire("p5", 40, 492, "Donc, sachant $B$, toutes les règles marchent :", taille=30, d=1.6),
      ecrire("p6", 40, 540, "$\\P_B(\\text{non }A)=1-\\P_B(A)$", couleur="vert", taille=32, cadre="vert", a=0.4))
T.dit("Attention au piège le plus fréquent : P indice B de A n'est pas P indice A de B. La probabilité qu'un malade ait de la fièvre n'est pas la probabilité qu'une personne fiévreuse soit malade. Lis toujours ce qui est connu : c'est ce qui vient après le mot sachant. À bientôt !",
      ecrire("p7", 40, 602, "Piège : $\\P_B(A)\\neq\\P_A(B)$ en général.", couleur="rouge", taille=30, d=1.8))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit('Sachant B : on ne regarde plus que les cas où B est vrai.', ecrire("rz1", 60, 175, '1. Sachant B : on ne regarde plus que les cas où B est vrai.', taille=30, d=1.6))
T.dit('On divise par la probabilité de B, le nouveau tout.', ecrire("rz2", 60, 255, '2. On divise par la probabilité de B, le nouveau « tout ».', taille=30, d=1.6))
T.dit("Sachant B, puis sachant A : ce n'est pas la même chose.", ecrire("rz3", 60, 335, "3. Sachant B, puis sachant A : ce n'est pas la même chose.", taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
