# -*- coding: utf-8 -*-
"""Probabilités, partie B : indépendance (pas incompatibilité), familles de 2 et 3 enfants, deux à deux contre mutuellement (dés)."""
from tuto import *

T = Tuto("proba-independance", "Indépendants : savoir B ne change rien pour A", lent=True)
TUTO = T

T.section("Quand une information ne change rien", "P_B(A) = P(A), c'est-à-dire P(A∩B) = P(A)P(B).")
T.dit("Bonjour ! On a vu qu'une information peut changer une probabilité. Mais parfois, elle ne change rien : savoir que B est réalisé laisse la probabilité de A identique. On dit que A et B sont indépendants.",
      ecrire("i0", 40, 95, "Parfois : $\\P_B(A)=\\P(A)$.", taille=32, d=1.6))
T.dit("Exemple : trente pour cent de la population est blonde, et la couleur des cheveux n'a rien à voir avec le fait d'être gaucher. Alors, parmi les gauchers, il y a aussi trente pour cent de blonds.",
      ecrire("i1", 40, 160, "30 % de blonds partout, et aussi 30 % parmi les gauchers.", taille=28, d=2.0))
T.dit("La proportion de personnes blondes et gauchères, c'est donc trente pour cent des gauchers : zéro virgule trois fois P de gaucher. Un produit.",
      ecrire("i2", 40, 220, "$\\P(\\text{blond et gaucher})=0{,}3\\times\\P(\\text{gaucher})$", taille=30, d=1.8))
T.note("Définition V-10 : A et B indépendants si P(A∩B) = P(A)P(B).")
T.dit("D'où la définition : A et B sont indépendants lorsque P de A inter B égale P de A fois P de B. Cette égalité est symétrique, et elle a un sens même si P de B est nul.",
      formule("i3", 40, 300, r"A,\,B\ \text{indépendants}\iff\P(A\cap B)=\P(A)\,\P(B)", taille=32, cadre="rouge", a=0.3))

T.section("Indépendants n'est pas incompatibles", "Incompatibles : B donne une information énorme sur A.")
T.fait(efface(), duree=0.6)
T.dit("Le piège le plus classique : confondre indépendants et incompatibles. C'est presque le contraire ! Si A et B sont incompatibles, savoir que B est réalisé nous apprend que A ne l'est pas. C'est une information énorme.",
      venn("v", 800, 150, 440, 260, [dict(cx=910, cy=280, r=80, nom="A", lx=830, ly=185, couleur="bleu"), dict(cx=1130, cy=280, r=80, nom="B", lx=1200, ly=185, couleur="orange")], a=0.2),
      ecrire("x0", 40, 110, "Incompatibles : $A\\cap B=\\emptyset$.", taille=30, d=1.4, a=0.3))
T.dit("En calcul : P de A inter B vaut zéro, alors que P de A fois P de B n'est pas nul. Donc deux événements incompatibles, de probabilités non nulles, ne sont jamais indépendants.",
      ecrire("x1", 40, 175, "$\\P(A\\cap B)=0\\neq\\P(A)\\P(B)$ : pas indépendants.", couleur="rouge", taille=30, d=2.0))
T.dit("Retiens : incompatible est une propriété des ensembles, on la voit sur un dessin. Indépendant est une propriété de la probabilité : on la vérifie par un calcul.",
      ecrire("x2", 40, 255, "Incompatible : ensembles.  Indépendant : calcul.", couleur="vert", taille=30, d=2.0))

T.section("Familles de deux et trois enfants", "On ne devine pas l'indépendance : on la vérifie.")
T.fait(efface(), duree=0.6)
T.dit("Un exemple qui surprend. Chaque enfant est une fille ou un garçon, avec probabilité un demi, indépendamment. A : la famille a des enfants des deux sexes. B : la famille a au plus une fille.",
      ecrire("f0", 40, 95, "$A$ : « les deux sexes » ; $B$ : « au plus une fille »", taille=30, d=2.0))
T.dit("Avec deux enfants : quatre issues. A, c'est fille garçon ou garçon fille : un demi. B, c'est tout sauf deux filles : trois quarts. Et A inter B, c'est A : un demi. Or un demi fois trois quarts, c'est trois huitièmes. Pas indépendants.",
      ecrire("f1", 40, 155, "2 enfants : FF, FG, GF, GG.", couleur="gris", taille=28, d=1.2),
      ecrire("f2", 40, 205, "$\\P(A)=\\dfrac12$, $\\P(B)=\\dfrac34$, $\\P(A\\cap B)=\\dfrac12\\neq\\dfrac38$.", taille=30, d=2.4, a=0.3),
      ecrire("f3", 40, 280, "Pas indépendants.", couleur="rouge", taille=30, a=0.85))
T.dit("Avec trois enfants : huit issues. A, c'est tout sauf trois filles ou trois garçons : trois quarts. B, zéro ou une fille : quatre issues sur huit, un demi. A inter B, exactement une fille : trois huitièmes. Et trois quarts fois un demi, c'est trois huitièmes. Indépendants !",
      ecrire("f4", 40, 345, "3 enfants : 8 issues.", couleur="gris", taille=28, d=1.2),
      ecrire("f5", 40, 395, "$\\P(A)=\\dfrac34$, $\\P(B)=\\dfrac12$, $\\P(A\\cap B)=\\dfrac38=\\dfrac34\\times\\dfrac12$.", taille=30, d=2.6, a=0.3),
      ecrire("f6", 40, 470, "Indépendants !", couleur="vert", taille=30, a=0.85))
T.dit("Les deux événements parlent des mêmes enfants, et pourtant : indépendants avec trois enfants, pas avec deux. L'intuition ne suffit pas. Quand l'indépendance n'est pas donnée par l'énoncé, on la vérifie par le calcul.",
      ecrire("f7", 40, 535, "On ne devine pas l'indépendance : on la calcule.", couleur="rouge", taille=30, cadre="rouge", a=0.4))

T.section("Deux à deux ne suffit pas", "Deux dés : A, B, C deux à deux indépendants, pas mutuellement.")
T.fait(efface(), duree=0.6)
T.dit("Avec trois événements, il y a un piège de plus. On lance un dé blanc et un dé rouge. A : le blanc donne quatre. B : le rouge donne trois. C : les deux dés donnent le même nombre. Chacun a probabilité un sixième.",
      ecrire("d0", 40, 95, "$A$ : blanc = 4 ; $B$ : rouge = 3 ; $C$ : double", taille=30, d=2.0),
      ecrire("d1", 40, 150, "$\\P(A)=\\P(B)=\\P(C)=\\dfrac16$", taille=30, d=1.4, a=0.6))
T.dit("Deux par deux, tout va bien. A inter B, c'est quatre, trois : un trente-sixième, c'est un sixième fois un sixième. A inter C, c'est quatre, quatre : pareil. B inter C, trois, trois : pareil. Deux à deux indépendants.",
      ecrire("d2", 40, 230, "$A\\cap B=\\{(4,3)\\}$, $A\\cap C=\\{(4,4)\\}$, $B\\cap C=\\{(3,3)\\}$ :", taille=28, d=2.4),
      ecrire("d3", 60, 285, "chacun $\\dfrac1{36}=\\dfrac16\\times\\dfrac16$. Deux à deux : oui.", couleur="vert", taille=28, d=1.8, a=0.5))
T.dit("Mais les trois ensemble ? Si le blanc donne quatre et le rouge trois, ce n'est pas un double : A inter B inter C est vide. Sa probabilité vaut zéro, et pas un sur deux cent seize.",
      ecrire("d4", 40, 365, "$A\\cap B\\cap C=\\emptyset$ : $0\\neq\\dfrac1{216}$.", couleur="rouge", taille=30, d=2.0))
T.dit("Chacun, seul, ne dit rien sur un autre. Mais A et B ensemble disent tout sur C. Être mutuellement indépendants, c'est qu'aucun groupe d'événements ne renseigne sur les autres : il faut l'égalité pour toutes les sous-familles.",
      ecrire("d5", 40, 440, "Mutuellement : produit pour toutes les sous-familles.", couleur="vert", taille=28, cadre="vert", a=0.5))
T.dit("En pratique, quand un énoncé dit : lancers indépendants, ou tirages avec remise, c'est l'indépendance mutuelle. On multiplie alors les probabilités, et on cite l'indépendance à chaque fois. Par exemple, la probabilité d'aucun six en n lancers vaut cinq sixièmes puissance n. À bientôt !",
      ecrire("d6", 40, 515, "« Lancers indépendants » : on multiplie, en le citant.", taille=28, d=2.0),
      ecrire("d7", 40, 565, "$\\P(\\text{aucun }6\\text{ en }n\\text{ lancers})=\\left(\\dfrac56\\right)^n$", taille=30, a=0.6))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Indépendants : savoir l'un ne change rien pour l'autre.", ecrire("rz1", 60, 175, "1. Indépendants : savoir l'un ne change rien pour l'autre.", taille=30, d=1.6))
T.dit("Le test : probabilité de l'intersection égale au produit.", ecrire("rz2", 60, 255, "2. Le test : probabilité de l'intersection égale au produit.", taille=30, d=1.6))
T.dit('Ne pas confondre indépendants et incompatibles.', ecrire("rz3", 60, 335, '3. Ne pas confondre indépendants et incompatibles.', taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
